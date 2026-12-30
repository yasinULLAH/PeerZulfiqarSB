# 📚 Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)
# مکتبہ خطباتِ فقیر — حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ

<div align="center">

[![Latest Release](https://img.shields.io/github/v/release/yasinULLAH/PeerZulfiqarSB?display_name=tag&logo=github&label=release)](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/latest)
[![Build & Release](https://github.com/yasinULLAH/PeerZulfiqarSB/actions/workflows/release.yml/badge.svg?branch=main)](https://github.com/yasinULLAH/PeerZulfiqarSB/actions/workflows/release.yml)
[![Platforms](https://img.shields.io/badge/platform-Android%20APK%20%7C%20Windows%20EXE-0f766e)](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/latest)

**Production-Ready, Mobile-First, 4-Language Islamic Digital Library & Research Platform**  
**موبائل فرسٹ، چار زبانوں میں مکمل اسلامی ڈیجیٹل لائبریری اور تحقیقی پلیٹ فارم**

`90 Verified Volumes` · `20,546 WebP Pages` · `20,528 Unicode Text Pages (26.08M+ Chars)` · `17,184 4-Language TOC Headings` · `1491.42 MB WebP Scans`

🌐 **Live Web App (GitHub Pages):** [https://yasinullah.github.io/PeerZulfiqarSB/](https://yasinullah.github.io/PeerZulfiqarSB/)  
💻 **GitHub Repository:** [https://github.com/yasinULLAH/PeerZulfiqarSB](https://github.com/yasinULLAH/PeerZulfiqarSB)

</div>

<!-- DOWNLOADS:START -->
## 📥 Download the App / ایپ ڈاؤن لوڈ کریں

Latest release: [v1.0.19](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/tag/v1.0.19)

| Download | Platform | What it is |
|---|---|---|
| [**Khutbaat-e-Faqeer-v1.0.19-offline.apk**](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/download/v1.0.19/Khutbaat-e-Faqeer-v1.0.19-offline.apk) | Android | **Offline APK** - the full app and all 90 books & volumes are inside the file. Works with no internet, ever. Install the newer APK to update (your data is kept). |
| [**Khutbaat-e-Faqeer-live.apk**](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/latest/download/Khutbaat-e-Faqeer-live.apk) | Android | **Live APK** - install once and forget. Needs internet only for the first launch, then updates itself from the web. **Recommended for daily use.** |
| [**Khutbaat-e-Faqeer-portable.exe**](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/latest/download/Khutbaat-e-Faqeer-portable.exe) | Windows 10 / 11 | **Portable EXE** - a single file, no installer, works offline, runs from a USB stick. |
| [**Open in browser (PWA)**](https://yasinullah.github.io/PeerZulfiqarSB/) | Any device | Open the live web app, then use *Install app* / *Add to Home screen*. Works offline after the first visit. |
| [SHA256SUMS.txt](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/download/v1.0.19/SHA256SUMS.txt) | All | SHA-256 checksums to verify your download. |

**Which one should I pick?**

- **Live APK** is the best daily driver. After the first launch with internet, its service worker caches the app so it keeps working offline, and every new version arrives automatically on the next launch. Open *Data & Settings* and tap *Download Everything for Offline Use* to keep all 20,546 page scans on the phone as well (about 1.49 GB).
- **Offline APK** is a frozen copy for archives and for phones that will never see the internet. To update it, install the newer offline APK over the old one.
- Both APKs are signed with the same permanent release key, so each one installs over its own older versions without uninstalling and without losing data. The Live APK is a **separate Android app** (package `.live`): its data is not shared with the Offline APK, so use *Backup / Restore* in the app to move your notes and bookmarks between them.
- If an update is not visible yet, GitHub Pages may need about 10 minutes - fully close and reopen the app once.
- If an Android installer (for example Infinix XOS) hangs on *Installing...*, temporarily turn **Play Protect off** while installing.
- Windows SmartScreen may warn about the unsigned EXE: click *More info*, then *Run anyway*.
<!-- DOWNLOADS:END -->


---

## 1. Overview / تعارف

### English
**Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)** is a self-contained, single-file HTML5 digital library and research application mirroring the exact architecture and UX of [muftiSB](https://github.com/yasinULLAH/muftiSB). It provides instant access to **90 volumes** of *Khutbaat-e-Faqeer* by **Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)** (1953 – 14 December 2025), pairing **20,546 high-speed WebP scanned pages** with **20,528 pages of clean vision-transcribed Unicode text (26,081,893 characters)** and **17,184 Table of Contents entries** translated into **4 languages**: Urdu, English, Arabic, and pure-ASCII Roman Urdu.

The application runs **100% client-side** with zero backend server required:
1. **Local Folder Mount** (works offline from `file://` or any browser via folder picker),
2. **Relative `./maktaba/` Auto-Resolution** (when served over HTTP/HTTPS alongside `maktaba/`),
3. **Custom Remote Base URL** (GitHub Pages, CDN, Cloudflare R2, or static hosting).

### اردو تعارف
**مکتبہ خطباتِ فقیر — حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ** ایک مکمل، جدید، اور موبائل فرسٹ ڈیجیٹل لائبریری ویب ایپلیکیشن ہے جو موبائل پر نیٹو ایپ اور کمپیوٹر پر پیشہ ورانہ ریسرچ پورٹل کی طرح کام کرتی ہے۔ اس میں **حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ** کے شہرہ آفاق مجموعہ **خطباتِ فقیر** کی **90 مستند جلدیں**، **20,546 تیز رفتار ویب پی (WebP) اسکین صفحات**، **20,528 یونیکوڈ متن کے صفحات (26.08M+ حروف)**، اور **17,184 چار لسانی عناوین کی فہرست** (اردو، انگریزی، عربی، اور رومن اردو) شامل ہے۔

---

## 2. Included Volumes (90 Volumes) / شامل جلدیں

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
| 22 | `khutbaat-e-faqeer-vol-22` | خطباتِ فقیر (جلد 22) | Khutbaat-e-Faqeer (Volume 22) | 273 | 273 | 340,004 | 227 | 19.73 MB |
| 23 | `khutbaat-e-faqeer-vol-23` | خطباتِ فقیر (جلد 23) | Khutbaat-e-Faqeer (Volume 23) | 257 | 257 | 315,876 | 270 | 23.78 MB |
| 24 | `khutbaat-e-faqeer-vol-24` | خطباتِ فقیر (جلد 24) | Khutbaat-e-Faqeer (Volume 24) | 265 | 265 | 311,003 | 328 | 13.84 MB |
| 25 | `khutbaat-e-faqeer-vol-25` | خطباتِ فقیر (جلد 25) | Khutbaat-e-Faqeer (Volume 25) | 249 | 249 | 310,840 | 190 | 15.54 MB |
| 26 | `khutbaat-e-faqeer-vol-26` | خطباتِ فقیر (جلد 26) | Khutbaat-e-Faqeer (Volume 26) | 273 | 273 | 351,997 | 271 | 21.65 MB |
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
| 44 | `khutbaat-e-faqeer-vol-44` | خطباتِ فقیر (جلد 44) | Khutbaat-e-Faqeer (Volume 44) | 245 | 245 | 299,874 | 221 | 17.64 MB |
| 45 | `ahl-e-dil-ke-tarpa-dene-wale-waqiaat-vol-01` | اہلِ دل کے تڑپا دینے والے واقعات (جلد 1) | Ahl-e-Dil ke Tarpa Dene Wale Waqiaat (Volume 1) | 295 | 295 | 518,105 | 318 | 30.42 MB |
| 46 | `ahle-dil-vol-02` | اہلِ دل کے تڑپا دینے والے واقعات (جلد 2) | Ahl-e-Dil ke Tarpa Dene Wale Waqiaat (Volume 2) | 287 | 287 | 495,906 | 44 | 28.67 MB |
| 47 | `ahle-dil-vol-03` | اہلِ دل کے تڑپا دینے والے واقعات (جلد 3) | Ahl-e-Dil ke Tarpa Dene Wale Waqiaat (Volume 3) | 295 | 295 | 405,174 | 240 | 24.36 MB |
| 48 | `ahle-dil-vol-04` | اہلِ دل کے تڑپا دینے والے واقعات (جلد 4) | Ahl-e-Dil ke Tarpa Dene Wale Waqiaat (Volume 4) | 311 | 310 | 423,327 | 35 | 25.65 MB |
| 49 | `amal-se-zindagi-banti-hai` | عمل سے زندگی بنتی ہے | Amal se Zindagi Banti Hai (Life Is Built by Deeds) | 301 | 301 | 408,617 | 213 | 0.06 MB |
| 50 | `ashra-e-mubashira` | عشرہ مبشرہ | Ashra-e-Mubashira | 289 | 289 | 358,139 | 11 | 21.22 MB |
| 51 | `aulad-ki-tarbiyat-ke-sunehray-usool` | اولاد کی تربیت کے سنہرے اصول | Aulad ki Tarbiyat ke Sunehray Usool (Golden Principles of Raising Children) | 222 | 222 | 301,227 | 196 | 19.84 MB |
| 52 | `ba-adab-ba-naseeb` | با ادب با نصیب | Ba-Adab Ba-Naseeb (The Respectful Are the Fortunate) | 321 | 321 | 381,596 | 131 | 25.56 MB |
| 53 | `bachon-ki-parwarish` | بچوں کی پرورش | Bachon ki Parwarish | 17 | 17 | 36,894 | 15 | 1.21 MB |
| 54 | `bad-nazri` | بدنظری | Bad-Nazri (Guarding Against Evil Glances) | 41 | 41 | 61,202 | 53 | 3.73 MB |
| 55 | `barakaat-e-ramzan` | برکاتِ رمضان | Barakaat-e-Ramzan | 259 | 259 | 341,061 | 11 | 23.34 MB |
| 56 | `bedagh-jawani` | بے داغ جوانی | Bedagh Jawani (Spotless Youth) | 18 | 18 | 38,906 | 43 | 2.90 MB |
| 57 | `duaain-qubool-na-honay-ki-wujoohat` | دعائیں قبول نہ ہونے کی وجوہات | Duaain Qubool Na Honay ki Wujoohat (Reasons Why Supplications Are Not Accepted) | 89 | 89 | 106,893 | 79 | 7.79 MB |
| 58 | `gharaylu-jhagron-se-nijat` | گھریلو جھگڑوں سے نجات | Deliverance from Domestic Disputes | 209 | 209 | 265,982 | 235 | 0.04 MB |
| 59 | `gunahon-se-tauba` | گناہوں سے توبہ | Gunahon se Tauba (Repentance from Sins) | 81 | 81 | 112,365 | 64 | 7.10 MB |
| 60 | `haya-aur-pakdamni` | حیا اور پاکدامنی | Haya aur Pakdamni | 360 | 360 | 473,842 | 68 | 26.65 MB |
| 61 | `ilm-e-nafe` | علم نافع | Ilm-e-Nafe (Beneficial Knowledge) | 41 | 41 | 95,333 | 44 | 3.45 MB |
| 62 | `iman-ki-ahmiyat` | ایمان کی اہمیت | Iman ki Ahmiyat | 91 | 91 | 106,004 | 56 | 7.90 MB |
| 63 | `ishq-e-ilahi` | عشقِ الٰہی | Ishq-e-Ilahi (Divine Love) | 125 | 125 | 130,812 | 24 | 8.48 MB |
| 64 | `ishq-e-rasool` | عشقِ رسول ﷺ | Ishq-e-Rasool ﷺ (Love of the Messenger ﷺ) | 177 | 177 | 204,375 | 11 | 12.64 MB |
| 65 | `khawateen-ke-liye-tarbiyati-bayanaat` | خواتین کے لیے تربیتی بیانات | Khawateen ke Liye Tarbiyati Bayanaat | 369 | 369 | 511,616 | 342 | 31.48 MB |
| 66 | `love-for-allah` | محبتِ الٰہی (انگریزی) | Love for Allah | 129 | 121 | 160,117 | 14 | 5.55 MB |
| 67 | `majalis-e-faqeer` | مجالسِ فقیر | Majalis-e-Faqeer | 774 | 774 | 815,215 | 163 | 35.04 MB |
| 68 | `maut-ki-tayyari` | موت کی تیاری | Maut ki Tayyari | 81 | 81 | 197,711 | 203 | 4.79 MB |
| 69 | `misali-aurat` | مثالی عورت | Misali Aurat (The Ideal Woman) | 194 | 192 | 221,038 | 139 | 14.11 MB |
| 70 | `misali-izdewaji-zindagi` | مثالی ازدواجی زندگی کے سنہری اصول | Golden Principles of an Ideal Married Life | 321 | 321 | 417,089 | 250 | 0.04 MB |
| 71 | `muhabbat-e-ilahi` | محبتِ الٰہی | Muhabbat-e-Ilahi (Love of Allah) | 129 | 129 | 177,560 | 134 | 6.20 MB |
| 72 | `muhlik-rohani-amraz` | مہلک روحانی امراض | Muhlik Rohani Amraz | 265 | 265 | 339,534 | 308 | 20.57 MB |
| 73 | `namaz-ke-asraar-o-ramooz` | نماز کے اسرار و رموز | Namaz ke Asraar-o-Ramooz | 295 | 295 | 353,186 | 13 | 25.14 MB |
| 74 | `qalb-e-saleem` | قلبِ سلیم | Qalb-e-Saleem | 60 | 60 | 174,237 | 91 | 7.01 MB |
| 75 | `quran-majeed-ke-adbi-asrar-o-ramooz` | قرآن مجید کے ادبی اسرار و رموز | Literary Secrets and Mysteries of the Holy Quran | 212 | 210 | 229,810 | 8 | 15.35 MB |
| 76 | `rahey-salamat-tumhari-nisbat` | رہے سلامت تمہاری نسبت | Rahey Salamat Tumhari Nisbat | 256 | 256 | 308,622 | 50 | 14.43 MB |
| 77 | `shajra-tayyeba-naqshbandiyah` | شجرہ طیبہ سلسلہ عالیہ نقشبندیہ | Shajra Tayyeba Silsilah Aaliyah Naqshbandiyah | 218 | 218 | 153,963 | 14 | 11.45 MB |
| 78 | `sharm-o-haya` | شرم و حیا | Sharm-o-Haya (Modesty & Hayaa) | 65 | 65 | 73,557 | 76 | 4.47 MB |
| 79 | `soo-e-haram` | سوئے حرم | Soo-e-Haram (Towards the Sanctuary) | 256 | 256 | 328,266 | 181 | 25.68 MB |
| 80 | `sukoon-e-khana` | سکونِ خانہ | Sukoon-e-Khana (Peace in the Home) | 224 | 224 | 312,206 | 183 | 12.34 MB |
| 81 | `sunnat-e-nabvi-aur-jadeed-sciencey-inkishafaat` | سنت نبوی صلی اللہ علیہ وسلم اور جدید سائنسی انکشافات | Sunnat-e-Nabvi ﷺ and Modern Scientific Discoveries | 26 | 26 | 34,965 | 28 | 2.13 MB |
| 82 | `ta-ba-manzil-sirf-deewanay-gaye` | تا بہ منزل صرف دیوانے گئے: راہِ ولایت قدم بہ قدم | Only the Devoted Reached the Destination: The Path of Sainthood Step by Step | 298 | 298 | 377,901 | 198 | 22.75 MB |
| 83 | `tasawwuf-o-sulook` | تصوف و سلوک | Tasawwuf-o-Sulook | 242 | 242 | 355,529 | 128 | 20.34 MB |
| 84 | `ulama-e-deoband-ka-tareekhi-pas-e-manzar` | علمائے دیوبند کا تاریخی پس منظر | Historical Background of the Ulama of Deoband | 27 | 27 | 48,449 | 52 | 1.98 MB |
| 85 | `umoor-e-khana-dari-mein-husn-e-intizam` | امورِ خانہ داری میں حسنِ انتظام | Excellence of Management in Household Affairs | 268 | 266 | 291,878 | 340 | 19.91 MB |
| 86 | `ushaq-e-umrah` | عشاقِ عمرہ | Ushaq-e-Umrah (Lovers of Umrah) | 34 | 34 | 47,289 | 24 | 3.85 MB |
| 87 | `yeh-rishta-hamesha-salamat-rahega` | یہ رشتہ ہمیشہ سلامت رہے گا | Yeh Rishta Hamesha Salamat Rahega (This Bond Will Always Remain Intact) | 47 | 47 | 66,505 | 36 | 4.89 MB |
| 88 | `zaad-e-haram` | زادِ حرم | Zaad-e-Haram: Provisions of the Sacred Sanctuary | 148 | 148 | 154,926 | 158 | 11.60 MB |
| 89 | `zalzalah-mushahidat-o-waqiat` | زلزلہ: مشاہدات و واقعات | Zalzalah: Mushahidat-o-Waqiat | 65 | 65 | 88,295 | 76 | 6.15 MB |
| 90 | `zubdat-us-sulook` | زبدۃ السلوک | Zubdat-us-Sulook | 85 | 85 | 231,126 | 140 | 9.01 MB |
| **TOTAL** | **90 Volumes** | — | — | **20,546** | **20,528** | **26,081,893** | **17,184** | **1491.42 MB** |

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

---

## 🤲 Dua for Acceptance | دعائے قبولیت و التجا

> **وَإِذْ يَرْفَعُ إِبْرَاهِيمُ الْقَوَاعِدَ مِنَ الْبَيْتِ وَإِسْمَاعِيلُ رَبَّنَا تَقَبَّلْ مِنَّا ۖ إِنَّكَ أَنتَ السَّمِيعُ الْعَلِيمُ**
>
> *"Wa idh yarfa'u Ibrāhīmu al-qawā'ida mina al-bayti wa Ismā'īl, Rabbanā taqabbal minnā innaka anta as-Samī'u al-'Alīm."*
>
> **English Translation:** "And [mention] when Ibrāhīm was raising the foundations of the House and Ismā'īl, [saying], 'Our Lord, accept [this] from us. Indeed, You are the Hearing, the Knowing.'" — **Surah Al-Baqarah 2:127**
>
> **اردو ترجمہ:** "اور (وہ وقت بھی یاد کرو) جب ابراہیم (علیہ السلام) اور اسماعیل (علیہ السلام) بیت اللہ کی بنیادیں اٹھا رہے تھے (اور دعا مانگ رہے تھے کہ) **اے ہمارے رب! ہم سے (یہ خدمت) قبول فرما لے، بے شک تو ہی خوب سننے والا، خوب جاننے والا ہے۔**" — **سورۃ البقرۃ ۲:۱۲۷**

**عاجزانہ التجا و دعا (Urdu):**

یا اللہ! یا ارحم الراحمین! یا اکرم الاکرمین! اے ہمارے خالق و مالک، اے بے سہاروں کے سہارے اور اے ٹوٹے دلوں کے ملجا و ماویٰ!

ہم نہایت عاجزی، انکساری، شرمندگی اور شکستہ دلی کے ساتھ تیرے درِ اقدس پر ہاتھ پھیلائے کھڑے ہیں۔ ہماری کوئی اوقات نہیں، ہماری کوئی حیثیت نہیں، نہ ہمارا علم تیرے لائق ہے اور نہ ہماری یہ ٹوٹی پھوٹی محنت تیری عظمت کے شایانِ شان ہے — اگر تیرا فضل و کرم شاملِ حال نہ ہو تو ہم کچھ بھی نہیں۔ یا اللہ! جیسے تو نے سیدنا ابراہیم اور سیدنا اسماعیل علیہما السلام کی اس دعا کو شرفِ قبولیت بخشا تھا، آج اسی سنتِ ابراہیمی کے صدقے، اپنے پیارے حبیب حضرت محمد مصطفیٰ ﷺ کے طفیل، اپنی بے پایاں رحمت سے ہماری اس ناچیز سی کوشش، اس پروجیکٹ اور اس ادنیٰ سی خدمت کو اپنی بارگاہِ عالیہ میں شرفِ قبولیت عطا فرما۔

یا اللہ! اس کام کو ہم سے **قبولِ عامہ، قبولِ تامہ اور قبولِ دائمہ** عطا فرما۔ اسے ہر قسم کے ریا، دکھاوے، عُجب، تکبر، فخر اور نفسانی آمیزش سے پاک رکھ، اور اسے صرف اور صرف اپنی خالص رضا کے لیے خالص بنا دے۔ یا اللہ! ہم سے اس کام کے دوران جو بھی کوتاہیاں، غلطیاں، لغزشیں اور کمی رہ گئی ہوں، تو اپنے عفو و درگزر سے انہیں معاف فرما اور اپنی قدرتِ کاملہ سے انہیں خیر اور نفع سے بدل دے۔

یا اللہ! اس کاوش کو قیامت تک آنے والی پوری امتِ مسلمہ کے لیے علمِ نافع، ہدایت، خیر اور برکت کا ذریعہ بنا دے۔ اسے ہمارے لیے، ہمارے والدین کے لیے، ہمارے اساتذہ، مشائخ، اہلِ خانہ، احباب اور ہر اس شخص کے لیے جس نے اس کام میں ذرہ برابر بھی حصہ لیا یا اس سے فائدہ اٹھایا، **صدقۂ جاریہ، ذخیرۂ آخرت، نجات کا سبب اور تیری رضا و جنت الفردوس میں بلندیِ درجات کا ذریعہ** بنا دے۔ یا اللہ! اس کی وجہ سے ہمیں کبھی مایوسی، تکلیف یا رسوائی نہ دکھا، بلکہ اس کے نور کو دنیا کے کونے کونے تک پہنچا دے اور مرنے کے بعد بھی ہماری قبروں میں اس کی ٹھنڈک اور روشنی پہنچاتا رہ۔

یا اللہ! ہمارے دلوں کو توڑ دے مگر اپنی یاد اور محبت سے جوڑ دے، ہمارے ہاتھوں سے صرف وہی کام لے جو تجھے پسند ہو، اور ہمارا خاتمہ ایمان، عافیت اور تیری مکمل رضا پر فرما۔ یا اللہ! تو ہی سننے والا ہے، تو ہی جاننے والا ہے، تیرے سوا ہمارا کوئی نہیں — پس تو اسے قبول فرما لے، قبول فرما لے، قبول فرما لے!

**آمِین، ثم آمِین، یا رب العالمین، برحمتک یا ارحم الراحمین۔**

**Heartfelt Arabic Supplication:**

*اللَّهُمَّ إِنَّا نَسْأَلُكَ بِذِلَّتِنَا وَعَجْزِنَا وَافْتِقَارِنَا إِلَيْكَ، وَبِاسْمِكَ الْأَعْظَمِ وَرَحْمَتِكَ الَّتِي وَسِعَتْ كُلَّ شَيْءٍ، أَنْ تَتَقَبَّلَ مِنَّا هَذَا الْعَمَلَ الْيَسِيرَ قَبُولًا عَامًّا تَامًّا دَائِمًا خَالِصًا لِوَجْهِكَ الْكَرِيمِ. اللَّهُمَّ اجْعَلْهُ عِلْمًا نَافِعًا، وَصَدَقَةً جَارِيَةً، وَذُخْرًا لَنَا وَلِوَالِدَيْنَا وَلِمَشَايِخِنَا وَلِلْمُسْلِمِينَ أَجْمَعِينَ يَوْمَ لَا يَنْفَعُ مَالٌ وَلَا بَنُونَ إِلَّا مَنْ أَتَى اللَّهَ بِقَلْبٍ سَلِيمٍ. اللَّهُمَّ طَهِّرْ نِيَّاتِنَا مِنَ الرِّيَاءِ وَالْعُجْبِ وَالسُّمْعَةِ، وَاغْفِرْ تَقْصِيرَنَا وَزَلَّاتِنَا، وَانْفَعْ بِهِ عِبَادَكَ إِلَى يَوْمِ الدِّينِ، إِنَّكَ أَنْتَ السَّمِيعُ الْعَلِيمُ. آمِينَ يَا رَبَّ الْعَالَمِينَ.*

**Humble English Dua:**

*O Allah, Most Merciful of all who show mercy, we stand before You in utter humility, helplessness, and need — fully aware that our knowledge is small, our effort is imperfect, and we have nothing worthy of Your Majesty except Your boundless grace. Just as You accepted the supplication of Prophet Ibrahim and Prophet Ismail (peace be upon them), we beg You, for the sake of Your beloved Messenger ﷺ and Your infinite mercy, to accept this humble work from us with **complete, universal, and everlasting acceptance (Qabool-e-Aama, Taama, and Daima)**.*

*Purify our intentions from every trace of showing off, pride, or self-admiration, and make it purely for Your noble Countenance. Forgive every shortcoming, mistake, and oversight in it. Make it beneficial knowledge, a source of guidance for the Ummah until the Day of Judgment, and an enduring charity (Sadaqah Jariyah), a treasure for the Hereafter, and a means of forgiveness and elevation for us, our parents, our teachers, our elders, our families, and everyone who contributed to or benefited from it. Indeed, You alone are the All-Hearing, the All-Knowing. **Ameen, thumma Ameen, Ya Rabbal Alameen.***
