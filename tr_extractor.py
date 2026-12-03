#!/usr/bin/env python3
"""
Ren'Py Translator - Extractor Module
Gestisce l'estrazione dei file .rpa e la decompilazione dei file .rpyc
"""

import json
import os
import sys
import subprocess
from pathlib import Path


def _python_cmd():
    if getattr(sys, "frozen", False):
        return [sys.executable, "--run-script"]
    return [sys.executable]


class TRExtractor:
    def __init__(self, game_path):
        self.game_path = Path(game_path)
        self.game_dir = self._find_game_dir()
        self.script_dir = Path(__file__).parent
        self.unren_tools = self.script_dir / "UnRen Tools"

    def _find_game_dir(self):
        if self.game_path.suffix == '.app':
            d = self.game_path / "Contents" / "Resources" / "autorun" / "game"
            if d.exists():
                return d
        d = self.game_path / "game"
        if d.exists():
            return d
        return self.game_path

    def _rpa_marker(self, rpa_file):
        return rpa_file.with_suffix('.rpa.extracted')

    def _is_extracted(self, rpa_file):
        return self._rpa_marker(rpa_file).exists()

    def _mark_extracted(self, rpa_file, files):
        try:
            self._rpa_marker(rpa_file).write_text(
                json.dumps({"files": sorted(files)}))
        except Exception:
            pass

    def _extraction_valid(self, rpa_file):
        """True se il marker e' affidabile: l'archivio non e' stato
        sostituito dopo l'estrazione e i file estratti esistono ancora."""
        marker = self._rpa_marker(rpa_file)
        try:
            if rpa_file.stat().st_mtime > marker.stat().st_mtime:
                return False
            files = json.loads(marker.read_text()).get("files")
        except Exception:
            return False
        if not files:
            return False
        return all((self.game_dir / rel).exists() for rel in files)

    def _file_snapshot(self):
        return {str(p.relative_to(self.game_dir)) for p in self.game_dir.rglob("*") if p.is_file()}

    def extract_rpa_files(self, progress_callback=None):
        rpa_files = list(self.game_dir.glob("*.rpa"))
        if not rpa_files:
            print("Nessun file .rpa trovato")
            return True
        print(f"Trovati {len(rpa_files)} file .rpa")
        rpatool = self.unren_tools / "rpatool"
        for i, rpa in enumerate(rpa_files):
            if progress_callback:
                progress_callback(i + 1, len(rpa_files))

            if self._is_extracted(rpa):
                if self._extraction_valid(rpa):
                    print(f"Già estratto, salto: {rpa.name}")
                    try:
                        rpa.unlink()
                        print(f"Rimosso .rpa già estratto: {rpa.name}")
                    except Exception as e:
                        print(f"Avviso: impossibile rimuovere {rpa.name}: {e}")
                    continue
                print(f"Contenuto di {rpa.name} mancante o archivio aggiornato: riestraggo")

            print(f"Estrazione {rpa.name}...")
            try:
                before = self._file_snapshot()
                r = subprocess.run(
                    _python_cmd() + [str(rpatool), '-x', str(rpa), '-o', str(self.game_dir)],
                    capture_output=True, text=True
                )
                if r.returncode != 0:
                    print(f"Errore: {r.stderr}")
                    return False
                new_files = self._file_snapshot() - before
                if not new_files:
                    print(f"Estrazione senza risultati per {rpa.name}: archivio NON rimosso")
                    return False
                print(f"Estratti {len(new_files)} file da {rpa.name}")
            except Exception as e:
                print(f"Errore estrazione: {e}")
                return False

            try:
                rpa.unlink()
                self._mark_extracted(rpa, new_files)
                print(f"Estratto e rimosso: {rpa.name}")
            except Exception as e:
                print(f"Avviso: impossibile rimuovere {rpa.name}: {e}")

        print("Estrazione completata")
        return True

    def decompile_rpyc_files(self, progress_callback=None):
        skip = {'gui', 'options', 'images'}
        rpyc_files = [
            f for f in self.game_dir.rglob("*.rpyc")
            if not any(x in f.name.lower() for x in skip)
            and 'tl' not in f.parts
        ]
        if not rpyc_files:
            print("Nessun file .rpyc trovato")
            return True
        print(f"Trovati {len(rpyc_files)} file .rpyc")
        decompiler_dir = self.unren_tools / "decompiler"
        if str(decompiler_dir) not in sys.path:
            sys.path.insert(0, str(decompiler_dir))
        unrpyc = self.unren_tools / "unrpyc.py"
        batch_size = 50
        for i in range(0, len(rpyc_files), batch_size):
            batch = rpyc_files[i:i + batch_size]
            if progress_callback:
                progress_callback(i + len(batch), len(rpyc_files))
            try:
                r = subprocess.run(
                    _python_cmd() + [str(unrpyc), '-c'] + [str(f) for f in batch],
                    capture_output=True, text=True, cwd=str(self.game_dir)
                )
                if r.returncode != 0:
                    print(f"Errore decompilazione: {r.stderr}")
                    return False
            except Exception as e:
                print(f"Errore: {e}")
                return False
        print("Decompilazione completata")
        return True

    def get_rpy_files(self):
        skip = {'gui', 'options', 'images'}
        return [
            f for f in self.game_dir.rglob("*.rpy")
            if not any(x in f.name.lower() for x in skip)
            and 'wtmod' not in f.parts
            and 'tl' not in f.parts
        ]
