## Khutbaat-e-Faqeer v1.0.18

Digital Islamic library of Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh): Khutbaat-e-Faqeer compact WebP scans, 4-language search, full Unicode text, per-book offline downloads and complete backup. Everything runs on the device, with no account and no tracking.

**versionCode:** 118  |  **commit:** `b67537e`  |  **built:** 2026-12-29 07:27 UTC

### Downloads

| File | Platform | What it is |
|---|---|---|
| [Khutbaat-e-Faqeer-v1.0.18-offline.apk](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/download/v1.0.18/Khutbaat-e-Faqeer-v1.0.18-offline.apk) | Android | **Offline APK**: the full app and all books are inside the file, works with no internet ever. Install the newer APK to update (your data is kept). |
| [Khutbaat-e-Faqeer-live.apk](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/latest/download/Khutbaat-e-Faqeer-live.apk) | Android | **Live APK**: install once and forget. Needs internet only for the first launch, then updates itself from the web. |
| [Khutbaat-e-Faqeer-portable.exe](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/latest/download/Khutbaat-e-Faqeer-portable.exe) | Windows 10/11 | **Portable EXE**: one single file, no install, works offline, runs from a USB stick. |
| [SHA256SUMS.txt](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/download/v1.0.18/SHA256SUMS.txt) | All | SHA-256 checksums of every file above. |

### What's changed

- feat(search,ui,pwa): Google-standard matan search, 11MB auto-loaded text bundle, highlight & auto-scroll in matan tab, reload flash fix & PWA v1798527517 (b67537e8)
- chore(crop): finalize catalog, archives & app metadata [skip ci] (122d494a)
- chore(crop): auto-crop margins batch 6 [skip ci] (69b683bf)
- chore(crop): auto-crop margins batch 5 [skip ci] (838f6ad4)
- chore(crop): auto-crop margins batch 4 [skip ci] (1f6e35d1)
- chore(crop): auto-crop margins batch 3 [skip ci] (07c70020)
- chore(crop): auto-crop margins batch 2 [skip ci] (12b88c01)
- chore(crop): auto-crop margins batch 1 [skip ci] (c9eed4f8)
- feat(crop): upgrade autocrop_webp to v3 (despeckle, side-shadow & watermark/artifact trim) [skip ci] (0dd08cb0)
- chore(crop): finalize catalog, archives & app metadata [skip ci] (32c587af)
- chore(crop): auto-crop margins batch 6 [skip ci] (e82b54d6)
- chore(crop): auto-crop margins batch 5 [skip ci] (0ff66f76)
- chore(crop): auto-crop margins batch 4 [skip ci] (27958aa8)
- chore(crop): auto-crop margins batch 3 [skip ci] (0e1f985e)
- chore(crop): auto-crop margins batch 2 [skip ci] (311b74e4)
- chore(crop): auto-crop margins batch 1 [skip ci] (403e4313)
- ci: add safe smart margin auto-crop workflow [skip ci] (064f9e06)
- chore(pwa): bump cache v1.0.16, fix offline.html title, update .gitignore (9802b1e7)
- feat(reader): add quick toolbar (zoom, fit width/screen, rotate, invert, first/last, fullscreen) (6205a050)
- feat(search): add 4,535 Maktaba Jibreel Peer Zulfiqar headings (22,728 total) (509c30cb)
- feat(search): integrate 0Khutbat Urdu synonyms & 1,009 extra Khutbaat headings (0b1dbfae)
- fix(ci): pass masked KAGGLE_API_TOKEN and pin kaggle==2.2.5 (8cc20e5a)
- fix(ci): shorten Kaggle dataset title to <=50 chars (39ea8721)
- ci(sync): enable Kaggle OAuth credentials.json sync (7194a416)
- Final Batch 4/4: Complete 90-book library (Wave 3 Acc 2 + app/docs/banner) (ae0cf49f)
- Final Batch 3/4: Wave 3 Part B (5 books) [skip ci] (6a10c6dd)
- Final Batch 2/4: Wave 3 Part A (7 books) [skip ci] (801b863c)
- docs: download links for v1.0.10 (17f2ae9f)
- Final Batch 1/4: Wave 2 remaining 6 books + tighten release CI trigger [skip ci] (90e60533)

### Which APK should I install?

- **Live APK is the recommended daily driver.** It opens [https://yasinullah.github.io/PeerZulfiqarSB/](https://yasinullah.github.io/PeerZulfiqarSB/). After the first launch with internet its service worker caches the app, so it keeps working offline, and new versions arrive automatically on the next launch. The Library tab has a Download and Offline manager to save one book, selected books, or all books, and automatically saves the default book for offline reading. Compact per-book .zip archives are available in the Library and Book Detail screens.
- **Offline APK** is the frozen, self-contained copy for archives and phones that will never see internet. Updating means installing the newer offline APK.
- If an update is not visible yet in the live APK, GitHub Pages may need about 10 minutes: fully close and reopen the app once.

### Install notes

- Both APKs are signed with the same permanent release key, so each one installs straight over its own older versions without uninstalling and without losing data.
- The live APK uses a separate package id (`.live`), so it is a **separate Android app**: its data is **not** shared with the offline APK, and both can live side by side. To move your notes, bookmarks, reading history, downloads and all app settings between them, use **Backup / Restore** in the app.
- If an OEM installer (for example Infinix XOS) hangs on "Installing..." for a valid APK, temporarily turn **Play Protect off** during the installation.
- Android may ask you to allow installs from your browser or file manager the first time.
- The portable EXE is not code-signed, so Windows SmartScreen may ask for confirmation: click **More info**, then **Run anyway**. It uses the WebView2 runtime that is already part of Windows 10/11.
- Verify downloads with `sha256sum -c SHA256SUMS.txt` (or `Get-FileHash` on Windows).
