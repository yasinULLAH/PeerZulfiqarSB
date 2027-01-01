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
- **Android / Tauri App ID:** `com.yasinullah.khutbaatfaqeer` (Live APK flavor: `com.yasinullah.khutbaatfaqeer.live`)
- **Storage Namespace:** `khutbaat_faqeer_` (`localStorage`) / `khutbaat_faqeer_offline_v1` (`IndexedDB`, store `files`)
- **PWA Cache & Release Version:** `sw.js` `APP_VERSION = '1.0.27'` (`pwa-cache-1.0.27` + `pwa-runtime-v1`), latest stamped `version.json` `version_code: 127`
- **Developer:** Yasin Ullah — Bannu Software Solutions (WhatsApp: `0336-1593533`)

### Rules (MUST Preserve)
1. **Honorific Rule:** Hazrat passed away on **14 December 2025**. ALWAYS use **رحمۃ اللہ علیہ / Rahmatullahi Alayh / رحمه الله تعالى** in all UI chrome, catalog, TOC index, metadata, citations, and documentation. Never use *دامت برکاتہم* / *Damat Barakatuhum* for the author. *(Verbatim printed text inside `book.json` pages is preserved as-is.)*
2. **UI Defaults:** Light (`white`) theme default, Urdu-default full RTL UI (`uiLang: 'ur'`) with English LTR toggle and 4-language content switcher (`اردو`, `English`, `العربية`, `Roman`). Pre-paint inline head script applies `lang`, `dir`, and `data-theme` before first render to prevent English→Urdu reload flash.
3. **Fonts & Icons:** `Calibri` default Urdu font (8 selectable Urdu/Arabic fonts stored locally in `fonts/`), local Tailwind CSS in `vendor/tailwind.css`, 100% inline SVG icons, subtle toggleable Web Audio SFX only.
4. **Zero-Build Single-File Shell + Split Data Payload:** `index.html` (~396 KB) must stay zero-build and runnable on both GitHub Pages (`https://...`) and offline (`file://...`), loading `app_data.js` (`window.__APP_DATA__`, ~6.72 MB) via streaming `fetch()` with `<script>` fallback for instant reloads and visible boot splash progress.
5. **Code Style:** Never add comments to code unless explicitly asked.
6. **Testing:** Lightweight checks only (`node --check`, JSON parse, file/size/SHA-256 audits). No headless browser / E2E automation unless explicitly requested.
7. **GitHub Actions — Approval Only (STRICT):** All workflows (`release.yml`, `sync.yml`, `auto-crop.yml`) use `workflow_dispatch:` (manual trigger only). Never leave auto-release or cloud-sync running on `push`, and never trigger them without explicit user approval in that turn.
8. **No Stray Background Processes:** Stop every dev server, watcher, or temp job before finishing.

---

## 2. Current Verified Corpus Status

| Metric | Value |
|---|---|
| **Volumes Included** | **90 Books & Volumes** (`khutbaat-e-faqeer-vol-01..44` + **46 standalone books**) |
| **Missing Volumes** | **None for Khutbaat-e-Faqeer (44/44 complete)** |
| **Total Pages** | **20,546** WebP scans |
| **Non-Blank Text Pages** | **20,528 / 20,546** *(only 18 empty/blank pages across 90 books)* |
| **Clean Unicode Characters** | **26,081,893** (`0` `\ufffd` replacement chars) |
| **Core 4-Language TOC Entries** | **17,184** (Urdu, English, Arabic, Roman Urdu — `maktaba/toc_index.json`) |
| **Extra Urdu Search Headings** | **5,544** (`1,009` from `0Khutbat` + `4,535` from `MaktabaJibreel` — `maktaba/extra_toc_index.json`) |
| **Total Searchable Headings** | **22,728** (`17,184` core 4-language + `5,544` extra Urdu) |
| **Urdu Synonym Dictionary** | **280 groups / 732 terms** (`maktaba/search_synonyms.json`) |
| **Auto-Loaded Matan Bundle** | **`maktaba/matan_index.json.gz`** — **10.95 MB** (`11,478,078` bytes, gzip level 9) |
| **WebP Scans Size (Auto-Cropped v3)** | **1,439.01 MB** *(catalog total, down from **1,491.42 MB** pre-autocrop v3; `0` failures)* |
| **Offline `.zip` Archives (Catalog vs Disk)** | **`1,543.99 MiB`** in `catalog.json` (`1,618,989,622` B) / **`1,582.61 MiB`** across 90 files on disk in `maktaba/downloads/` (`56` archives differ — run `tools/finalize_dataset.py` to resync metadata & SHA-256) |
| **Default Offline Volume** | `khutbaat-e-faqeer-vol-01` (**19.17 MB** WebP / **19.53 MiB** ZIP, SHA-256 prefix `907db59811f26d64`, auto-downloads on first launch) |
| **Volume 19 Patch** | Verified applied (`289/289` pages, `371,388` chars; PDF pages `201, 205, 206, 207, 208` match 100%) |
| **Frontend Shell (`index.html`)** | **395.57 KB** (`405,061` bytes, `6,599` lines) — rebuilt by `tools/build_app.py` |
| **Split App Data (`app_data.js`)** | **6.72 MB** (`7,049,901` bytes) — 90 books, 90 covers, 17,184 TOC + 5,544 extra TOC tuples, 280 synonym groups, 450 sample pages |

> [!NOTE]
> Previous docs recorded `1,491.42 MB` WebP scans and `1,598.03 MB` ZIP archives before the `autocrop_webp.py` v3 margin-trimming passes reduced scan footprint to **`1,439.01 MB`**. `README.md` release download blurbs (`update_docs.py`) still display `~1.49 GB` for conservative user storage guidance.

---

## 3. Repository Structure

```text
PeerZulfiqarSB/
├── index.html                     # Lean (~396 KB) HTML5 shell, boot splash, M3 UI & full app logic
├── app_data.js                    # Extracted window.__APP_DATA__ payload (~6.72 MB) loaded with progress
├── manifest.json / sw.js          # Offline-first PWA v1.0.20 config & runtime-caching service worker
├── offline.html / pwa-register.js # Bilingual offline fallback & cooldown-guarded SW registration
├── version.json                   # Release build metadata (v1.0.20, version_code 120)
├── .nojekyll / .pwaignore / .gitattributes
├── logo.png / logo-maskable.png   # Distinct Khutbaat-e-Faqeer emerald-teal & gold emblem
├── apple-touch-icon.png / favicon.ico / icon-*.png / icon-maskable-*.png
├── fonts/                         # Local Urdu/Arabic/Inter WOFF2 fonts (8 reader choices + Inter UI) + fonts.css
├── vendor/tailwind.css            # Local Tailwind CSS bundle
├── android/                       # Gradle project (bundled + live flavors, com.yasinullah.khutbaatfaqeer)
├── src-tauri/                     # Windows portable EXE Tauri v2 project (icons/icon.ico, Cargo.toml, src/main.rs)
├── .github/
│   ├── social-preview.png         # 1280x640 GitHub social banner (90 Books • 20,546 Pages • 100% Offline)
│   ├── scripts/update_docs.py     # Updates <!-- DOWNLOADS:START..END --> blocks in README.md & CLIENT-README.md
│   └── workflows/
│       ├── release.yml            # Manual workflow_dispatch: stamps PWA, builds offline/live APKs + EXE, creates release
│       ├── sync.yml               # Manual workflow_dispatch: rclone Google Drive sync + Kaggle OAuth/API dataset sync
│       └── auto-crop.yml          # Manual workflow_dispatch: runs tools/autocrop_webp.py across all pages in 15-book commits
├── tools/
│   ├── merge_accounts.py          # Extract initial 4 account ZIPs + Vol 19 patch, normalize schema v2.0
│   ├── merge_new_books.py         # Merge standalone books (standard & flat ZIP formats) into maktaba/
│   ├── merge_wave2.py             # Wave 2 standalone books merge helper
│   ├── merge_wave3.py             # Wave 3 Part A/B merge helper
│   ├── merge_wave3_acc2.py        # Wave 3 Account 2 merge helper (completing 90-book corpus)
│   ├── new_slugs.json             # Tracked slug list for newly added standalone volumes
│   ├── integrate_0khutbat.py      # Extract 280 Urdu synonym groups + 5,544 extra headings (0Khutbat + MaktabaJibreel)
│   ├── build_matan_bundle.py      # Build gzip-compressed maktaba/matan_index.json.gz (10.95 MB full-text bundle)
│   ├── autocrop_webp.py           # v3 smart margin auto-cropper (despeckle, edge bars, side shadows, blue watermark trim)
│   ├── compress_webp.py           # Multi-core utmost WebP compression (matches muftiSB)
│   ├── compress_new_webps.py      # Targeted WebP compression for newly added book slugs
│   ├── finalize_dataset.py        # Sync book.json dimensions/sizes, build per-volume ZIPs + SHA-256 + catalog.json
│   ├── finalize_new_books.py      # Targeted finalizer for newly added book slugs
│   ├── build_app.py               # Rebrand muftiSB/index.html, generate app_data.js, inject boot loader, update PWA/Android/Tauri/CI
│   ├── build_branding.py          # Rebuild all PNG/ICO icons, Android mipmaps & .github/social-preview.png
│   └── generate_docs.py           # Legacy doc generator (WARNING: overwrites manual additions in .md files!)
├── maktaba/
│   ├── catalog.json               # Master index + stats + archive SHA-256 metadata (90 books)
│   ├── toc_index.json             # Flattened global 4-language TOC index (17,184 entries)
│   ├── extra_toc_index.json       # Alternate Urdu search headings (5,544 entries: 0Khutbat + MaktabaJibreel)
│   ├── search_synonyms.json       # Cross-term Urdu synonym groups (280 groups / 732 terms)
│   ├── matan_index.json.gz        # Gzip-compressed full-text search bundle (all 90 books, 10.95 MB)
│   ├── README.md                  # Dataset schema & integration doc
│   ├── books/<slug>/              # book.json, full_text.txt, cover.webp, pages/page-XXXX.webp
│   └── downloads/<slug>.zip       # Per-volume compact offline ZIP archives (90 files)
├── body.md                        # Release notes template generated by release.yml (v1.0.20)
├── khutbaat_faqeer_4_account_prompts.md
├── maktaba_v2_*.md                # 3 archival digitization prompt & playbook documents
├── README.md / CLIENT-README.md / DATASET-README.md / FEATURES-REPORT.md / thisprojectcontext.md
└── GEMINI.md                      # This file
```

### Gitignored Paths (`.gitignore`)
- `/*.zip` — Root-level source account & patch ZIPs (safe to delete locally later once merged & pushed)
- `/newORmissingBooks/` — Staging folder for incoming missing/new volume ZIPs
- `whatsapp_message.txt`, build caches (`android/.gradle/`, `src-tauri/target/`, `www/`, `dist/`), keystores

---

## 4. Exact Compression, Cropping, Zipping & Packaging Specs

### WebP Compression (`tools/compress_webp.py`)
Identical to `muftiSB`:
- `MAX_EDGE = 1280` (pages), `700` (`cover.webp`)
- `QUALITY = 70` (pages), `COVER_QUALITY = 78` (`cover.webp`)
- `method=6, smart_subsampling=True, use_sharp_yuv=True`
- Multi-core `ProcessPoolExecutor` (up to 12 workers)
- Replaces files **only** when the re-compressed output is strictly smaller

### Smart Margin Auto-Crop v3 (`tools/autocrop_webp.py`)
- Ink threshold `INK_THRESH = 178`, despeckle 5x5 neighborhood (`NEIGHBOR_MIN = 6`)
- `strip_edge_bars()` trims thin scanner border bars, speck bands, and low-chroma blue watermarks (`WATERMARK_CHROMA = 16`)
- `strip_side_shadows()` trims left/right binding shadow strips
- Safety bounds: skips crops saving `<2%` (`MIN_SAVED_RATIO = 0.02`) or `>68%` (`MAX_SAVED_RATIO = 0.68`)
- Padding: `PAD_RATIO = 0.005`, `PAD_MIN = 5px`, re-encodes WebP at `WEBP_QUALITY = 68`
- Automatically rebuilds modified books' ZIP archives via `rebuild_book_zip(slug)` and updates `catalog.json`

### Per-Volume Offline ZIPs (`tools/finalize_dataset.py`)
- Output path: `maktaba/downloads/<slug>.zip`
- `book.json` and `full_text.txt`: `ZIP_DEFLATED` (`compresslevel=9`)
- `cover.webp` and `pages/*.webp`: `ZIP_STORED` (already maximally compressed — faster download & extraction, zero wasted CPU)
- Computes `archive_bytes` and `archive_sha256` for every volume
- Updates `maktaba/catalog.json` (`default_book_slug`, `total_webp_mb`, `total_archive_mb`, `archives`)

### Full-Text Matan Bundle (`tools/build_matan_bundle.py`)
- Reads every non-blank page across `maktaba/books/*/book.json`
- Emits compact JSON `{"v": 1, "books": { "<slug>": [[page_number, printed_page, text], ...] }}`
- Compresses with `gzip.compress(raw, compresslevel=9)` → `maktaba/matan_index.json.gz` (**10.95 MB**)
- Auto-loaded silently in background (`scheduleAutoLoadMatan()` after 8s idle) and cached in IndexedDB under key `__matan_bundle_v1`

### Extra Headings & Urdu Synonyms (`tools/integrate_0khutbat.py`)
- Reads Urdu synonym groups from `C:\phpserver\www\0Khutbat\fatawa.js` plus 15 curated Tasawwuf/Islamic synonym groups → `maktaba/search_synonyms.json` (**280 groups, 732 terms**)
- Extracts alternate Khutbaat headings from `0Khutbat/data.AM` (`1,009` entries for vols 11, 29, 30, 31, 39, 40, 41) + Peer Zulfiqar headings from `Maktaba Jibreel/islahi_books.jsonl` (`4,535` entries) → `maktaba/extra_toc_index.json` (**5,544** entries, zero modifications to core 17,184 4-language TOC)

### Split `app_data.js` & `index.html` (`tools/build_app.py`)
- Reads `maktaba/catalog.json`, `maktaba/toc_index.json`, `maktaba/extra_toc_index.json`, and `maktaba/search_synonyms.json`
- Generates compact `180px` base64 WebP cover thumbnails (`quality=52, method=6`)
- Picks 5 substantive clean Unicode sample pages per volume (truncated to 1,400 chars)
- Embeds `archive`, `archive_bytes`, `archive_sha256`, `total_webp_mb`, `total_archive_mb`, `default_book_slug`, `extra_toc`, and `synonyms`
- Separates payload into `app_data.js` (`window.__APP_DATA__`), leaving `index.html` lean (~396 KB) with an inline streaming downloader & boot splash (`#bootSplash`)
- Dynamically updates stats and Arabic/Urdu/English labels in `index.html`, `manifest.json`, `version.json`, `sw.js`, `offline.html`, `android/app/build.gradle`, `src-tauri/tauri.conf.json`, and `.github/workflows/release.yml`
- **Important:** `release.yml` bundles `app_data.js` explicitly into both the offline Android APK (`android/app/src/bundled/assets/app_data.js`) and the embedded Tauri Windows EXE (`www/app_data.js`).

---

## 5. Major App Features & Recent Upgrades (v1.0.12 → v1.0.20)

1. **Instant Reloads, Boot Splash & Split `app_data.js`:** Pre-paint `<head>` script prevents English→Urdu reload flash; `#bootSplash` displays real-time `%`, MB downloaded, speed (MB/s), and ETA while streaming `app_data.js`.
2. **Material 3 Global Progress System (`gprog`):** Top linear bar (`#gprogTop`), floating pill chip (`#gprogChip`) with percentage, speed, ETA, and cancel button, plus inline progress cards for search, full-text indexing, matan download, ZIP batching, and full-library offline caching.
3. **Google-Standard Matan Search Engine:**
   - Auto-loads 10.95 MB `matan_index.json.gz` in the background via `DecompressionStream('gzip')` (with 4-worker per-book `book.json` fallback) and caches it in IndexedDB (`__matan_bundle_v1`).
   - Idle-chunked background normalization (`warmMatanNorms()` with 8ms frame budget via `requestIdleCallback`).
   - Searches **22,728 headings** (`17,184` core 4-language + `5,544` extra Urdu) AND all **20,528 text pages** with **280 synonym groups** (`expandTokens()`).
   - Relevance scoring: exact phrase boost (+100), repeated phrase count (+12 each, up to 6), proximity bonus (+25 within 140 chars), token frequency (+4 each, cap +40), synonym fallback (+12 / +10 / +6).
   - Diacritic- & variant-tolerant regex highlighting (`highlightMatch()` + `buildSmartSnippet()`), safe HTML escaping, and automatic highlight + smooth auto-scroll when jumping into the Matan reader tab.
   - Full-text ready toast fires **only** when the matan bundle is actually freshly downloaded (not on warm IndexedDB loads).
4. **Rich-Text Matan Formatter (`formatMatanPage()`):**
   - Renders raw Unicode OCR pages with structured typography: Bismillah banners, Quranic ayah blocks (`﴿...﴾`), inline Arabic quotes, citations, honorific badges, Q&A / Faida / Mas'ala lead-in labels, headings (`detected_headings` + TOC match + cue regex), poetry/verse blocks, Hadith/Irshad blockquotes, running headers, TOC dot-leader cards, front-matter metadata cards, and closing salutations.
   - Toggleable **Rich Text On/Off** (`#btnToggleMatanRich`) and **3-step line spacing** (`compact` / `normal` / `spacious` via `#selectMatanSpacing`), persisted in `localStorage` and backups.
5. **Reader Quick Toolbar & Controls:**
   - One-tap controls: First/Last Page, Zoom Out / Reset (`FIT` or `%`) / Zoom In (60%–220%), Fit Width, Fit Screen, Rotate 90°, Night Scan Invert, Fullscreen / Immersive mode.
   - 8 local Urdu/Arabic fonts (`Calibri` default, `Jameel Noori Nastaleeq`, `Noto Nastaliq Urdu`, `Noto Naskh Arabic`, `Amiri`, `Scheherazade New`, `Gulzar`, `Lateef`), 3 paper tones (`white`, `sepia`, `dark`), PDF/Printed page jump, slide-over 4-language TOC drawer, RTL-aware touch swipe, two-finger pinch zoom, and keyboard shortcuts (`/`, `?`, `Arrows`, `T`, `B`, `M`, `Esc`).
6. **PWA v1.0.20 & Runtime Cache Architecture:**
   - `sw.js` separates versioned shell cache (`pwa-cache-1.0.20`) from persistent runtime cache (`pwa-runtime-v1`, 600-entry LRU trim, fonts exempt from eviction).
   - Routing: Network-first for navigations & `version.json`/`catalog.json`; Cache-first for immutable assets (`.woff2`, `.webp`, `.png`, `.gz`, `app_data.js`, `/vendor/`); bypasses `/downloads/*.zip`.
   - Settings `#offlineCacheCard` (visible on `*.github.io`) downloads all 20,546 scans + 90 `book.json` files with 6 concurrent workers, live rate (`files/s`), ETA, pause/resume, and storage usage estimate.
   - `pwa-register.js` registers a single `sw.js` URL with 30s reload-loop cooldown protection.
7. **Adaptive Navigation & Mobile Scroll-Linked Chrome:**
   - Phone bottom nav (`<768px`), Tablet M3 navigation rail (`768–1023px`), Desktop collapsible drawer (`>=1024px`).
   - Mobile scroll-linked gradual hide/reveal (`mobileChrome`) with `requestAnimationFrame` + `ResizeObserver` + snap settling.
8. **Backup / Restore v3.0 & Modal Safety:**
   - JSON export (`khutbaat_faqeer_backup_YYYY-MM-DD.json`) includes bookmarks, notes, reading history, all 18 preferences (including `readerMatanRich` & `readerMatanSpacing`), and offline book slugs (with auto re-download prompt on restore).
   - Reusable `#confirmModal` stays strictly hidden until explicitly opened; backdrop click and hardware back button (`popstate`) close any open modal/drawer cleanly.

---

## 6. Playbook: Adding Missing Volumes or Future New Books

Whenever new ZIPs arrive (e.g., inside `newORmissingBooks/` or the repo root):

1. **Extract into `maktaba/books/<slug>/`:**
   - Each volume needs `book.json`, `full_text.txt`, `cover.webp`, and `pages/page-0001.webp ...`
   - Use `tools/merge_accounts.py`, `tools/merge_new_books.py` (or wave scripts) as appropriate.
2. **Run the Deterministic Pipeline (in order):**
   ```powershell
   python tools/merge_new_books.py
   python tools/compress_new_webps.py
   python tools/autocrop_webp.py
   python tools/finalize_dataset.py
   python tools/integrate_0khutbat.py
   python tools/build_matan_bundle.py
   python tools/build_app.py
   python tools/build_branding.py
   ```
   *(Do NOT blindly run `tools/generate_docs.py` — it emits stripped-down doc templates that would overwrite rich manual updates in `GEMINI.md`, `thisprojectcontext.md`, `README.md`, `DATASET-README.md`, `CLIENT-README.md`, and `FEATURES-REPORT.md`. Update `.md` files carefully or extend `generate_docs.py` first.)*
3. **Run Lightweight Verification:**
   - Parse `manifest.json`, `version.json`, `maktaba/catalog.json`, `maktaba/toc_index.json`, `maktaba/extra_toc_index.json`, `maktaba/search_synonyms.json`, `src-tauri/tauri.conf.json`
   - Verify every volume in `app_data.js` has `archive`, `archive_bytes`, and `archive_sha256` matching `maktaba/downloads/<slug>.zip` on disk
   - Verify `maktaba/matan_index.json.gz` decompresses cleanly and covers all 90 books
   - Extract the main `<script>` from `index.html` and verify `node --check` exits `0`
   - Check `0` leftover `muftiSB` / `Mukhtar` / `com.yasinullah.maktaba` strings across `index.html`, `android/`, `src-tauri/`, and `.github/`
   - Inspect `.github/social-preview.png` so updated pill counts (`XX Books`, `XX,XXX Pages`) fit cleanly inside the gold frame

---

## 7. CI/CD Workflows (All Manual / Approval-Only)

| Workflow | Trigger | Purpose |
|---|---|---|
| `.github/workflows/release.yml` | `workflow_dispatch` | Stamps `sw.js` & `version.json`, builds signed offline + live Android APKs (reusing live APK if Android shell hash unchanged), builds embedded Windows Tauri EXE (with `app_data.js`), generates `SHA256SUMS.txt`, creates GitHub Release, and runs `.github/scripts/update_docs.py`. |
| `.github/workflows/sync.yml` | `workflow_dispatch` | Incremental `rclone sync` to `gdrive:PeerZulfiqarSB` (with progress/ETA & checksums) + Kaggle dataset sync (`peer-zulfiqar-khutbaat-e-faqeer`) supporting `KAGGLE_API_TOKEN`, OAuth `KAGGLE_CREDENTIALS_BASE64`, or legacy credentials. |
| `.github/workflows/auto-crop.yml` | `workflow_dispatch` | Runs `tools/autocrop_webp.py` across all 20,546 WebP scans, syncs `index.html` / `app_data.js` archive metadata, and commits cropped books in safe 15-book chunks (`[skip ci]`). |

---

## 8. Git Commit & Push Workflow (`>100 MB` Rule)

- **Small commits (`<100 MB`):** Stage, commit, and push normally with `git push --progress`.
- **Large commits (`>100 MB`):** **Commit locally ONLY — never push from CLI.** Push via **GitHub Desktop** so upload progress is visible.
- **Multi-Part History (Initial Upload):**
  - `75af7236` — Part 1/5: App, branding, icons, social preview, PWA, docs & master indexes *(pushed)*
  - `50cefc68` — Part 2/5: Volumes 1–10 (scans, text & offline ZIPs) *(pushed)*
  - `e676bcf0` — Part 3/5: Volumes 11–21 (scans, text & offline ZIPs) *(pushed)*
  - `6e45a6d8` — Part 4/5: Volumes 27–35 (scans, text & offline ZIPs) *(pushed via GitHub Desktop)*
  - `4869e519` — Part 5/5: Volumes 36–43 (scans, text & offline ZIPs) *(pushed via GitHub Desktop)*
- **Subsequent Expansion & Engineering Waves:**
  - Wave 2 & Wave 3 batches completing **90 books** (`44/44` Khutbaat-e-Faqeer + `46` standalone books)
  - `0Khutbat` + `Maktaba Jibreel` search integration (`22,728` headings + `280` synonym groups)
  - Auto-crop v3 passes reducing WebP scans from `1,491.42 MB` → `1,439.01 MB`
  - Google-standard matan search, `10.95 MB` auto-loaded `matan_index.json.gz`, split `app_data.js`, boot splash, M3 progress UI, rich-text matan formatter, quick reader toolbar, and PWA `v1.0.20` runtime cache.
- For future batches of new volumes, commit in manageable groups (e.g., 5–10 volumes per commit) so a dropped connection never loses completed pushes.

---

## 9. Twin-App & Sibling-App Family (`C:\phpserver\www\muftiSB` + future apps)

**`PeerZulfiqarSB`** (*Maktaba Khutbaat-e-Faqeer*) and **`C:\phpserver\www\muftiSB`** (*Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib*) are **twin apps sharing the exact same frontend engine, UI shell, dual-mode reader, Google-standard matan search, rich-text formatter, M3 progress system, and PWA v2 runtime-cache architecture** — built for two different authors and corpora. **More sibling apps/projects will be added in future using the same core app engine**, with only the data, author/person, branding, namespace, and a few configuration details changed.

- **Ask before syncing (STRICT):** Whenever you make feature, UI, engine, bug-fix, or PWA updates in this app, **ALWAYS ask the user whether to apply the same updates to the twin/sibling app(s)** — currently `C:\phpserver\www\muftiSB`, plus any future sibling apps — before finishing. Do not silently mirror changes across apps; wait for the user's confirmation.
- **Sync when updating app features:** Layout/CSS, boot splash & streaming `app_data.js` loader, `gprog` progress UI, search scoring/highlighting/snippets, rich-text matan formatter, quick reader toolbar & quick copy toolbar, settings controls, keyboard shortcuts, modal dialogs, `sw.js` runtime-cache architecture, `offline.html` template, `pwa-register.js`, Backup v3.0, and `release.yml` `app_data.js` bundling.
- **ALWAYS keep separate per project:** Author name/honorific context, titles, `localStorage` prefix (`khutbaat_faqeer_` vs `maktaba_`), `IndexedDB` name (`khutbaat_faqeer_offline_v1` vs `maktaba_offline_v1`), backup slug/filename, GitHub URLs, Android/Tauri App ID (`com.yasinullah.khutbaatfaqeer` vs `com.yasinullah.maktaba`), branding icons/social preview, `maktaba/` dataset & `default_book_slug`, `QUICK_TOPICS`, and author/publisher-specific regex cues inside `formatMatanPage()`.
- **Future sibling apps:** When a new sibling app is created or requested, treat this project and `muftiSB` as the reference engine, copy only the shared core app code, and replace all project-specific identity/data/namespace/branding items. Keep the same ask-before-sync rule active for every sibling app.
- **Sync Status (`2027-01-01`):** All `v1.0.20` engine updates plus the newer `v1.0.24–v1.0.27` frontend updates (Matan line/paragraph/page quick copy toolbar, redesigned modal dialogs & TOC drawer, expanded searchable keyboard shortcuts, settings controls for reading/library/storage/motion/updates/install) have been synced into `C:\phpserver\www\muftiSB` (PWA cache `v1.0.21`), while preserving all muftiSB-specific identity, data, namespace, and branding.
