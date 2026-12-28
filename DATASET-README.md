# Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh) — v2.0 Dataset

Production-ready digital library dataset and single-file HTML5 web application containing **71 verified volumes**, **16,943 optimized WebP pages**, **16,937 vision-transcribed Unicode text pages (21,723,865 characters)**, and **15,475 4-language Table of Contents headings** (Urdu, English, Arabic, Roman Urdu).

## Live Hosting & Repository
- **Live Web App (GitHub Pages):** [https://yasinullah.github.io/PeerZulfiqarSB/](https://yasinullah.github.io/PeerZulfiqarSB/)
- **GitHub Repository:** [https://github.com/yasinULLAH/PeerZulfiqarSB](https://github.com/yasinULLAH/PeerZulfiqarSB)
- **Hosted Dataset Base URL:** `https://yasinullah.github.io/PeerZulfiqarSB/maktaba`

## Folder Structure

```text
PeerZulfiqarSB/
├── index.html            # Self-contained single-file HTML5 digital library app
└── maktaba/
    ├── catalog.json      # Master index of all 71 volumes
    ├── toc_index.json    # Global search index of all 15,475 4-language headings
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
- **1245.52 MB** across 71 volumes (16,943 WebP scans).
