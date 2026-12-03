# 🌐 Ren'Py Translator

![RenPy Translator](img/info.png)

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/🇬🇧-Read%20in%20English-blue?style=flat-square" alt="Read in English"></a>
</p>

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)
![GUI](https://img.shields.io/badge/GUI-customtkinter-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/S6S21U9QDE)
> Uno strumento GUI universale per tradurre automaticamente i giochi Ren'Py — estrae gli script, rileva dialoghi e narrazione, e scrive i file di traduzione compatibili con Ren'Py (`tl/<lingua>/`). Compatibile con l'ultimo Ren'Py SDK **8.6.2**.

![Ren'Py Translator GUI](img/gui.png)

**[Scarica l'ultima release](https://github.com/huchukato/RenPy-Translator/releases/latest)**

---

## ✨ Funzionalità

| Funzione | Descrizione |
|---|---|
| 📦 **Estrazione automatica** | Estrae archivi `.rpa` e decompila file `.rpyc` automaticamente |
| 🧠 **Parsing intelligente** | Rileva dialoghi, narrazione, scelte di menu e testi UI |
| 🌍 **Più backend** | Google Turbo, Bing Turbo, OpenRouter, Llama Local |
| ⚡ **Bing Turbo** | Pool di sessioni parallele (3–6 worker) per traduzioni fino a 6× più veloci |
| 🔒 **Protezione token** | Preserva i tag Ren'Py `{color=...}`, `[variabile]`, ecc. durante la traduzione |
| 📄 **Tabella paginata** | Gestisce 10.000+ stringhe senza bloccarsi — 100 righe per pagina |
| 💾 **Output file TL** | Scrive file `game/tl/<lingua>/` standard compatibili con Ren'Py |
| 🌐 **Interfaccia IT / EN / ES** | Passa dall'italiano all'inglese o allo spagnolo con un click |
| 🌐 **Lingua sorgente** | Scegli rilevamento automatico o una lingua sorgente manuale |
| 📝 **Editor inline** | Clicca una riga nella tabella per rivedere e modificare la traduzione automatica prima di salvare |
| 🔧 **Export CTkMaker** | Esporta il layout della GUI in un progetto CTkMaker per personalizzarla visivamente |
| 🎨 **Design System Figma** | GUI costruita con una libreria di componenti riutilizzabile allineata ai design token del progetto Figma |

---

## 🚀 Avvio rapido

**macOS / Linux:**
```bash
./start.sh
```

**Windows:**
```bat
start.bat
```

Le dipendenze vengono installate automaticamente tramite `uv` al primo avvio.

---

## 🔧 Flusso di lavoro

1. **Seleziona il gioco** — `.app` (macOS) o cartella del gioco (Windows/Linux)
2. **Scegli lingua sorgente (Auto o manuale), lingua target, backend e profilo di traduzione**
3. **Clicca Analizza & Traduci** — estrae, decompila, analizza e traduce il gioco
4. **Rivedi e modifica** — clicca una riga nella tabella per modificare la traduzione automatica
5. **Clicca Salva Traduzione** — scrive le traduzioni riviste in `game/tl/<lingua>/` e installa l'attivatore
6. **Export** (opzionale) — crea una cartella distribuibile `<NomeGioco>-<lingua>/` con `game/tl/<lingua>/` e l'attivatore, anche senza un salvataggio precedente

---

## 🌍 Backend di traduzione

| Backend | Velocità | Requisiti |
|---|---|---|
| **Google Turbo** | Veloce (12 mirror, parallelo, resistente ai rate limit) | nessuno (gratuito) |
| **Bing Turbo** | Veloce (sessioni parallele) | nessuno (gratuito) |
| **OpenRouter** | Medio | API key su openrouter.ai |
| **Llama Local** | Lento | modello `.gguf` locale via llama_cpp |

---

## 🛡️ Profili di traduzione

Scegli un profilo accanto al selettore del backend per Google Turbo e Bing Turbo:

| Profilo | Worker | Ritmo richieste | Uso consigliato |
|---|---:|---|---|
| **Safe** | 2 | Ritardo casuale di 350ms | Traduzioni lunghe; minor rischio di rate limit |
| **Balanced** | 4 | Ritardo casuale di 120ms | Predefinito; equilibrio tra velocità e affidabilità |
| **Fast** | 6 | Nessun ritardo aggiuntivo | Lavori brevi; rischio maggiore di rate limit |

Google Turbo usa sempre controllo salute dei mirror, sessioni HTTP riutilizzabili, ritmo adattivo e backoff esponenziale dopo risposte rate-limited.

## 💾 Cache delle traduzioni

Le traduzioni completate vengono memorizzate per coppia di lingue in `~/.cache/renpy-translator/`. Rieseguire una traduzione salta i testi già in cache, riducendo tempi e richieste ai servizi di traduzione.

---

## ⚙️ Opzioni

| Opzione | Descrizione |
|---|---|
| **Preserve names** | Salta le parole singole in maiuscolo (nomi dei personaggi) |
| **Translate Menu** | Traduce anche le scelte di menu e i testi UI |
| **Verbose log** | Logga ogni stringa tradotta (disabilitato di default per le performance) |

---

## 📦 Installazione manuale

```bash
pip install customtkinter pillow deep-translator requests
```

---

## 🎮 Uso con WTForge

Se usi anche **[Ren'Py WTForge](https://github.com/huchukato/RenPy-WTForge)** per generare una mod walkthrough, **traduci sempre prima**, poi genera la mod — così WTForge include automaticamente i testi tradotti.

Le mod walkthrough di terze parti (es. Ronnu's) vengono patchate automaticamente per la compatibilità con le caption tradotte — gli hint delle scelte funzioneranno correttamente in qualsiasi lingua, senza duplicare il testo originale inglese.

---

## Build delle release su macOS

Esegui un solo comando dalla cartella principale del progetto per creare lo ZIP generico, lo ZIP Windows, il DMG macOS nativo e, quando Docker Desktop è attivo, il pacchetto Linux x86_64:

```bash
./build/build_all.sh
```

Gli artefatti vengono salvati in `dist/`. L'ambiente Linux viene creato nell'immagine Docker `python:3.12-bookworm`; se Docker non è disponibile, le altre build vengono comunque completate e Linux viene saltato.

Consulta [UPDATES.md](UPDATES.md) per la cronologia completa delle release.

---

## 🙏 Crediti

- Tool di **[huchukato](https://f95zone.to/members/huchukato.11155677/)** (F95Zone)
- UnRen Tools di **huchukato, goobdoob, jimmy5 & Sam**
- rpatool di **[Shiz](https://codeberg.org/shiz/rpatool)**
- unrpyc di **[CensoredUsername](https://github.com/CensoredUsername/unrpyc)**, aggiornato da **huchukato** per la decompilazione dei testsuite di Ren'Py 8.5/8.6 ([fork](https://github.com/huchukato/unrpyc))
