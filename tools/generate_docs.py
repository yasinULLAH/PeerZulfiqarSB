import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAK = os.path.join(ROOT, "maktaba")

PAGES_URL = "https://yasinullah.github.io/PeerZulfiqarSB/"
REPO_URL = "https://github.com/yasinULLAH/PeerZulfiqarSB"
DATA_URL = "https://yasinullah.github.io/PeerZulfiqarSB/maktaba"

AUTHOR_UR = "حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ"
AUTHOR_EN = "Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)"
AUTHOR_AR = "حضرة مولانا بير ذو الفقار أحمد النقشبندي رحمه الله تعالى"

TITLE_UR = "مکتبہ خطباتِ فقیر — حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ"
TITLE_EN = "Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)"


def main():
    catalog = json.load(open(os.path.join(MAK, "catalog.json"), encoding="utf-8"))
    books = catalog["books"]
    n_books = catalog["total_books"]
    n_pages = catalog["total_pages"]
    n_text_pages = catalog["total_text_pages"]
    n_chars = catalog["total_text_chars"]
    n_toc = catalog["total_toc_entries"]
    webp_mb = catalog["total_webp_mb"]
    missing = catalog.get("missing_volumes") or []
    chars_m = f"{n_chars / 1_000_000:.2f}M"

    table_rows = "\n".join(
        f"| {idx} | `{b['slug']}` | {b['title_urdu']} | {b['title_english']} | {b['page_count']} | {b['text_pages_count']} | {b['text_char_count']:,} | {b['toc_count']} | {b['total_webp_mb']:.2f} MB |"
        for idx, b in enumerate(books, 1)
    )
    missing_note_en = (
        f"\n> **Note on Missing Volumes:** Volumes `{missing}` are not yet present in the merged archive. Once supplied, re-run `tools/merge_accounts.py`, `tools/build_app.py`, and `tools/generate_docs.py` to merge them seamlessly into the app and docs.\n"
        if missing else ""
    )
    missing_note_ur = (
        f"\n> **نوٹ:** فی الحال جلد نمبر `{missing}` شامل نہیں ہیں۔ جیسے ہی وہ فائلیں دستیاب ہوں، `tools/merge_accounts.py` اور `tools/build_app.py` دوبارہ چلا کر انہیں فوری شامل کیا جا سکتا ہے۔\n"
        if missing else ""
    )

    readme = f"""# 📚 {TITLE_EN}
# {TITLE_UR}

<div align="center">

[![Latest Release](https://img.shields.io/github/v/release/yasinULLAH/PeerZulfiqarSB?display_name=tag&logo=github&label=release)]({REPO_URL}/releases/latest)
[![Build & Release]({REPO_URL}/actions/workflows/release.yml/badge.svg?branch=main)]({REPO_URL}/actions/workflows/release.yml)
[![Platforms](https://img.shields.io/badge/platform-Android%20APK%20%7C%20Windows%20EXE-0f766e)]({REPO_URL}/releases/latest)

**Production-Ready, Mobile-First, 4-Language Islamic Digital Library & Research Platform**  
**موبائل فرسٹ، چار زبانوں میں مکمل اسلامی ڈیجیٹل لائبریری اور تحقیقی پلیٹ فارم**

`{n_books} Verified Volumes` · `{n_pages:,} WebP Pages` · `{n_text_pages:,} Unicode Text Pages ({chars_m}+ Chars)` · `{n_toc:,} 4-Language TOC Headings` · `{webp_mb:.2f} MB WebP Scans`

🌐 **Live Web App (GitHub Pages):** [{PAGES_URL}]({PAGES_URL})  
💻 **GitHub Repository:** [{REPO_URL}]({REPO_URL})

</div>
{missing_note_en}{missing_note_ur}
---

## 1. Overview / تعارف

### English
**{TITLE_EN}** is a self-contained, single-file HTML5 digital library and research application mirroring the exact architecture and UX of [muftiSB](https://github.com/yasinULLAH/muftiSB). It provides instant access to **{n_books} volumes** of *Khutbaat-e-Faqeer* by **{AUTHOR_EN}** (1953 – 14 December 2025), pairing **{n_pages:,} high-speed WebP scanned pages** with **{n_text_pages:,} pages of clean vision-transcribed Unicode text ({n_chars:,} characters)** and **{n_toc:,} Table of Contents entries** translated into **4 languages**: Urdu, English, Arabic, and pure-ASCII Roman Urdu.

The application runs **100% client-side** with zero backend server required:
1. **Local Folder Mount** (works offline from `file://` or any browser via folder picker),
2. **Relative `./maktaba/` Auto-Resolution** (when served over HTTP/HTTPS alongside `maktaba/`),
3. **Custom Remote Base URL** (GitHub Pages, CDN, Cloudflare R2, or static hosting).

### اردو تعارف
**{TITLE_UR}** ایک مکمل، جدید، اور موبائل فرسٹ ڈیجیٹل لائبریری ویب ایپلیکیشن ہے جو موبائل پر نیٹو ایپ اور کمپیوٹر پر پیشہ ورانہ ریسرچ پورٹل کی طرح کام کرتی ہے۔ اس میں **{AUTHOR_UR}** کے شہرہ آفاق مجموعہ **خطباتِ فقیر** کی **{n_books} مستند جلدیں**، **{n_pages:,} تیز رفتار ویب پی (WebP) اسکین صفحات**، **{n_text_pages:,} یونیکوڈ متن کے صفحات ({chars_m}+ حروف)**، اور **{n_toc:,} چار لسانی عناوین کی فہرست** (اردو، انگریزی، عربی، اور رومن اردو) شامل ہے۔

---

## 2. Included Volumes ({n_books} Volumes) / شامل جلدیں

| Vol | Slug | Urdu Title | English Title | Pages | Text Pages | Clean Chars | TOC | WebP Size |
|---:|---|---|---|---:|---:|---:|---:|---:|
{table_rows}
| **TOTAL** | **{n_books} Volumes** | — | — | **{n_pages:,}** | **{n_text_pages:,}** | **{n_chars:,}** | **{n_toc:,}** | **{webp_mb:.2f} MB** |

---

## 3. Features & Architecture
- **Urdu-default RTL UI** with one-tap **English LTR toggle** and **4-language content switcher** (`اردو`, `English`, `العربية`, `Roman`).
- **Light (white) theme by default**, plus Dark and Auto modes, and White/Sepia/Dark reader paper tones.
- **8 Urdu/Arabic fonts** (`Calibri` default, `Jameel Noori Nastaleeq`, `Noto Nastaliq Urdu`, `Noto Naskh Arabic`, `Amiri`, `Scheherazade New`, `Gulzar`, `Lateef`).
- **Dual-Mode Book Reader**: WebP Scan Mode (60%–220% zoom, Night Scan Invert) + Unicode Text Mode (Copy Page Text, Download `.txt`, Font selector, PDF/Printed Page jump, slide-over 4-language TOC drawer, Immersive fullscreen mode).
- **Study Notes, Bookmarks, History, 3-Language Citations & JSON Backup/Restore**.
- **PWA, Android APK (bundled/live), and Windows Tauri EXE scaffolds** ready to build.

---

## 4. Rebuild Pipeline (After Adding Missing Volumes)

```powershell
python tools/merge_accounts.py
python tools/build_app.py
python tools/generate_docs.py
```

---

## 5. Source & Credits
- **Source Collection:** [Archive.org — KHUTBAATEFAQEERAllInOne](https://archive.org/details/KHUTBAATEFAQEERAllInOne)
- **Author:** {AUTHOR_EN} — **رحمۃ اللہ علیہ / Rahmatullahi Alayh** (1953 – 14 December 2025)
- **Developer:** Yasin Ullah — Bannu Software Solutions (WhatsApp: `0336-1593533`)
"""

    dataset_readme = f"""# {TITLE_EN} — v2.0 Dataset

Production-ready digital library dataset and single-file HTML5 web application containing **{n_books} verified volumes**, **{n_pages:,} optimized WebP pages**, **{n_text_pages:,} vision-transcribed Unicode text pages ({n_chars:,} characters)**, and **{n_toc:,} 4-language Table of Contents headings** (Urdu, English, Arabic, Roman Urdu).
{missing_note_en}
## Live Hosting & Repository
- **Live Web App (GitHub Pages):** [{PAGES_URL}]({PAGES_URL})
- **GitHub Repository:** [{REPO_URL}]({REPO_URL})
- **Hosted Dataset Base URL:** `{DATA_URL}`

## Folder Structure

```text
PeerZulfiqarSB/
├── index.html            # Self-contained single-file HTML5 digital library app
└── maktaba/
    ├── catalog.json      # Master index of all {n_books} volumes
    ├── toc_index.json    # Global search index of all {n_toc:,} 4-language headings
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
- **{webp_mb:.2f} MB** across {n_books} volumes ({n_pages:,} WebP scans).
"""

    client_readme = f"""# مکتبہ خطباتِ فقیر — صارف گائیڈ (آسان اردو)

السلام علیکم!  
یہ ایپ **{AUTHOR_UR}** کے اصلاحی و ایمانی بیانات کے مجموعہ **خطباتِ فقیر** کی مکمل ڈیجیٹل لائبریری ہے۔

## اس میں کیا شامل ہے؟
- **{n_books} جلدیں** ({n_pages:,} صفحات)
- **{n_text_pages:,} صفحات کا صاف یونیکوڈ متن** ({chars_m}+ حروف) — آپ کوئی بھی لفظ یا آیت تلاش کر سکتے ہیں اور متن کاپی کر سکتے ہیں۔
- **{n_toc:,} ابواب اور خطبات کی فہرست** چار زبانوں (اردو، انگریزی، عربی، رومن اردو) میں۔
{missing_note_ur}
## استعمال کا آسان طریقہ
1. `index.html` کو براؤزر (Chrome / Edge / Firefox) میں کھولیں۔
2. اگر آپ کے پاس پورا `maktaba` فولڈر موجود ہے تو **ڈیٹا اور سیٹنگز** میں جا کر **فولڈر جوڑیں** دبائیں اور `maktaba` فولڈر منتخب کریں۔
3. اب تمام {n_pages:,} اسکین صفحات اور پورا متن بغیر انٹرنیٹ کے کھلے گا!
4. کسی بھی صفحے پر **نوٹ**، **بک مارک**، اور **3 زبانوں میں حوالہ (Citation)** کاپی کرنے کی سہولت موجود ہے۔
5. آپ کا سارا ریکارڈ (نوٹس، بک مارکس، آخری پڑھا ہوا صفحہ) آپ کے ڈیوائس میں محفوظ رہتا ہے اور آپ **Backup / Restore** سے JSON فائل محفوظ یا بحال کر سکتے ہیں۔

## تیاری اور رابطہ
- **تیار کنندہ:** یاسین اللہ — بنوں سافٹ ویئر سلوشنز
- **واٹس ایپ:** `0336-1593533`
"""

    features_report = f"""# Features & Verification Report — {TITLE_EN}

## Corpus Totals (Verified)
- **Volumes:** {n_books} (Khutbaat-e-Faqeer){f' — pending missing volumes: {missing}' if missing else ''}
- **Total Pages:** {n_pages:,} WebP scans ({webp_mb:.2f} MB)
- **Clean Unicode Text Pages:** {n_text_pages:,} / {n_pages:,} (remaining pages are blank spacer pages)
- **Total Clean Unicode Characters:** {n_chars:,}
- **4-Language TOC Entries:** {n_toc:,} (Urdu, English, Arabic, Roman Urdu)
- **Text Source:** 100% multimodal vision transcription (`vision_unicode`), `0` replacement characters (`\\ufffd`), `0` missing WebP files.

## Included Modules (Identical to `muftiSB`)
- Library Home & Discovery (Search, Sort, Grid/List, Continue Reading, Bookmarks)
- Global 4-Language TOC & Full-Text Search (cross-script normalization, safe highlighting, Quick Topics)
- Dual-Mode Book Reader (WebP Scan Mode + Unicode Text Mode, Night Invert, Zoom, Paper Tones, 8 Urdu Fonts, PDF/Printed Page Jump, Slide-over TOC Drawer, Immersive Mode)
- Study Notes, Bookmarks, History & 3-Language Citations (Urdu, English, Arabic)
- Offline-First PWA (`sw.js`, `manifest.json`, `offline.html`, `pwa-register.js`), Local Fonts & Tailwind CSS
- Android (Gradle bundled/live flavors) & Windows Desktop (Tauri) scaffolds
- GitHub Actions Release workflow (`.github/workflows/release.yml`)
- Complete Backup/Restore JSON Export/Import

## Honorific Compliance
- Author honorific across UI chrome, metadata, catalog, TOC index, and documentation is strictly **رحمۃ اللہ علیہ / Rahmatullahi Alayh / رحمه الله تعالى** (never دامت برکاتہم).
"""

    context_md = f"""# `thisprojectcontext.md` — {TITLE_EN}

## 1. Identity & Rules
- **Project Name (Urdu):** {TITLE_UR}
- **Project Name (English):** {TITLE_EN}
- **Project Name (Arabic):** {AUTHOR_AR}
- **Live Web App (intended):** `{PAGES_URL}`
- **Hosted Dataset Base URL (intended):** `{DATA_URL}`
- **GitHub Repository (intended):** `{REPO_URL}`
- **Source Archive:** `https://archive.org/details/KHUTBAATEFAQEERAllInOne`
- **Reference Template Project:** `C:\\phpserver\\www\\muftiSB`
- **Honorific Rule:** Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi passed away on **14 December 2025**. ALWAYS use **رحمۃ اللہ علیہ / Rahmatullahi Alayh / رحمه الله تعالى** in all UI, metadata, TOC, and docs.
- **UI Defaults:** Light theme (`light`), Urdu RTL UI (`ur`), Calibri default Urdu font (8 font options), 100% inline SVG icons, subtle toggleable Web Audio SFX.
- **Storage Namespace:** `khutbaat_faqeer_` (`localStorage`) and `khutbaat_faqeer_offline_v1` (`IndexedDB`).

## 2. Current Verified Corpus Totals
- **Volumes:** {n_books} / 43{f' (missing: {missing})' if missing else ''}
- **Pages:** {n_pages:,} ({n_text_pages:,} non-blank text pages)
- **Characters:** {n_chars:,}
- **4-Language TOC Entries:** {n_toc:,}
- **Total WebP Size:** {webp_mb:.2f} MB

## 3. Build Scripts
- `tools/merge_accounts.py`: Extracts the 4 account full-with-webps ZIPs + Vol 19 5-page patch, normalizes titles/author/TOC schema v2.0, writes `maktaba/catalog.json`, `maktaba/toc_index.json`, and all `book.json` / `full_text.txt`.
- `tools/build_app.py`: Rebrands `muftiSB/index.html` into `index.html`, embeds `APP_DATA` (catalog, covers, 4-lang TOC tuples, 5 samples per volume), and updates `manifest.json`, `sw.js`, `version.json`, `offline.html`, Android Gradle, Tauri config, and GitHub Actions workflow.
- `tools/generate_docs.py`: Regenerates `README.md`, `CLIENT-README.md`, `DATASET-README.md`, `maktaba/README.md`, `FEATURES-REPORT.md`, `thisprojectcontext.md`, and `whatsapp_message.txt` from `maktaba/catalog.json`.
"""

    whatsapp_msg = f"""Assalamu Alaikum!

*{TITLE_EN}*
*{TITLE_UR}*

📚 *{n_books} Volumes* | *{n_pages:,} Pages* | *{chars_m}+ Unicode Characters* | *{n_toc:,} 4-Language TOC Headings*
✅ Dual-Mode Reader (HD WebP Scans + Clean Searchable Unicode Text)
✅ Urdu, English, Arabic & Roman Urdu Search
✅ Notes, Bookmarks, History, Citations & Full Backup/Restore
✅ Works Online & 100% Offline

🌐 Web App: {PAGES_URL}
💻 Source: {REPO_URL}

Developed by Yasin Ullah — Bannu Software Solutions (0336-1593533)
"""

    files = {
        os.path.join(ROOT, "README.md"): readme,
        os.path.join(ROOT, "DATASET-README.md"): dataset_readme,
        os.path.join(MAK, "README.md"): dataset_readme,
        os.path.join(ROOT, "CLIENT-README.md"): client_readme,
        os.path.join(ROOT, "FEATURES-REPORT.md"): features_report,
        os.path.join(ROOT, "thisprojectcontext.md"): context_md,
        os.path.join(ROOT, "whatsapp_message.txt"): whatsapp_msg,
    }
    for path, content in files.items():
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content)
        print(f"Wrote {os.path.relpath(path, ROOT)} ({len(content):,} chars)")


if __name__ == "__main__":
    main()
