# 🌐 Ren'Py Translator

![RenPy Translator](img/info.png)

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)
![GUI](https://img.shields.io/badge/GUI-customtkinter-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)
[![🇮🇹 Italiano](https://img.shields.io/badge/🇮🇹-Italiano-green?style=flat-square)](README_it.md)

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/S6S21U9QDE)

> A universal GUI tool to automatically translate Ren'Py games — extracts scripts, detects dialogue and narration, and writes Ren'Py-compatible translation files (`tl/<lang>/`). Works with the latest Ren'Py SDK **8.6.2**.

![Ren'Py Translator GUI](img/gui.png)

**[Download the latest release](https://github.com/huchukato/RenPy-Translator/releases/latest)**

---

## ✨ Features

| Feature | Description |
|---|---|
| 📦 **Auto Extraction** | Extracts `.rpa` archives and decompiles `.rpyc` files automatically |
| 🧠 **Smart Parsing** | Detects dialogue, narration, menu choices, and UI strings |
| 🌍 **Multiple Backends** | Google Turbo, Bing Turbo, OpenRouter, Llama Local |
| ⚡ **Bing Turbo** | Parallel session pools (3–6 workers) for up to 6x faster translation |
| 🔒 **Token Protection** | Preserves Ren'Py tags `{color=...}`, `[variable]`, etc. during translation |
| 📄 **Paginated Table** | Handles 10,000+ strings without freezing — 100 rows per page |
| 💾 **TL File Output** | Writes standard `game/tl/<lang>/` files compatible with Ren'Py |
| 🌐 **EN / IT / ES UI** | Switch between English, Italian and Spanish interface |
| 🌐 **Source Language** | Choose Auto-detect or a manual source language for translation |
| 📝 **Inline Editor** | Click any row in the table to review and edit the machine translation before saving |
| 🔧 **CTkMaker Export** | Export the GUI layout to a CTkMaker project for visual customization |
| 🎨 **Figma Design System** | GUI built from a reusable component library matching the project's Figma design tokens |

---

## 🚀 Quick Start

**macOS / Linux:**
```bash
./start.sh
```

**Windows:**
```bat
start.bat
```

Dependencies are installed automatically via `uv` on first launch.

---

## 🔧 Workflow

1. **Select Game** — `.app` (macOS) or game folder (Windows/Linux)
2. **Choose source language (Auto or manual), target language, backend and translation profile**
3. **Click Analyze & Translate** — extracts, decompiles, parses and translates the game
4. **Review & Edit** — click any row in the table to edit the machine translation
5. **Click Save Translation** — writes the reviewed translations to `game/tl/<lang>/` and installs the activator
6. **Export** (optional) — creates a distributable `GameName-<lang>/` folder with `game/tl/<lang>/` and activator, even without a previous Save

---

## 🌍 Translation Backends

| Backend | Speed | Requires |
|---|---|---|
| **Google Turbo** | Fast (12 mirrors, parallel, rate-limit resistant) | nothing (free) |
| **Bing Turbo** | Fast (parallel sessions) | nothing (free) |
| **OpenRouter** | Medium | API key at openrouter.ai |
| **Llama Local** | Slow | local `.gguf` model via llama_cpp |

---

## 🛡️ Translation Profiles

Choose a profile next to the backend selector for Google Turbo and Bing Turbo:

| Profile | Workers | Request pacing | Recommended use |
|---|---:|---|---|
| **Safe** | 2 | 350ms random delay | Long translations; lowest risk of rate limiting |
| **Balanced** | 4 | 120ms random delay | Default; speed and reliability |
| **Fast** | 6 | No added delay | Short jobs; higher risk of rate limiting |

Google Turbo always uses mirror health tracking, reusable HTTP sessions, adaptive pacing, and exponential backoff after rate-limit responses.

## 💾 Translation Cache

Completed translations are cached per language pair in `~/.cache/renpy-translator/`. Re-running a translation skips text already in the cache, reducing both runtime and requests to translation services.

---

## ⚙️ Options

| Option | Description |
|---|---|
| **Preserve names** | Skips single capitalized words (character names) |
| **Translate Menu** | Also translates menu choices and UI text elements |
| **Verbose log** | Logs every translated string (off by default for performance) |

---

## 📦 Manual Installation

```bash
pip install customtkinter pillow deep-translator requests
```

---

## 🎮 Using with WTForge

If you also use **[Ren'Py WTForge](https://github.com/huchukato/RenPy-WTForge)** to generate a walkthrough mod, always **translate first**, then generate the mod — so WTForge picks up the translated choice texts automatically.

Third-party walkthrough mods (e.g. Ronnu's) are automatically patched for translated caption compatibility — choice hints will display correctly in any language, without duplicating the original English text.

---

## Release builds on macOS

Run one command from the project root to create the generic ZIP, Windows ZIP, native macOS DMG and, when Docker Desktop is running, the Linux x86_64 package:

```bash
./build/build_all.sh
```

Artifacts are written to `dist/`. The Linux environment is built inside the `python:3.12-bookworm` Docker image; if Docker is unavailable, the other builds still complete and Linux is skipped.

See [UPDATES.md](UPDATES.md) for the complete release history.

---

## 🙏 Credits

- Tool by **[huchukato](https://f95zone.to/members/huchukato.11155677/)** (F95Zone)
- UnRen Tools by **huchukato, goobdoob, jimmy5 & Sam**
- rpatool by **[Shiz](https://codeberg.org/shiz/rpatool)**
- unrpyc by **[CensoredUsername](https://github.com/CensoredUsername/unrpyc)**, updated by **huchukato** for Ren'Py 8.5/8.6 testsuite decompilation ([fork](https://github.com/huchukato/unrpyc))
