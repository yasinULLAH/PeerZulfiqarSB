# Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh) — v2.0 Dataset

Production-ready digital library dataset and single-file HTML5 web application containing **90 verified volumes**, **20,546 optimized WebP pages**, **20,528 vision-transcribed Unicode text pages (26,081,893 characters)**, and **17,184 4-language Table of Contents headings** (Urdu, English, Arabic, Roman Urdu).

## Live Hosting & Repository
- **Live Web App (GitHub Pages):** [https://yasinullah.github.io/PeerZulfiqarSB/](https://yasinullah.github.io/PeerZulfiqarSB/)
- **GitHub Repository:** [https://github.com/yasinULLAH/PeerZulfiqarSB](https://github.com/yasinULLAH/PeerZulfiqarSB)
- **Hosted Dataset Base URL:** `https://yasinullah.github.io/PeerZulfiqarSB/maktaba`

## Folder Structure

```text
PeerZulfiqarSB/
├── index.html            # Self-contained single-file HTML5 digital library app
└── maktaba/
    ├── catalog.json      # Master index of all 90 volumes
    ├── toc_index.json    # Global search index of all 17,184 4-language headings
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
- **1491.42 MB** across 90 volumes (20,546 WebP scans).
