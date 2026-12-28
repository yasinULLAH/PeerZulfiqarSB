## Khutbaat-e-Faqeer v1.0.10

Digital Islamic library of Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh): Khutbaat-e-Faqeer compact WebP scans, 4-language search, full Unicode text, per-book offline downloads and complete backup. Everything runs on the device, with no account and no tracking.

**versionCode:** 110  |  **commit:** `09adae7`  |  **built:** 2026-12-28 09:54 UTC

### Downloads

| File | Platform | What it is |
|---|---|---|
| [Khutbaat-e-Faqeer-v1.0.10-offline.apk](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/download/v1.0.10/Khutbaat-e-Faqeer-v1.0.10-offline.apk) | Android | **Offline APK**: the full app and all books are inside the file, works with no internet ever. Install the newer APK to update (your data is kept). |
| [Khutbaat-e-Faqeer-live.apk](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/latest/download/Khutbaat-e-Faqeer-live.apk) | Android | **Live APK**: install once and forget. Needs internet only for the first launch, then updates itself from the web. |
| [Khutbaat-e-Faqeer-portable.exe](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/latest/download/Khutbaat-e-Faqeer-portable.exe) | Windows 10/11 | **Portable EXE**: one single file, no install, works offline, runs from a USB stick. |
| [SHA256SUMS.txt](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/download/v1.0.10/SHA256SUMS.txt) | All | SHA-256 checksums of every file above. |

### What's changed

- fix(ci): strip UTF-8 BOM from MainActivity.java and show live rclone stats/ETA (09adae7d)
- Wave 2 Batch 1/2: 6 new books + app/docs/banner updated for 71 books (31c57822)
- Batch D/4: 6 standalone books (Maut, Muhlik, Namaz, Misali, Amal, Gharaylu) (7ff6ef58)
- Batch C/4: 5 standalone books (Khawateen, Sharm-o-Haya, Ishq-e-Ilahi/Rasool, Tasawwuf) (e387a947)
- Batch B/4: Ahl-e-Dil Volumes 1-4 (scans, text & offline ZIPs) (0d475c55)
- Batch A/4: App, sync CI, docs & Khutbaat-e-Faqeer Vols 22-26, 44 (7ad3ece3)
- Part 5/5: Khutbaat-e-Faqeer Volumes 36-43 (scans, text & offline ZIPs) (4869e519)
- Part 4/5: Khutbaat-e-Faqeer Volumes 27-35 (scans, text & offline ZIPs) (6e45a6d8)
- Part 3/5: Khutbaat-e-Faqeer Volumes 11-21 (scans, text & offline ZIPs) (e676bcf0)
- Part 2/5: Khutbaat-e-Faqeer Volumes 1-10 (scans, text & offline ZIPs) (50cefc68)
- Part 1/5: App, branding, icons, social preview, PWA, docs & master indexes (75af7236)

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
