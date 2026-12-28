# Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh) — v2.0 Dataset

Production-ready digital library dataset and single-file HTML5 web application containing **38 verified volumes**, **10,067 optimized WebP pages**, **10,064 vision-transcribed Unicode text pages (12,415,949 characters)**, and **10,437 4-language Table of Contents headings** (Urdu, English, Arabic, Roman Urdu).

> **Note on Missing Volumes:** Volumes `[22, 23, 24, 25, 26]` are not yet present in the merged archive. Once supplied, re-run `tools/merge_accounts.py`, `tools/build_app.py`, and `tools/generate_docs.py` to merge them seamlessly into the app and docs.

## Live Hosting & Repository
- **Live Web App (GitHub Pages):** [https://yasinullah.github.io/PeerZulfiqarSB/](https://yasinullah.github.io/PeerZulfiqarSB/)
- **GitHub Repository:** [https://github.com/yasinULLAH/PeerZulfiqarSB](https://github.com/yasinULLAH/PeerZulfiqarSB)
- **Hosted Dataset Base URL:** `https://yasinullah.github.io/PeerZulfiqarSB/maktaba`

## Folder Structure

```text
PeerZulfiqarSB/
├── index.html            # Self-contained single-file HTML5 digital library app
└── maktaba/
    ├── catalog.json      # Master index of all 38 volumes
    ├── toc_index.json    # Global search index of all 10,437 4-language headings
    ├── README.md         # Schema & integration guide
    └── books/
        └── khutbaat-e-faqeer-vol-XX/
            ├── book.json     # Full metadata, 4-language TOC, and per-page Unicode text
            ├── full_text.txt # Clean page-marked plain Unicode text export
            ├── cover.webp    # Optimized cover thumbnail
            └── pages/
                └── page-0001.webp ...
```

## 4-Language TOC Fields
Every TOC entry in `toc_index.json` and `books/<slug>/book.json` includes:
- `title_urdu` — Verified Urdu Unicode
- `title_english` — Scholarly English
- `title_arabic` — Classical/Modern Standard Arabic (الفصحى)
- `title_roman_urdu` — Pure ASCII Roman Urdu for fast phonetic search

## Total WebP Footprint
- **761.96 MB** across 38 volumes (10,067 WebP scans).
