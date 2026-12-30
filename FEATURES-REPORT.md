# Features & Verification Report — Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)

## Corpus Totals (Verified)
- **Volumes:** 90 (`44/44` *Khutbaat-e-Faqeer* `vol-01..44` + `46` standalone books; `missing_volumes: []`)
- **Total Pages:** 20,546 WebP scans (`1,439.01 MB` after auto-crop v3; down from `1,491.42 MB` pre-crop)
- **Clean Unicode Text Pages:** 20,528 / 20,546 (only 18 blank spacer pages)
- **Total Clean Unicode Characters:** 26,081,893
- **Core 4-Language TOC Entries:** 17,184 (Urdu, English, Arabic, Roman Urdu)
- **Supplemental Urdu Headings:** 5,544 (`1,009` from `0Khutbat` + `4,535` from `Maktaba Jibreel`) → **22,728 total searchable headings**
- **Urdu Synonym Groups:** 280 groups (732 terms) in `maktaba/search_synonyms.json`
- **Auto-Loaded Matan Bundle:** `maktaba/matan_index.json.gz` (`10.95 MB` / `11,478,078` bytes, gzip-9)
- **Per-Volume Offline Archives:** 90 `.zip` files in `maktaba/downloads/` (`1,543.99 MiB` in `catalog.json` / `1,582.61 MiB` on disk)
- **Text Source:** 100% multimodal vision transcription (`vision_unicode`), `0` replacement characters (`\ufffd`), `0` missing WebP files.
- **App Shell & Data Split:** `index.html` (`395.57 KB`, `6,599` lines) + `app_data.js` (`6.72 MB`)

## Included Modules (Core + New Upgrades through PWA v1.0.20)
- **Library Home & Discovery:** Search, Sort, Grid/List, Category & Language Filters, Continue Reading, Bookmarks.
- **Global 4-Language TOC & Google-Standard Full-Text Search:**
  - Cross-script normalization, synonym expansion (`280` groups), 22,728 headings, and full-text search across all 20,528 non-blank pages.
  - Background auto-loading & IndexedDB caching (`__matan_bundle_v1`) of the 10.95 MB `matan_index.json.gz` bundle with `DecompressionStream('gzip')` and 4-worker per-book fallback.
  - Idle-chunked normalization (`warmMatanNorms()`), relevance ranking (exact phrase, repetition, proximity `<140 chars`), diacritic-tolerant regex highlighting, smart snippets, Quick Topics, Recent Searches, and auto-scroll + highlight jump into Matan mode.
  - Full-text ready toast triggers strictly when the matan bundle is freshly downloaded.
- **Dual-Mode Book Reader & Quick Toolbar:**
  - WebP Scan Mode (60%–220% zoom, Fit Width, Fit Screen, Rotate 90°, Night Scan Invert, First/Last Page, Fullscreen/Immersive, RTL swipe & two-finger pinch zoom).
  - Unicode Text Mode with **Rich-Text Matan Formatter** (`formatMatanPage()` — Bismillah banners, ayah blocks, Arabic quotes, citations, honorific spans, Q&A labels, headings, poetry/verse blocks, Hadith blockquotes, dot-leader TOC cards, front-matter metadata cards, closing salutations), **Rich Text On/Off toggle**, and **3-step line spacing** (`compact` / `normal` / `spacious`).
  - 8 local/system Urdu/Arabic fonts (`Calibri` default), 3 paper tones (`white`, `sepia`, `dark`), PDF/Printed Page Jump, slide-over 4-language TOC drawer, Copy Text & Download `.txt`, Beta text disclaimer toggle.
- **Instant Reloads, Boot Splash & Material 3 Progress UI:**
  - Pre-paint `<head>` script prevents English→Urdu reload flash and applies saved theme immediately.
  - Streaming `app_data.js` loader with visible `#bootSplash` (`%`, MB, MB/s, ETA) and `<script>` fallback.
  - Global `gprog` system: top linear progress bar, floating pill chip (label, bar, `%`, speed, ETA, cancel button), and inline progress cards for search, indexing, downloads, and caching.
- **Adaptive Navigation & Mobile Chrome:** Phone bottom nav (`<768px`), Tablet M3 rail (`768–1023px`), Desktop collapsible drawer (`>=1024px`), plus smooth scroll-linked gradual hide/reveal bars on mobile.
- **Study Notes, Bookmarks, History & 3-Language Citations (Urdu, English, Arabic).**
- **Keyboard Shortcuts:** `/`, `?`, `←`/`→` (RTL-aware), `T`, `B`, `M`, `Esc`.
- **Offline-First PWA (`v1.0.20`):**
  - `sw.js` (`pwa-cache-1.0.20` shell + `pwa-runtime-v1` 600-entry LRU runtime cache, fonts exempt), `manifest.json`, bilingual `offline.html`, cooldown-guarded `pwa-register.js`.
  - Default book auto-download (`khutbaat-e-faqeer-vol-01`), client-side ZIP archive builder, and Settings `#offlineCacheCard` (6-worker full-library offline caching with `files/s`, ETA, pause/retry & storage estimate).
- **Backup / Restore v3.0:** Full JSON export/import of bookmarks, notes, reading history, all 17 preferences (including `readerMatanRich` & `readerMatanSpacing`), `autoDownloadDone`, and offline book list (with auto re-download prompt).
- **Modal & Dialog Safety:** Confirmation modals stay hidden until explicitly opened; backdrop click & Android hardware back (`popstate`) close modals/drawers cleanly.
- **Native Packaging & Asset Optimization:**
  - Android Gradle project (`bundled` offline + `live` WebView flavors; `com.yasinullah.khutbaatfaqeer`) and Windows portable EXE (Tauri v2); both bundle `app_data.js`.
  - `tools/autocrop_webp.py` v3 smart margin, edge-bar, side-shadow & watermark auto-cropper.
- **CI/CD Workflows (Manual Approval-Only `workflow_dispatch`):**
  - `.github/workflows/release.yml` (APKs + EXE + Release + docs update)
  - `.github/workflows/sync.yml` (Google Drive via `rclone` + Kaggle dataset via API/OAuth)
  - `.github/workflows/auto-crop.yml` (15-book chunked margin cropping)

## Honorific Compliance
- Author honorific across UI chrome, metadata, catalog, TOC index, and documentation is strictly **رحمۃ اللہ علیہ / Rahmatullahi Alayh / رحمه الله تعالى** (never دامت برکاتہم).
