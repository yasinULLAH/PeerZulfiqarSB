# Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh) — v2.0 Dataset

Production-ready digital library dataset and offline-first HTML5 web application containing **90 verified volumes** (`44/44` *Khutbaat-e-Faqeer* + `46` standalone books), **20,546 optimized & auto-cropped WebP pages**, **20,528 vision-transcribed Unicode text pages (26,081,893 characters)**, **17,184 core 4-language Table of Contents headings** (Urdu, English, Arabic, Roman Urdu), **5,544 supplemental Urdu headings** (`0Khutbat` + `Maktaba Jibreel`), **280 Urdu synonym groups (732 terms)**, and a **10.95 MB gzip-compressed full-text search bundle** (`matan_index.json.gz`).

## Live Hosting & Repository
- **Live Web App (GitHub Pages):** [https://yasinullah.github.io/PeerZulfiqarSB/](https://yasinullah.github.io/PeerZulfiqarSB/)
- **GitHub Repository:** [https://github.com/yasinULLAH/PeerZulfiqarSB](https://github.com/yasinULLAH/PeerZulfiqarSB)
- **Hosted Dataset Base URL:** `https://yasinullah.github.io/PeerZulfiqarSB/maktaba`

## Folder Structure

```text
PeerZulfiqarSB/
├── index.html               # Lean (~396 KB) HTML5 digital library app shell
├── app_data.js              # Split window.__APP_DATA__ payload (6.72 MB)
└── maktaba/
    ├── catalog.json         # Master index of all 90 volumes + archive SHA-256 metadata
    ├── toc_index.json       # Core global search index of all 17,184 4-language headings
    ├── extra_toc_index.json # 5,544 alternate Urdu headings (0Khutbat + Maktaba Jibreel)
    ├── search_synonyms.json # 280 Urdu synonym groups (732 terms) for query expansion
    ├── matan_index.json.gz  # 10.95 MB gzip-9 full-text search bundle (all 90 books)
    ├── README.md            # Schema & integration guide
    ├── downloads/           # 90 per-volume compact offline ZIP archives (<slug>.zip)
    └── books/
        └── khutbaat-e-faqeer-vol-XX/
            ├── book.json     # Full metadata, 4-language TOC, and per-page Unicode text
            ├── full_text.txt # Clean page-marked plain Unicode text export
            ├── cover.webp    # Optimized cover thumbnail
            └── pages/
                └── page-0001.webp ...
```

## 4-Language TOC Fields
Every core TOC entry in `toc_index.json` and `books/<slug>/book.json` includes:
- `title_urdu` — Verified Urdu Unicode
- `title_english` — Scholarly English
- `title_arabic` — Classical/Modern Standard Arabic (الفصحى)
- `title_roman_urdu` — Pure ASCII Roman Urdu for fast phonetic search

## Supplemental Search & Full-Text Files
- **`extra_toc_index.json` (5,544 entries):** Alternate Urdu headings extracted from `0Khutbat/data.AM` (`1,009` entries across Khutbaat vols 11, 29, 30, 31, 39, 40, 41) and `Maktaba Jibreel/islahi_books.jsonl` (`4,535` entries). Core 4-language TOC remains untouched.
- **`search_synonyms.json` (280 groups / 732 terms):** Array of synonym string arrays used by the search engine to expand Urdu/Islamic queries (e.g., `["توبہ", "استغفار", "ندامت", "رجوع"]`).
- **`matan_index.json.gz` (10.95 MB / `11,478,078` bytes):** Gzip level-9 JSON bundle with schema `{"v": 1, "books": {"<slug>": [[page_number, printed_page, text], ...]}}`, auto-loaded silently in the browser via `DecompressionStream('gzip')` and cached in IndexedDB (`__matan_bundle_v1`).

## Per-Book & Archive Schemas
- **`catalog.json`:** `schema_version` (`"2.0"`), `default_book_slug` (`"khutbaat-e-faqeer-vol-01"`), `total_books` (`90`), `total_pages` (`20546`), `total_text_pages` (`20528`), `total_text_chars` (`26081893`), `total_toc_entries` (`17184`), `total_webp_mb` (`1439.01`), `total_archive_mb` (`1543.99`), `missing_volumes` (`[]`), `archives` map, and `books[]` entries with `archive`, `archive_bytes`, and `archive_sha256`.
- **`books/<slug>/book.json`:** Full metadata, `toc[]`, `headings_by_page`, and `pages[]` (`page_number`, `printed_page`, `image`, `width`, `height`, `size_bytes`, `text_source: "vision_unicode"`, `text`, `detected_headings`, `toc_headings`).
- **`downloads/<slug>.zip`:** `book.json` and `full_text.txt` compressed with `ZIP_DEFLATED` (`compresslevel=9`); `cover.webp` and `pages/*.webp` stored with `ZIP_STORED`.

## Optimization & Footprint Specs
- **Total WebP Footprint:** **`1,439.01 MB`** across 90 volumes (20,546 WebP scans) — reduced from `1,491.42 MB` after `tools/autocrop_webp.py` v3 margin/watermark/shadow trimming passes.
- **Compression (`tools/compress_webp.py`):** Pages max edge `1280px` (`quality=70`), covers max edge `700px` (`quality=78`), `method=6`, `smart_subsampling=True`, `use_sharp_yuv=True` (replaces only when strictly smaller).
- **Auto-Crop v3 (`tools/autocrop_webp.py`):** `INK_THRESH=178`, 5×5 despeckle, edge-bar/blue-watermark/side-shadow stripping, `2%–68%` safety bounds, re-encodes at `WEBP_QUALITY=68`.
- **Offline `.zip` Archives (`maktaba/downloads/`):** `1,543.99 MiB` recorded in `catalog.json` (`1,582.61 MiB` actual sum on disk across 90 files — run `python tools/finalize_dataset.py` to resync `archive_bytes` / `archive_sha256` after manual archive refreshes).

## Honorific Compliance
Author honorific across catalog, metadata, TOC index, UI, and documentation is strictly **رحمۃ اللہ علیہ / Rahmatullahi Alayh / رحمه الله تعالى** (Hazrat passed away on 14 December 2025). Verbatim printed book page text is preserved as-is.
