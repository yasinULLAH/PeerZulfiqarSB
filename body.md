## Khutbaat-e-Faqeer v1.0.19

Digital Islamic library of Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh): Khutbaat-e-Faqeer compact WebP scans, 4-language search, full Unicode text, per-book offline downloads and complete backup. Everything runs on the device, with no account and no tracking.

**versionCode:** 119  |  **commit:** `57b429d`  |  **built:** 2026-12-30 04:13 UTC

### Downloads

| File | Platform | What it is |
|---|---|---|
| [Khutbaat-e-Faqeer-v1.0.19-offline.apk](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/download/v1.0.19/Khutbaat-e-Faqeer-v1.0.19-offline.apk) | Android | **Offline APK**: the full app and all books are inside the file, works with no internet ever. Install the newer APK to update (your data is kept). |
| [Khutbaat-e-Faqeer-live.apk](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/latest/download/Khutbaat-e-Faqeer-live.apk) | Android | **Live APK**: install once and forget. Needs internet only for the first launch, then updates itself from the web. |
| [Khutbaat-e-Faqeer-portable.exe](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/latest/download/Khutbaat-e-Faqeer-portable.exe) | Windows 10/11 | **Portable EXE**: one single file, no install, works offline, runs from a USB stick. |
| [SHA256SUMS.txt](https://github.com/yasinULLAH/PeerZulfiqarSB/releases/download/v1.0.19/SHA256SUMS.txt) | All | SHA-256 checksums of every file above. |

### What's changed

- fix(release): bundle app_data.js in offline APK and embedded EXE payloads (4d0225ad)
- chore(downloads): refresh Khutbaat-e-Faqeer Vol 13 archive (17bb5c26)
- chore(crop): sync cropped page assets, catalog, archives & autocrop tool (81e46914)
- fix(pwa): keep confirmation dialogs hidden until opened (9d9362b9)
- fix(pwa): show full-text ready toast only when the matan bundle is actually downloaded (53d77a5b)
- feat(pwa): Material-style progress with percentage, speed and ETA for every loading job (13eb5538)
- perf(pwa): instant reloads, visible boot splash, and jank-free full-text indexing (90635a42)
- docs: add Urdu translation of Surah Al-Baqarah 2:127 (336103d8)
- docs: add humble Surah Al-Baqarah 2:127 dua for acceptance (7323a30e)
- docs: download links for v1.0.18 (a4055c11)
- feat(reader): highlight & auto-scroll search matches in matan tab + PWA v1798527517 (cf71b358)
- feat(search): Google-standard matan search, 11MB auto-loaded text bundle & diacritic/synonym highlighting (ace98f4d)
- fix(ui): prevent flash of English body text before Urdu applies on reload (2d08d4fa)
- chore(pwa): rebuild cache & manifest v1798518845 via PWA Builder .pyw (5165f24b)
- fix(ui,ci): eliminate English->Urdu reload flash & make release/sync approval-only (078deb65)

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
