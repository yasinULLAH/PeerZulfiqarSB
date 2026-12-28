# GEMINI.md — Maktaba Khutbaat-e-Faqeer (`PeerZulfiqarSB`)

> **Master project guide for future AI sessions and developers.** Read this before making edits, adding missing/new volumes, rebuilding assets, or pushing updates.

---

## 1. Project Identity & Non-Negotiable Rules

- **Project Name (Urdu):** مکتبہ خطباتِ فقیر — حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ
- **Project Name (English):** Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)
- **Project Name (Arabic):** مكتبة خطبات فقير — حضرة مولانا بير ذو الفقار أحمد النقشبندي رحمه الله تعالى
- **Author:** Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (1953 – 14 December 2025)
- **Source Collection:** `https://archive.org/details/KHUTBAATEFAQEERAllInOne`
- **Reference Template App:** `C:\phpserver\www\muftiSB`
- **GitHub Repository:** `https://github.com/yasinULLAH/PeerZulfiqarSB`
- **GitHub Pages URL:** `https://yasinullah.github.io/PeerZulfiqarSB/`
- **Hosted Dataset Base URL:** `https://yasinullah.github.io/PeerZulfiqarSB/maktaba`
- **Android / Tauri App ID:** `com.yasinullah.khutbaatfaqeer`
- **Storage Namespace:** `khutbaat_faqeer_` (`localStorage`) / `khutbaat_faqeer_offline_v1` (`IndexedDB`)

### Rules (MUST Preserve)
1. **Honorific Rule:** Hazrat passed away on **14 December 2025**. ALWAYS use **رحمۃ اللہ علیہ / Rahmatullahi Alayh / رحمه الله تعالى** in all UI chrome, catalog, TOC index, metadata, citations, and documentation. Never use *دامت برکاتہم* / *Damat Barakatuhum* for the author. *(Verbatim printed text inside `book.json` pages is preserved as-is.)*
2. **UI Defaults:** Light (`white`) theme default, Urdu-default full RTL UI (`uiLang: 'ur'`) with English LTR toggle and 4-language content switcher (`اردو`, `English`, `العربية`, `Roman`).
3. **Fonts & Icons:** `Calibri` default Urdu font (8 selectable Urdu/Arabic fonts stored locally in `fonts/`), local Tailwind CSS in `vendor/tailwind.css`, 100% inline SVG icons, subtle toggleable Web Audio SFX only.
4. **Zero-Build Single-File Frontend:** `index.html` must stay self-contained and runnable on both GitHub Pages (`https://...`) and offline (`file://...`).
5. **Code Style:** Never add comments to code unless explicitly asked.
6. **Testing:** Lightweight checks only (`node --check`, JSON parse, file/size/SHA-256 audits). No headless browser / E2E automation unless explicitly requested.

---

## 2. Current Verified Corpus Status

| Metric | Value |
|---|---|
| **Volumes Included** | **71 Books & Volumes** (`khutbaat-e-faqeer-vol-01..44` + **27 standalone books**) |
| **Missing Volumes** | **None for Khutbaat-e-Faqeer (44/44 complete)** |
| **Total Pages** | **16,943** WebP scans |
| **Non-Blank Text Pages** | **16,937 / 16,943** *(only 6 blank spacer pages: Vol 15 p.125, Vol 16 p.11, Vol 18 p.99, `ahle-dil-vol-04` p.49, `misali-aurat` pp.192–193)* |
| **Clean Unicode Characters** | **21,723,865** (`0` `\ufffd` replacement chars) |
| **4-Language TOC Entries** | **15,475** (Urdu, English, Arabic, Roman Urdu) |
| **WebP Scans Size (Compressed)** | **1,245.52 MB** *(compressed with `compress_webp.py` / `compress_new_webps.py`, `0` failures)* |
| **Offline `.zip` Archives Size** | **1,347.63 MB** *(71 files in `maktaba/downloads/`)* |
| **Default Offline Volume** | `khutbaat-e-faqeer-vol-01` (**20.29 MB**, auto-downloads on first launch) |
| **Volume 19 Patch** | Verified applied (`289/289` pages, `371,388` chars; PDF pages `201, 205, 206, 207, 208` match 100%) |
| **Compiled `index.html`** | Rebuilt dynamically by `tools/build_app.py` (71 books, 71 covers, 15,475 TOC tuples, 355 sample pages) |

---

## 3. Repository Structure

```text
PeerZulfiqarSB/
├── index.html                     # Single-file web app with embedded APP_DATA
├── manifest.json / sw.js          # Offline-first PWA config & service worker
├── offline.html / pwa-register.js # Offline fallback & SW registration
├── version.json                   # Build version timestamp
├── logo.png / logo-maskable.png   # Distinct Khutbaat-e-Faqeer emerald-teal & gold emblem
├── apple-touch-icon.png / favicon.ico / icon-*.png / icon-maskable-*.png
├── fonts/                         # Local Urdu/Arabic/Inter WOFF2 fonts + fonts.css
├── vendor/tailwind.css            # Local Tailwind CSS
├── android/                       # Gradle project (bundled + live flavors, com.yasinullah.khutbaatfaqeer)
├── src-tauri/                     # Windows portable EXE Tauri project (icons/icon.ico)
├── .github/
│   ├── social-preview.png         # 1280x640 GitHub social banner (auto-reads counts from catalog.json)
│   ├── scripts/update_docs.py     # Release download links updater
│   └── workflows/release.yml      # CI build for APK (offline + live) & portable EXE
├── tools/
│   ├── merge_accounts.py          # Extract account ZIPs + patches, normalize schema v2.0, build catalog/toc_index
│   ├── compress_webp.py           # Multi-core utmost WebP compression (matches muftiSB)
│   ├── finalize_dataset.py        # Sync book.json dimensions/sizes, build per-volume ZIPs + SHA-256
│   ├── build_app.py               # Rebrand muftiSB/index.html, inject APP_DATA, update PWA/Android/Tauri/CI
│   ├── build_branding.py          # Rebuild all PNG/ICO icons + .github/social-preview.png
│   └── generate_docs.py           # Regenerate all README/docs from live maktaba/catalog.json
├── maktaba/
│   ├── catalog.json               # Master index + stats + archive SHA-256 metadata
│   ├── toc_index.json             # Flattened global 4-language TOC index
│   ├── README.md                  # Dataset schema doc
│   ├── books/<slug>/              # book.json, full_text.txt, cover.webp, pages/page-XXXX.webp
│   └── downloads/<slug>.zip       # Per-volume compact offline ZIP archives
├── README.md / CLIENT-README.md / DATASET-README.md / FEATURES-REPORT.md / thisprojectcontext.md
└── GEMINI.md                      # This file
```

### Gitignored Paths (`.gitignore`)
- `/*.zip` — Root-level source account & patch ZIPs (safe to delete locally later once merged & pushed)
- `/newORmissingBooks/` — Staging folder for incoming missing/new volume ZIPs
- `whatsapp_message.txt`, build caches (`android/.gradle/`, `src-tauri/target/`, `www/`, `dist/`), keystores

---

## 4. Exact Compression, Zipping & Packaging Specs

### WebP Compression (`tools/compress_webp.py`)
Identical to `muftiSB`:
- `MAX_EDGE = 1280` (pages), `700` (`cover.webp`)
- `QUALITY = 70` (pages), `COVER_QUALITY = 78` (`cover.webp`)
- `method=6, smart_subsampling=True, use_sharp_yuv=True`
- Multi-core `ProcessPoolExecutor` (up to 12 workers)
- Replaces files **only** when the re-compressed output is strictly smaller

### Per-Volume Offline ZIPs (`tools/finalize_dataset.py`)
- Output path: `maktaba/downloads/<slug>.zip`
- `book.json` and `full_text.txt`: `ZIP_DEFLATED` (`compresslevel=9`)
- `cover.webp` and `pages/*.webp`: `ZIP_STORED` (already maximally compressed — faster download & extraction, zero wasted CPU)
- Computes `archive_bytes` and `archive_sha256` for every volume
- Updates `maktaba/catalog.json` (`default_book_slug`, `total_webp_mb`, `total_archive_mb`, `archives`)

### `APP_DATA` in `index.html` (`tools/build_app.py`)
- Reads `maktaba/catalog.json` and `maktaba/toc_index.json`
- Generates compact `180px` base64 WebP cover thumbnails (`quality=52, method=6`)
- Picks 5 substantive clean Unicode sample pages per volume (truncated to 1,400 chars)
- Embeds `archive`, `archive_bytes`, `archive_sha256`, `total_webp_mb`, `total_archive_mb`, and `default_book_slug`
- Dynamically updates stats and Arabic/Urdu/English labels in `index.html`, `manifest.json`, `version.json`, `sw.js`, `offline.html`, `android/app/build.gradle`, `src-tauri/tauri.conf.json`, and `.github/workflows/release.yml`

---

## 5. Playbook: Adding Missing Volumes (22–26) or Future New Books

Whenever new ZIPs arrive (e.g., inside `newORmissingBooks/` or the repo root):

1. **Extract into `maktaba/books/<slug>/`:**
   - Each volume needs `book.json`, `full_text.txt`, `cover.webp`, and `pages/page-0001.webp ...`
   - If merging a full account ZIP or patch ZIP, place it cleanly or update `tools/merge_accounts.py` to include the new source ZIP paths/slugs.
2. **Run the Deterministic Pipeline (in order):**
   ```powershell
   python tools/merge_accounts.py
   python tools/compress_webp.py
   python tools/finalize_dataset.py
   python tools/build_app.py
   python tools/build_branding.py
   python tools/generate_docs.py
   ```
   *(If only adding a few new books, you can pass only the new books' WebPs to avoid re-scanning already-compressed volumes — `compress_webp.py` skips files that don't get smaller anyway.)*
3. **Run Lightweight Verification:**
   - Parse `manifest.json`, `version.json`, `maktaba/catalog.json`, `maktaba/toc_index.json`, `src-tauri/tauri.conf.json`
   - Verify every volume in `APP_DATA` has `archive`, `archive_bytes`, and `archive_sha256` matching `maktaba/downloads/<slug>.zip` on disk
   - Extract the main `<script>` from `index.html` and verify `node --check` exits `0`
   - Check `0` leftover `muftiSB` / `Mukhtar` / `com.yasinullah.maktaba` strings across `index.html`, `android/`, `src-tauri/`, and `.github/`
   - Visually inspect `.github/social-preview.png` so updated pill counts (`XX Volumes`, `XX,XXX Pages`) fit cleanly inside the gold frame

---

## 6. Git Commit & Push Workflow (`>100 MB` Rule)

- **Small commits (`<100 MB`):** Stage, commit, and push normally.
- **Large commits (`>100 MB`):** **Commit locally ONLY — never push from CLI.** Push via **GitHub Desktop** so upload progress is visible.
- **Multi-Part History (Initial Upload):**
  - `75af7236` — Part 1/5: App, branding, icons, social preview, PWA, docs & master indexes *(pushed)*
  - `50cefc68` — Part 2/5: Volumes 1–10 (scans, text & offline ZIPs) *(pushed)*
  - `e676bcf0` — Part 3/5: Volumes 11–21 (scans, text & offline ZIPs) *(pushed)*
  - `6e45a6d8` — Part 4/5: Volumes 27–35 (scans, text & offline ZIPs) *(committed locally)*
  - `4869e519` — Part 5/5: Volumes 36–43 (scans, text & offline ZIPs) *(committed locally)*
- For future batches of new volumes, commit in manageable groups (e.g., 5–10 volumes per commit) so a dropped connection never loses completed pushes.
