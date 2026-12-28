# 📚 Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)
# مکتبہ خطباتِ فقیر — حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ

<div align="center">

[![Latest Release](https://img.shields.io/github/v/release/yasinULLAH/PeerZulfiqarSB?display_name=tag&logo=github&label=release)](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/latest)
[![Build & Release](https://github.com/yasinULLAH/PeerZulfiqarSB/actions/workflows/release.yml/badge.svg?branch=main)](https://github.com/yasinULLAH/PeerZulfiqarSB/actions/workflows/release.yml)
[![Platforms](https://img.shields.io/badge/platform-Android%20APK%20%7C%20Windows%20EXE-0f766e)](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/latest)

**Production-Ready, Mobile-First, 4-Language Islamic Digital Library & Research Platform**  
**موبائل فرسٹ، چار زبانوں میں مکمل اسلامی ڈیجیٹل لائبریری اور تحقیقی پلیٹ فارم**

`38 Verified Volumes` · `10,067 WebP Pages` · `10,064 Unicode Text Pages (12.42M+ Chars)` · `10,437 4-Language TOC Headings` · `761.96 MB WebP Scans`

🌐 **Live Web App (GitHub Pages):** [https://yasinullah.github.io/PeerZulfiqarSB/](https://yasinullah.github.io/PeerZulfiqarSB/)  
💻 **GitHub Repository:** [https://github.com/yasinULLAH/PeerZulfiqarSB](https://github.com/yasinULLAH/PeerZulfiqarSB)

</div>

> **Note on Missing Volumes:** Volumes `[22, 23, 24, 25, 26]` are not yet present in the merged archive. Once supplied, re-run `tools/merge_accounts.py`, `tools/build_app.py`, and `tools/generate_docs.py` to merge them seamlessly into the app and docs.

> **نوٹ:** فی الحال جلد نمبر `[22, 23, 24, 25, 26]` شامل نہیں ہیں۔ جیسے ہی وہ فائلیں دستیاب ہوں، `tools/merge_accounts.py` اور `tools/build_app.py` دوبارہ چلا کر انہیں فوری شامل کیا جا سکتا ہے۔

---

## 1. Overview / تعارف

### English
**Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)** is a self-contained, single-file HTML5 digital library and research application mirroring the exact architecture and UX of [muftiSB](https://github.com/yasinULLAH/muftiSB). It provides instant access to **38 volumes** of *Khutbaat-e-Faqeer* by **Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)** (1953 – 14 December 2025), pairing **10,067 high-speed WebP scanned pages** with **10,064 pages of clean vision-transcribed Unicode text (12,415,949 characters)** and **10,437 Table of Contents entries** translated into **4 languages**: Urdu, English, Arabic, and pure-ASCII Roman Urdu.

The application runs **100% client-side** with zero backend server required:
1. **Local Folder Mount** (works offline from `file://` or any browser via folder picker),
2. **Relative `./maktaba/` Auto-Resolution** (when served over HTTP/HTTPS alongside `maktaba/`),
3. **Custom Remote Base URL** (GitHub Pages, CDN, Cloudflare R2, or static hosting).

### اردو تعارف
**مکتبہ خطباتِ فقیر — حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ** ایک مکمل، جدید، اور موبائل فرسٹ ڈیجیٹل لائبریری ویب ایپلیکیشن ہے جو موبائل پر نیٹو ایپ اور کمپیوٹر پر پیشہ ورانہ ریسرچ پورٹل کی طرح کام کرتی ہے۔ اس میں **حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ** کے شہرہ آفاق مجموعہ **خطباتِ فقیر** کی **38 مستند جلدیں**، **10,067 تیز رفتار ویب پی (WebP) اسکین صفحات**، **10,064 یونیکوڈ متن کے صفحات (12.42M+ حروف)**، اور **10,437 چار لسانی عناوین کی فہرست** (اردو، انگریزی، عربی، اور رومن اردو) شامل ہے۔

---

## 2. Included Volumes (38 Volumes) / شامل جلدیں

| Vol | Slug | Urdu Title | English Title | Pages | Text Pages | Clean Chars | TOC | WebP Size |
|---:|---|---|---|---:|---:|---:|---:|---:|
| 1 | `khutbaat-e-faqeer-vol-01` | خطباتِ فقیر (جلد 1) | Khutbaat-e-Faqeer (Volume 1) | 265 | 265 | 331,064 | 387 | 19.92 MB |
| 2 | `khutbaat-e-faqeer-vol-02` | خطباتِ فقیر (جلد 2) | Khutbaat-e-Faqeer (Volume 2) | 225 | 225 | 356,325 | 319 | 18.34 MB |
| 3 | `khutbaat-e-faqeer-vol-03` | خطباتِ فقیر (جلد 3) | Khutbaat-e-Faqeer (Volume 3) | 241 | 241 | 315,033 | 302 | 16.88 MB |
| 4 | `khutbaat-e-faqeer-vol-04` | خطباتِ فقیر (جلد 4) | Khutbaat-e-Faqeer (Volume 4) | 241 | 241 | 327,006 | 368 | 15.65 MB |
| 5 | `khutbaat-e-faqeer-vol-05` | خطباتِ فقیر (جلد 5) | Khutbaat-e-Faqeer (Volume 5) | 305 | 305 | 410,851 | 474 | 23.70 MB |
| 6 | `khutbaat-e-faqeer-vol-06` | خطباتِ فقیر (جلد 6) | Khutbaat-e-Faqeer (Volume 6) | 257 | 257 | 323,719 | 367 | 18.01 MB |
| 7 | `khutbaat-e-faqeer-vol-07` | خطباتِ فقیر (جلد 7) | Khutbaat-e-Faqeer (Volume 7) | 273 | 273 | 354,850 | 385 | 26.86 MB |
| 8 | `khutbaat-e-faqeer-vol-08` | خطباتِ فقیر (جلد 8) | Khutbaat-e-Faqeer (Volume 8) | 255 | 255 | 289,394 | 270 | 18.53 MB |
| 9 | `khutbaat-e-faqeer-vol-09` | خطباتِ فقیر (جلد 9) | Khutbaat-e-Faqeer (Volume 9) | 279 | 279 | 334,856 | 263 | 20.08 MB |
| 10 | `khutbaat-e-faqeer-vol-10` | خطباتِ فقیر (جلد 10) | Khutbaat-e-Faqeer (Volume 10) | 281 | 281 | 343,448 | 222 | 19.93 MB |
| 11 | `khutbaat-e-faqeer-vol-11` | خطباتِ فقیر (جلد 11) | Khutbaat-e-Faqeer (Volume 11) | 273 | 273 | 363,378 | 187 | 21.26 MB |
| 12 | `khutbaat-e-faqeer-vol-12` | خطباتِ فقیر (جلد 12) | Khutbaat-e-Faqeer (Volume 12) | 273 | 273 | 358,652 | 193 | 18.48 MB |
| 13 | `khutbaat-e-faqeer-vol-13` | خطباتِ فقیر (جلد 13) | Khutbaat-e-Faqeer (Volume 13) | 281 | 281 | 369,160 | 211 | 18.38 MB |
| 14 | `khutbaat-e-faqeer-vol-14` | خطباتِ فقیر (جلد 14) | Khutbaat-e-Faqeer (Volume 14) | 289 | 289 | 364,714 | 303 | 16.43 MB |
| 15 | `khutbaat-e-faqeer-vol-15` | خطباتِ فقیر (جلد 15) | Khutbaat-e-Faqeer (Volume 15) | 281 | 280 | 358,588 | 288 | 16.62 MB |
| 16 | `khutbaat-e-faqeer-vol-16` | خطباتِ فقیر (جلد 16) | Khutbaat-e-Faqeer (Volume 16) | 273 | 272 | 334,153 | 241 | 17.11 MB |
| 17 | `khutbaat-e-faqeer-vol-17` | خطباتِ فقیر (جلد 17) | Khutbaat-e-Faqeer (Volume 17) | 281 | 281 | 334,907 | 277 | 17.21 MB |
| 18 | `khutbaat-e-faqeer-vol-18` | خطباتِ فقیر (جلد 18) | Khutbaat-e-Faqeer (Volume 18) | 265 | 264 | 308,856 | 265 | 15.52 MB |
| 19 | `khutbaat-e-faqeer-vol-19` | خطباتِ فقیر (جلد 19) | Khutbaat-e-Faqeer (Volume 19) | 289 | 289 | 371,388 | 343 | 17.88 MB |
| 20 | `khutbaat-e-faqeer-vol-20` | خطباتِ فقیر (جلد 20) | Khutbaat-e-Faqeer (Volume 20) | 273 | 273 | 332,806 | 240 | 16.31 MB |
| 21 | `khutbaat-e-faqeer-vol-21` | خطباتِ فقیر (جلد 21) | Khutbaat-e-Faqeer (Volume 21) | 257 | 257 | 321,370 | 283 | 15.54 MB |
| 27 | `khutbaat-e-faqeer-vol-27` | خطباتِ فقیر (جلد 27) | Khutbaat-e-Faqeer (Volume 27) | 256 | 256 | 338,425 | 174 | 25.49 MB |
| 28 | `khutbaat-e-faqeer-vol-28` | خطباتِ فقیر (جلد 28) | Khutbaat-e-Faqeer (Volume 28) | 253 | 253 | 301,896 | 276 | 23.69 MB |
| 29 | `khutbaat-e-faqeer-vol-29` | خطباتِ فقیر (جلد 29) | Khutbaat-e-Faqeer (Volume 29) | 277 | 277 | 335,400 | 244 | 23.39 MB |
| 30 | `khutbaat-e-faqeer-vol-30` | خطباتِ فقیر (جلد 30) | Khutbaat-e-Faqeer (Volume 30) | 261 | 261 | 320,936 | 280 | 21.89 MB |
| 31 | `khutbaat-e-faqeer-vol-31` | خطباتِ فقیر (جلد 31) | Khutbaat-e-Faqeer (Volume 31) | 248 | 248 | 312,159 | 266 | 23.25 MB |
| 32 | `khutbaat-e-faqeer-vol-32` | خطباتِ فقیر (جلد 32) | Khutbaat-e-Faqeer (Volume 32) | 225 | 225 | 272,594 | 221 | 19.61 MB |
| 33 | `khutbaat-e-faqeer-vol-33` | خطباتِ فقیر (جلد 33) | Khutbaat-e-Faqeer (Volume 33) | 244 | 244 | 291,650 | 224 | 22.20 MB |
| 34 | `khutbaat-e-faqeer-vol-34` | خطباتِ فقیر (جلد 34) | Khutbaat-e-Faqeer (Volume 34) | 261 | 261 | 302,916 | 216 | 23.76 MB |
| 35 | `khutbaat-e-faqeer-vol-35` | خطباتِ فقیر (جلد 35) | Khutbaat-e-Faqeer (Volume 35) | 260 | 260 | 298,761 | 247 | 23.08 MB |
| 36 | `khutbaat-e-faqeer-vol-36` | خطباتِ فقیر (جلد 36) | Khutbaat-e-Faqeer (Volume 36) | 280 | 280 | 330,737 | 234 | 24.46 MB |
| 37 | `khutbaat-e-faqeer-vol-37` | خطباتِ فقیر (جلد 37) | Khutbaat-e-Faqeer (Volume 37) | 256 | 256 | 308,303 | 202 | 21.83 MB |
| 38 | `khutbaat-e-faqeer-vol-38` | خطباتِ فقیر (جلد 38) | Khutbaat-e-Faqeer (Volume 38) | 275 | 275 | 331,238 | 297 | 18.14 MB |
| 39 | `khutbaat-e-faqeer-vol-39` | خطباتِ فقیر (جلد 39) | Khutbaat-e-Faqeer (Volume 39) | 273 | 273 | 314,611 | 300 | 21.19 MB |
| 40 | `khutbaat-e-faqeer-vol-40` | خطباتِ فقیر (جلد 40) | Khutbaat-e-Faqeer (Volume 40) | 252 | 252 | 273,429 | 267 | 19.44 MB |
| 41 | `khutbaat-e-faqeer-vol-41` | خطباتِ فقیر (جلد 41) | Khutbaat-e-Faqeer (Volume 41) | 262 | 262 | 293,797 | 264 | 20.92 MB |
| 42 | `khutbaat-e-faqeer-vol-42` | خطباتِ فقیر (جلد 42) | Khutbaat-e-Faqeer (Volume 42) | 269 | 269 | 293,184 | 272 | 22.50 MB |
| 43 | `khutbaat-e-faqeer-vol-43` | خطباتِ فقیر (جلد 43) | Khutbaat-e-Faqeer (Volume 43) | 258 | 258 | 291,395 | 265 | 18.47 MB |
| **TOTAL** | **38 Volumes** | — | — | **10,067** | **10,064** | **12,415,949** | **10,437** | **761.96 MB** |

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
- **Author:** Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh) — **رحمۃ اللہ علیہ / Rahmatullahi Alayh** (1953 – 14 December 2025)
- **Developer:** Yasin Ullah — Bannu Software Solutions (WhatsApp: `0336-1593533`)
