# `thisprojectcontext.md` — Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)

## 1. Identity & Rules
- **Project Name (Urdu):** مکتبہ خطباتِ فقیر — حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ
- **Project Name (English):** Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)
- **Project Name (Arabic):** حضرة مولانا بير ذو الفقار أحمد النقشبندي رحمه الله تعالى
- **Live Web App (intended):** `https://yasinullah.github.io/PeerZulfiqarSB/`
- **Hosted Dataset Base URL (intended):** `https://yasinullah.github.io/PeerZulfiqarSB/maktaba`
- **GitHub Repository (intended):** `https://github.com/yasinULLAH/PeerZulfiqarSB`
- **Source Archive:** `https://archive.org/details/KHUTBAATEFAQEERAllInOne`
- **Reference Template Project:** `C:\phpserver\www\muftiSB`
- **Honorific Rule:** Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi passed away on **14 December 2025**. ALWAYS use **رحمۃ اللہ علیہ / Rahmatullahi Alayh / رحمه الله تعالى** in all UI, metadata, TOC, and docs.
- **UI Defaults:** Light theme (`light`), Urdu RTL UI (`ur`), Calibri default Urdu font (8 font options), 100% inline SVG icons, subtle toggleable Web Audio SFX.
- **Storage Namespace:** `khutbaat_faqeer_` (`localStorage`) and `khutbaat_faqeer_offline_v1` (`IndexedDB`).

## 2. Current Verified Corpus Totals
- **Volumes:** 90 / 43
- **Pages:** 20,546 (20,528 non-blank text pages)
- **Characters:** 26,081,893
- **4-Language TOC Entries:** 17,184
- **Total WebP Size:** 1491.42 MB

## 3. Build Scripts
- `tools/merge_accounts.py`: Extracts the 4 account full-with-webps ZIPs + Vol 19 5-page patch, normalizes titles/author/TOC schema v2.0, writes `maktaba/catalog.json`, `maktaba/toc_index.json`, and all `book.json` / `full_text.txt`.
- `tools/build_app.py`: Rebrands `muftiSB/index.html` into `index.html`, embeds `APP_DATA` (catalog, covers, 4-lang TOC tuples, 5 samples per volume), and updates `manifest.json`, `sw.js`, `version.json`, `offline.html`, Android Gradle, Tauri config, and GitHub Actions workflow.
- `tools/generate_docs.py`: Regenerates `README.md`, `CLIENT-README.md`, `DATASET-README.md`, `maktaba/README.md`, `FEATURES-REPORT.md`, `thisprojectcontext.md`, and `whatsapp_message.txt` from `maktaba/catalog.json`.
