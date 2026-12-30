# `thisprojectcontext.md` — Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)

> **Complete Instant-Context Handover Document for AI Sessions (Gemini / Developers).**  
> Share this file alongside the repository to provide full architectural, dataset, database, schema, tooling, and logic context without re-scanning the entire codebase.  
> **Last verified against repo state:** `2026-12-30` (release tag: `v1.0.20`, `version_code: 120`, PWA `sw.js`: `1.0.20`).

---

## 1. Identity & Rules
- **Project Name (Urdu):** مکتبہ خطباتِ فقیر — حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ
- **Project Name (English):** Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)
- **Project Name (Arabic):** مكتبة خطبات فقير — حضرة مولانا بير ذو الفقار أحمد النقشبندي رحمه الله تعالى
- **Author:** Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (1953 – 14 December 2025)
- **Live Web App:** `https://yasinullah.github.io/PeerZulfiqarSB/`
- **Hosted Dataset Base URL:** `https://yasinullah.github.io/PeerZulfiqarSB/maktaba`
- **GitHub Repository:** `https://github.com/yasinULLAH/PeerZulfiqarSB`
- **Source Archive:** `https://archive.org/details/KHUTBAATEFAQEERAllInOne`
- **Reference Template Project:** `C:\phpserver\www\muftiSB`
- **Android / Tauri Identifier:** `com.yasinullah.khutbaatfaqeer` (Live APK flavor: `com.yasinullah.khutbaatfaqeer.live`)
- **Developer:** Yasin Ullah — Bannu Software Solutions (WhatsApp: `0336-1593533`)
- **Honorific Rule:** Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi passed away on **14 December 2025**. ALWAYS use **رحمۃ اللہ علیہ / Rahmatullahi Alayh / رحمه الله تعالى** in all UI, metadata, TOC, citations, and docs. Never use *دامت برکاتہم* / *Damat Barakatuhum* for the author. *(Verbatim printed text inside `book.json` pages is preserved untouched.)*
- **UI Defaults:** Light theme (`light`), Urdu RTL UI (`ur`), Calibri default Urdu font (8 local/system font options), local Tailwind CSS (`./vendor/tailwind.css`), 100% inline SVG icons, subtle toggleable Web Audio SFX (no music).
- **Storage Namespace:** `khutbaat_faqeer_` (`localStorage`), `khutbaat_faqeer_offline_v1` (`IndexedDB`, object store `files`), `pwa-cache-1.0.20` + `pwa-runtime-v1` (Service Worker `Cache Storage`).
- **Coding & Testing Constraints:** Zero comments in code unless explicitly asked. Lightweight verification only (`node --check`, JSON parse, SHA-256/byte checks). Never trigger APK/EXE or cloud-sync workflows without explicit user approval (`workflow_dispatch:` only). Never push commits `>100 MB` via CLI.

---

## 2. Current Verified Corpus Totals
- **Volumes:** **90** (`44/44` complete *Khutbaat-e-Faqeer* `vol-01..44` + **46** standalone books; `missing_volumes: []`)
- **Pages:** **20,546** WebP scans (**20,528** non-blank text pages; only 18 blank spacer pages)
- **Characters:** **26,081,893** clean Unicode characters (`0` `\ufffd` replacement chars)
- **Core 4-Language TOC Entries:** **17,184** (`ur`, `en`, `ar`, `ru` in `maktaba/toc_index.json`)
- **Extra Urdu Search Headings:** **5,544** (`1,009` from `0Khutbat` + `4,535` from `MaktabaJibreel` in `maktaba/extra_toc_index.json`)
- **Total Searchable Headings:** **22,728**
- **Urdu Synonym Dictionary:** **280** groups (**732** terms in `maktaba/search_synonyms.json`)
- **Auto-Loaded Full-Text Matan Bundle:** **`10.95 MB`** (`11,478,078` bytes — `maktaba/matan_index.json.gz`)
- **Total WebP Size (Auto-Cropped v3):** **`1,439.01 MB`** in `catalog.json` (sum of rounded per-book values: `1,439.02 MB`; reduced from `1,491.42 MB` pre-autocrop v3)
- **Offline `.zip` Archives (`maktaba/downloads/*.zip`):** 90 files — **`1,543.99 MiB`** (`1,618,989,622` B) recorded in `catalog.json` vs **`1,582.61 MiB`** (`1,659,490,213` B) actual sum on disk (`56` archives differ; run `python tools/finalize_dataset.py` to synchronize `archive_bytes`, `archive_sha256`, and `total_archive_mb`).
- **Default Auto-Download Volume:** `khutbaat-e-faqeer-vol-01` (**19.17 MB** WebP / **19.53 MiB** ZIP, SHA-256 `907db59811f26d64...`)
- **Frontend Payload Split:** `index.html` = **395.57 KB** (`405,061` B, `6,599` lines) + `app_data.js` = **6.72 MB** (`7,049,901` B)

---

## 3. System Architecture & Data Flow

```mermaid
flowchart TD
    SRC["Source Archives & Datasets\n(archive.org ZIPs, 0Khutbat, Maktaba Jibreel)"] --> MERGE["tools/merge_*.py\n+ integrate_0khutbat.py"]
    MERGE --> OPT["tools/compress_webp.py\n+ autocrop_webp.py (v3)"]
    OPT --> FIN["tools/finalize_dataset.py\n+ build_matan_bundle.py"]
    FIN --> MAK["maktaba/\ncatalog.json, toc_index.json,\nextra_toc_index.json, search_synonyms.json,\nmatan_index.json.gz, books/*, downloads/*.zip"]
    MAK --> BUILD["tools/build_app.py\n+ build_branding.py"]
    BUILD --> WEB["index.html (396 KB)\n+ app_data.js (6.72 MB)\n+ PWA (sw.js v1.0.20)"]
    WEB --> GH["GitHub Pages (Live PWA)"]
    WEB --> APK["Android APKs\n(bundled offline + live WebView)"]
    WEB --> EXE["Windows Portable EXE\n(Tauri v2 embedded www/)"]
```

### Runtime Data Resolution Priority (in `index.html`)
1. **Local Mounted Folder (`localFiles`)** — User picks `maktaba` folder (`webkitdirectory` input); works 100% offline even on `file://`.
2. **In-Memory LRU + `IndexedDB` (`khutbaat_faqeer_offline_v1`)** — Offline-saved books (`<slug>/...`), cached `book.json`, and cached `__matan_bundle_v1`.
3. **Service Worker Cache (`pwa-cache-1.0.20` & `pwa-runtime-v1`)** — Intercepts HTTP/HTTPS fetches automatically.
4. **Relative `./maktaba/` or Custom `state.baseUrl`** — Remote fallback for uncached pages/books over HTTP/HTTPS.
5. **Embedded Samples (`APP_DATA.samples`)** — 5 substantive Unicode pages per volume (450 total) always available even before any network/folder access.

---

## 4. Connected Files & Complete Repository Map

| Path | Role & Notes |
|---|---|
| `index.html` | Lean (`395.57 KB`, `6,599` lines) single-file HTML5 app shell, CSS tokens (light/dark + reader paper tones), boot splash, M3 global progress UI, all views, reader, search, backup, modals, and mobile scroll-linked chrome. |
| `app_data.js` | `6.72 MB` extracted JS setting `window.__APP_DATA__` and triggering `window.__appDataReady()`. Stream-fetched with progress bar (MB, %, MB/s, ETA) + `<script>` fallback. |
| `manifest.json` | PWA manifest (`display: standalone`, `background_color: #0b4f4b`, `theme_color: #0f766e`, 8 standard + 2 maskable icons). |
| `sw.js` | Service worker `APP_VERSION = '1.0.20'`. Shell cache `pwa-cache-1.0.20`, runtime cache `pwa-runtime-v1` (600-entry LRU trim, fonts exempt). |
| `pwa-register.js` | Safe single-URL SW registrar with 30s `sessionStorage` reload cooldown, periodic 30-min update check & `visibilitychange` trigger. |
| `offline.html` | Bilingual (Urdu RTL + English LTR) offline fallback page with dark-mode media query. |
| `version.json` | Current release stamp: `{"name":"Khutbaat-e-Faqeer","version":"1.0.20","version_code":120,...}`. |
| `vendor/tailwind.css` | Local prebuilt Tailwind CSS (zero CDN dependency). |
| `fonts/fonts.css` + `*.woff2` | Local fonts: `Amiri` (400/700), `Gulzar` (400), `Inter` (400/500/600/700), `Lateef` (400/600/700), `Noto Naskh Arabic` (400/600/700), `Noto Nastaliq Urdu` (400/700), `Scheherazade New` (400/700). Plus system `Calibri` (default) & `Jameel Noori Nastaleeq`. |
| `logo.png`, `logo-maskable.png`, `icon-*.png`, `icon-maskable-*.png`, `apple-touch-icon.png`, `favicon.ico` | Brand emblem assets generated by `tools/build_branding.py`. |
| `maktaba/catalog.json` | Master catalog of 90 books + corpus totals + archive SHA-256 map. |
| `maktaba/toc_index.json` | Flattened 17,184-entry 4-language global TOC index. |
| `maktaba/extra_toc_index.json` | 5,544 supplemental Urdu headings (`0Khutbat` + `MaktabaJibreel`). |
| `maktaba/search_synonyms.json` | 280 Urdu synonym groups (732 terms) for query expansion. |
| `maktaba/matan_index.json.gz` | 10.95 MB gzip-9 full-text bundle covering all 20,528 non-blank pages. |
| `maktaba/books/<slug>/` | Per-book folder: `book.json`, `full_text.txt`, `cover.webp`, `pages/page-XXXX.webp`. |
| `maktaba/downloads/<slug>.zip` | 90 compact offline ZIPs (`book.json`/`full_text.txt` deflated-9, `.webp` stored). |
| `android/` | Android Gradle shell (`minSdk 24`, `compileSdk/targetSdk 34`, `noCompress 'webp'`, `bundled` & `live` product flavors). |
| `src-tauri/` | Tauri v2 Windows desktop wrapper (`productName: Khutbaat-e-Faqeer`, `frontendDist: ../www`, `icons/icon.ico`, `src/main.rs`). |
| `.github/social-preview.png` | `1280×640` RGB social card (`90 Books`, `20,546 Pages`, `100% Offline`). |
| `.github/scripts/update_docs.py` | Updates `<!-- DOWNLOADS:START..END -->` release tables inside `README.md` and `CLIENT-README.md`. |
| `.github/workflows/release.yml` | Manual APK + EXE + GitHub Release pipeline (bundles `app_data.js` in both APK & EXE payloads). |
| `.github/workflows/sync.yml` | Manual Google Drive (`rclone`) + Kaggle dataset (`peer-zulfiqar-khutbaat-e-faqeer`) sync. |
| `.github/workflows/auto-crop.yml` | Manual margin auto-crop runner committing in 15-book chunks (`[skip ci]`). |
| `body.md` | Release notes markdown generated by `release.yml` for `v1.0.20`. |
| `khutbaat_faqeer_4_account_prompts.md`, `maktaba_v2_*.md` | Archival digitization prompts & multi-agent playbooks (do not overwrite). |

---

## 5. Datasets, Databases & Exact Schemas

### 5.1 `maktaba/catalog.json` (Schema v2.0)
- **Top-level keys:** `schema_version`, `generated_at`, `collection_title_urdu`, `collection_title_english`, `collection_title_arabic`, `collection_title_roman_urdu`, `source_collection_url`, `default_book_slug`, `total_books` (`90`), `total_pages` (`20546`), `total_text_pages` (`20528`), `total_text_chars` (`26081893`), `total_toc_entries` (`17184`), `toc_languages` (`['ur','en','ar','ru']`), `total_webp_mb` (`1439.01`), `total_archive_mb` (`1543.99`), `missing_volumes` (`[]`), `archives` (map of 90 slugs), `books` (array of 90 objects).
- **Each `books[]` entry keys:** `slug`, `title_urdu`, `title_english`, `title_arabic`, `title_roman_urdu`, `subtitle_urdu`, `subtitle_english`, `author_urdu`, `author_english`, `publisher`, `language`, `direction`, `category`, `description_urdu`, `description_english`, `page_count`, `page_offset`, `toc_count`, `text_source`, `text_pages_count`, `text_char_count`, `total_webp_mb`, `cover_bytes`, `cover_image`, `book_json`, `full_text_file`, `pages_dir`, `source_url`, `pdf_download_url`, `vol_num`, `archive`, `archive_bytes`, `archive_sha256`.

### 5.2 `maktaba/books/<slug>/book.json`
- **Top-level keys:** `schema_version`, `slug`, `vol_num`, `title_urdu`, `title_english`, `title_arabic`, `title_roman_urdu`, `author_urdu`, `author_english`, `language`, `direction`, `category`, `page_count`, `page_offset`, `text_source`, `text_pages_count`, `text_char_count`, `cover_image`, `full_text_file`, `toc_count`, `toc`, `headings_by_page`, `pages`, `generated_at`, `source_url`, `total_webp_bytes`.
- **Each `pages[]` object:** `page_number`, `printed_page`, `image`, `width`, `height`, `size_bytes`, `text_source` (`vision_unicode`), `text`, `detected_headings`, `toc_headings`.
- **Each `toc[]` object:** `id`, `order`, `level`, `type`, `title_urdu`, `title_english`, `title_arabic`, `title_roman_urdu`, `printed_page`, `pdf_page`, `image`.

### 5.3 `maktaba/toc_index.json` (17,184 entries)
- **Top-level keys:** `schema_version`, `generated_at`, `languages`, `total_entries`, `entries`.
- **Each entry:** `book_slug`, `book_title_urdu`, `book_title_english`, `book_title_arabic`, `book_title_roman_urdu`, `language`, `category`, `toc_id`, `level`, `type`, `title_urdu`, `title_english`, `title_arabic`, `title_roman_urdu`, `printed_page`, `pdf_page`, `image`.

### 5.4 `maktaba/extra_toc_index.json` (5,544 entries)
- **Top-level keys:** `schema_version`, `source`, `total_entries`, `entries`.
- **Breakdown:** `0Khutbat` (`1,009` entries across Khutbaat vols 11, 29, 30, 31, 39, 40, 41) + `MaktabaJibreel` (`4,535` entries).
- **Each entry:** `book_slug`, `toc_id`, `level` (`2`), `type` (`khutbah_index` / `mj_index`), `printed_page`, `pdf_page`, `title_urdu`, `title_english` (`""`), `title_arabic` (`""`), `title_roman_urdu` (`""`), `source`.

### 5.5 `maktaba/search_synonyms.json` (280 groups, 732 terms)
- Array of string arrays (e.g., `[["توبہ", "استغفار", "ندامت", "رجوع"], ...]`). Normalized and inverted into `synonymMap: Map<string, Set<string>>` at boot.

### 5.6 `maktaba/matan_index.json.gz` (10.95 MB)
- Gzip level-9 compressed JSON:
  ```json
  { "v": 1, "books": { "<slug>": [[page_number, printed_page, text], ...] } }
  ```
- Stream-decompressed in browser via `DecompressionStream('gzip')` and hydrated chunk-by-chunk (`5` books per yield) into `matanIndex[slug] = [{ page_number, printed_page, text, _n? }]`.

### 5.7 `app_data.js` (`window.__APP_DATA__`)
- **Top-level keys:**
  - `meta`: title strings (ur/en/ar), `generated_at`, corpus totals, `total_webp_mb`, `total_archive_mb`, `default_book_slug`, `source_collection_url`, `schema_version`, `toc_languages`.
  - `books`: 90 trimmed metadata objects (27 fields from `BOOK_FIELDS`).
  - `covers`: `{ "<slug>": "data:image/webp;base64,..." }` (`180px` wide, `quality=52, method=6`).
  - `toc`: 17,184 compact 10-tuples `[slug, id, level, type, printed, pdf, ur, en, ar, ru]`.
  - `extra_toc`: 5,544 compact 10-tuples (Urdu populated, en/ar/ru empty).
  - `synonyms`: 280 synonym arrays from `search_synonyms.json`.
  - `samples`: `{ "<slug>": [{ page, printed_page, text (<=1400 chars) }, ...] }` (5 per book = 450 samples).

### 5.8 Browser Client Databases
1. **`localStorage` (namespace `khutbaat_faqeer_*`):**
   - Preferences (`PREF_KEYS`, 17 keys): `uiLang` (`'ur'`), `displayLang` (`'ur'`), `theme` (`'light'`), `sidebarCollapsed` (`false`), `sfxEnabled` (`true`), `sfxVolume` (`0.25`), `showTextDisclaimer` (`true`), `baseUrl` (`''`), `libSort` (`'default'`), `libLayout` (`'grid'`), `recentSearches` (`[]`, max 6), `readerPaper` (`'white'`), `readerZoom` (`100`, range 60–220), `readerNightInvert` (`false`), `readerTextFont` (`'calibri'`), `readerMatanRich` (`true`), `readerMatanSpacing` (`'normal'`).
   - State keys: `autoDownloadDone`, `bookmarkedBooks`, `bookmarkedPages`, `notes` (`{"slug::page": {slug, page, text, ts}}`), `history`, `offlineBooks`.
2. **`IndexedDB` (`khutbaat_faqeer_offline_v1`, version `1`, object store `files`):**
   - Key `__matan_bundle_v1`: cached `matan_index.json.gz` `Blob`.
   - Keys `<slug>/book.json`, `<slug>/cover.webp`, `<slug>/pages/page-XXXX.webp`: offline book assets.
   - In-memory LRU caches: `memOfflineFiles` (max 24 blobs `<2.5 MB`, excludes `__matan_bundle_v1`), `offlineUrls` (max 16 Object URLs with automatic `URL.revokeObjectURL`).
3. **Service Worker `Cache Storage` (`sw.js` v1.0.20):**
   - `pwa-cache-1.0.20`: Pre-cached shell (`index.html`, `manifest.json`, `offline.html`, `pwa-register.js`, `vendor/tailwind.css`, `fonts/fonts.css`, `favicon.ico`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`).
   - `pwa-runtime-v1`: Runtime cache capped at `MAX_RUNTIME_ENTRIES = 600` (fonts exempt from eviction).
   - **Strategies:** Navigations & `version.json`/`catalog.json` → Network-first; immutable (`.woff2?`, `.webp`, `.png`, `.jpg`, `.jpeg`, `.svg`, `.ico`, `.gz`, `/app_data.js`, `/vendor/`) → Cache-first; `/downloads/*.zip` & `sw.js` → Bypassed.
4. **Backup JSON Schema (`version: '3.0'`, `khutbaat_faqeer_backup_YYYY-MM-DD.json`):**
   - Top-level: `app` (`'maktaba-khutbaat-faqeer'`), `version` (`'3.0'`), `exportedAt`, `bookmarkedBooks`, `bookmarkedPages`, `notes`, `history`, `preferences` (`PREF_KEYS` + `autoDownloadDone`), `offlineBooks`, `data` (mirror of bookmarks/notes/history). Restoring auto-queues missing offline books for re-download when a base URL is available.

---

## 6. Key Logic & Subsystems in `index.html`

- **Pre-paint & Boot Splash (`L5–138`, `bootApp()`, `tryBoot()`):** Applies saved `uiLang`/`dir`/`data-theme` before `<body>` paints (no English→Urdu flash). Streams `./app_data.js` using `ReadableStream` + `TextDecoder`, updating `#bsBarFill` and `#bsStats` (`% • MB / MB • MB/s • ~ETA`), falls back to `<script src="./app_data.js">` on error, and dismisses `#bootSplash` after two `requestAnimationFrame` ticks.
- **Cross-Script Normalization (`normText()`):** Strips Arabic diacritics (`\u064B-\u065F`, `\u0670`, `\u06D6-\u06ED`), unifies `أإآٱ→ا`, `ىيی→ی`, `ةہھ→ہ`, `كک→ک`, `ؤ→و`, removes punctuation, and collapses whitespace.
- **Search & Scoring (`runSearchAsync()`, `expandTokens()`, `warmMatanNorms()`):**
  - TOC pass searches `searchEntries` (22,728 headings) in 12ms time-sliced chunks yielding to main thread: exact all-tokens (`+30`, extra `+24`), phrase match (`+40`), prefix (`+30`), level-1 (`+4`), synonym match (`+10`, extra `+6`).
  - Matan pass searches `matanIndex` (or `localFiles.loadedBooks` / `APP_DATA.samples`) per book with yielding & ETA: exact all-tokens (`+40`), full phrase (`+100` + `+12` per extra hit up to 6), multi-token proximity `<140 chars` (`+25`), token hits (`+4` each, cap `+40`), synonym fallback (`+12`).
  - `warmMatanNorms()` pre-computes `p._n = normText(p.text)` during idle time (8ms frame budget).
- **Highlighting & Snippets (`buildHighlightRegex()`, `highlightMatch()`, `buildSmartSnippet()`):** Builds diacritic- & glyph-variant-tolerant regexes (up to 200 merged ranges per call), escapes HTML strictly, emits `<mark class="hl">`, windows ~240 chars around the first hit aligned to word boundaries, and auto-scrolls inside the Matan reader tab.
- **Rich-Text Matan Formatter (`formatMatanPage()`, `formatInlineSegment()`):** Detects running headers, page-number lines, dot-leader TOC pages, front-matter metadata cards (pages 1–5), Bismillah banners, standalone/inline Quranic ayahs (`﴿...﴾`), Q&A/Faida/Mas'ala labels, headings (from `toc`, `detected_headings`, cue regex, or colon-terminated short lines), closing salutations, couplet/poetry blocks (2–8 consecutive short lines), Hadith/Irshad blockquotes, inline citations, and honorific spans. Respects `state.readerMatanRich` and `--matan-lh-scale` (`compact` 0.88 / `normal` 1 / `spacious` 1.22).
- **Dual-Mode Reader & Quick Toolbar (`renderReader()`, `applyReaderTransform()`):** Scan Mode (60%–220% zoom, Fit Width, Fit Screen, 90° rotation, Night Scan Invert) + Unicode Text Mode (Copy Text, Download `.txt`, Rich Text toggle, Spacing, 8 fonts). Supports First/Last Page, PDF/Printed Jump modal, slide-over TOC drawer, Immersive + Browser Fullscreen, 3-language citations, notes, bookmarks, RTL-aware `ArrowLeft`/`ArrowRight` + swipe navigation, and two-finger pinch zoom.
- **Keyboard Shortcuts:** `/` (Search), `?` (Shortcuts modal), `←`/`→` (RTL-aware Page Turn), `T` (TOC Drawer), `B` (Bookmark Page), `M` (Toggle Scan/Text), `Esc` (Close Modal/Reader).
- **M3 Progress System (`gprog`):** Unified `#gprogTop` linear bar + `#gprogChip` floating pill (label, bar, `%`, meta `MB • MB/s • ~ETA`, optional cancel button) + inline `#searchProgressBox` cards. Used across `app_data.js` load, `matan_index.json.gz` load, full-text indexing, search, book offline save, ZIP batching, and `#offlineCacheCard`.
- **Client-Side ZIP Builder (`crc32()`, `buildZipBlob()`, `buildBookArchiveBlob()`):** Builds downloadable `.zip` files directly in browser when needed or fetches prebuilt `maktaba/downloads/<slug>.zip`.
- **Adaptive Navigation & Mobile Scroll Chrome (`mobileChrome`):** Phone Bottom Nav (`<768px`), Tablet M3 Rail (`768–1023px`), Desktop collapsible Sidebar (`>=1024px`). Smooth scroll-linked gradual hide/reveal of top bar & bottom nav on mobile with `ResizeObserver` and snap settling.
- **Full-Library Offline Cache Card (`#offlineCacheCard`):** Enabled on `*.github.io` hosts when SW is active; queues all 90 `book.json`, 90 `cover.webp`, and 20,546 `pages/page-XXXX.webp` via 6 parallel workers with `files/s`, ETA, stop/retry, and `navigator.storage.estimate()`.

---

## 7. Build, Data, Optimization & Doc Scripts (`tools/`)

| Script | Purpose |
|---|---|
| `tools/merge_accounts.py` | Extracts initial 4 account full-with-webps ZIPs + Vol 19 5-page patch, normalizes titles/author/honorific/TOC schema v2.0, writes `catalog.json`, `toc_index.json`, `book.json`, `full_text.txt`. |
| `tools/merge_new_books.py` / `merge_wave2.py` / `merge_wave3.py` / `merge_wave3_acc2.py` | Merged Wave 1–3 standalone books (standard & flat ZIP layouts) to reach 90 books (`tools/new_slugs.json`). |
| `tools/integrate_0khutbat.py` | Builds `maktaba/search_synonyms.json` (280 groups) from `0Khutbat/fatawa.js` + 15 curated groups, and `maktaba/extra_toc_index.json` (5,544 headings) from `0Khutbat/data.AM` + `Maktaba Jibreel/islahi_books.jsonl`. |
| `tools/compress_webp.py` / `compress_new_webps.py` | Multi-core WebP compression (`MAX_EDGE=1280/700`, `QUALITY=70/78`, `method=6`, `smart_subsampling=True`, `use_sharp_yuv=True`; replaces only if smaller). |
| `tools/autocrop_webp.py` | v3 smart margin auto-crop (`INK_THRESH=178`, despeckle, edge-bar/watermark/side-shadow strip, `2%..68%` safety bounds, `WEBP_QUALITY=68`), rebuilds modified ZIPs & updates `catalog.json`. |
| `tools/finalize_dataset.py` / `finalize_new_books.py` | Syncs `book.json` image dimensions/bytes, builds `maktaba/downloads/<slug>.zip` (deflated-9 JSON/TXT, stored WebP), computes `archive_sha256` & `total_archive_mb`. |
| `tools/build_matan_bundle.py` | Generates `maktaba/matan_index.json.gz` (10.95 MB, gzip-9). |
| `tools/build_app.py` | Rebrands `C:\phpserver\www\muftiSB\index.html`, generates `app_data.js`, injects boot splash & streaming loader into `index.html`, updates `manifest.json`, `version.json`, `sw.js`, `offline.html`, Android Gradle, Tauri config, and `release.yml`. |
| `tools/build_branding.py` | Generates `logo*.png`, `icon*.png`, `apple-touch-icon.png`, `favicon.ico`, `src-tauri/icons/icon.ico`, Android `mipmap-xxxhdpi` icons, and `.github/social-preview.png`. |
| `tools/generate_docs.py` | **WARNING — Legacy template generator:** Overwrites `.md` files with shorter older templates. Do NOT run blindly without updating it first. |

---

## 8. Standard Rebuild & Verification Checklist

```powershell
python tools/finalize_dataset.py
python tools/integrate_0khutbat.py
python tools/build_matan_bundle.py
python tools/build_app.py
python tools/build_branding.py
```

**Lightweight Checks:**
1. Parse JSON files: `manifest.json`, `version.json`, `maktaba/catalog.json`, `maktaba/toc_index.json`, `maktaba/extra_toc_index.json`, `maktaba/search_synonyms.json`, `src-tauri/tauri.conf.json`.
2. Extract inline `<script>` blocks from `index.html` and run `node --check`.
3. Verify `maktaba/matan_index.json.gz` decompresses with all 90 books.
4. Verify `catalog.json` `archive_bytes` / `archive_sha256` match all 90 files in `maktaba/downloads/*.zip`.
5. Confirm `0` leftover `muftiSB`, `Mukhtar`, or `com.yasinullah.maktaba` strings in `index.html`, `android/`, `src-tauri/`, and `.github/`.
6. Check `sw.js` `APP_VERSION` matches latest deployment target and `.github/social-preview.png` matches current book/page counts.

---

## 9. Twin-App Reference (`C:\phpserver\www\muftiSB`)

This project (`PeerZulfiqarSB`) and **`C:\phpserver\www\muftiSB`** (*Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib Rahmatullahi Alayh*) are **twin apps** sharing the exact same frontend codebase, reader, search engine, M3 progress system, rich-text matan formatter, and PWA runtime-cache architecture while keeping completely separate authors, datasets, storage namespaces (`khutbaat_faqeer_` / `khutbaat_faqeer_offline_v1` vs `maktaba_` / `maktaba_offline_v1`), URLs, App IDs (`com.yasinullah.khutbaatfaqeer` vs `com.yasinullah.maktaba`), branding, `QUICK_TOPICS`, and author-specific matan cues. Whenever upgrading engine features in either repo, port them to the twin app while preserving each app's identity and running cross-brand leakage checks (synced to `muftiSB` on `2026-12-30`, documented in `muftiSB/GEMINI.md`).
