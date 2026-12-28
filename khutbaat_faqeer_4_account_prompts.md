# Khutbaat-e-Faqeer (43 Volumes, 11,384 Pages) — Universal 4-Account Prompt & Final Combine Prompt

> **Source**: `https://archive.org/details/KHUTBAATEFAQEERAllInOne`  
> **Author**: Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi **رحمۃ اللہ علیہ / Rahmatullahi Alayh** (1953 – 14 December 2025)

---

## 1. Universal Prompt (Paste This Exact Same Prompt Into All 4 Gemini Accounts)

Upload 1 of the 4 `khutbaat_faqeer_account_X_volXX_to_volXX.zip` files to each account, then paste this exact prompt (each ZIP already contains `account_manifest.json`, so Gemini auto-detects its account ID, volume range, and page counts):

```text
You are one of 4 parallel Gemini accounts building **Maktaba Khutbaat-e-Faqeer** — the 43-volume Urdu Islamic discourse collection of **Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi رحمۃ اللہ علیہ / Rahmatullahi Alayh** (passed away 14 December 2025 — ALWAYS use رحمۃ اللہ علیہ / Rahmatullahi Alayh / رحمه الله تعالى, NEVER دامت برکاتہم).

I have attached my assigned account ZIP (`khutbaat_faqeer_account_<N>_volXX_to_volXX.zip`), which contains `account_manifest.json` and my assigned Volume PDFs in `pdfs/`.

Execute this exact battle-tested, maximum-speed, maximum-accuracy pipeline silently without asking unnecessary questions:

### STEP 1: Unpack, Read Manifest & Render WebP Scans (Python in Sandbox)
1. Unzip the attached archive into a working directory and read `account_manifest.json` to get `account_id` (`N`), `volumes` (each with `slug`, `vol_num`, `pages`, `pdf_filename`), and `total_pages`.
2. For EVERY volume in `account_manifest.json`, render EVERY page of `pdfs/<pdf_filename>` using `pypdfium2` + Pillow (multi-core `ProcessPoolExecutor`) to clean WebP images (`quality=80`, scale ~1.5x / ~1100–1300px wide):
   - `maktaba/books/<slug>/pages/page-0001.webp`, `page-0002.webp`, ... (4-digit zero-padded)
   - `maktaba/books/<slug>/cover.webp` (from page 1)
   - Also generate a compact base64 WebP cover thumbnail (~2–4 KB) for each volume.
3. DO NOT use Tesseract or PDF text extraction (these are Nastaliq Urdu scans and traditional OCR produces gibberish).

### STEP 2: 4-Language TOC Extraction (10 Parallel Subagents)
1. Spawn **10 parallel subagents** (NEVER exceed 10 active subagents at once; reuse the same 10 subagent conversation IDs across all waves via `send_message`).
2. First wave: Have subagents inspect the Fihrist (Table of Contents) & title pages of each volume via `view_file` on the rendered WebPs, determine exact `page_offset` (`pdf_page - printed_page`), and extract EVERY chapter/khutbah/heading with accurate **4-language titles**:
   - `title_urdu`, `title_english`, `title_arabic`, `title_roman_urdu`
   - `level` (1 or 2), `type` (`preface`, `chapter`, `khutbah`, `section`), `printed_page`, `pdf_page`, `image` (`pages/page-XXXX.webp`).
3. Save clean 4-language TOCs for all assigned volumes.

### STEP 3: Maximum-Accuracy Multimodal Vision Full-Text Transcription (10 Parallel Subagents in Waves)
1. Reuse the **10 subagents** in sequential waves via `send_message` to transcribe EVERY SINGLE PAGE of every assigned volume directly from `pages/page-XXXX.webp` via `view_file`.
2. **CRITICAL WORKER SIZING**: Assign **75 to 95 pages per worker per wave** (NEVER >105 pages per worker in one wave, to guarantee 100% completion without context truncation).
3. Instruct every worker:
   - Call `view_file` on **8 WebP page images per turn** in parallel.
   - Transcribe **100% verbatim** clean Unicode Urdu Nastaliq, Arabic Quranic verses & Hadith (with accurate diacritics), poetry/couplets, headings, and footnotes. Never summarize, skip lines, or output gibberish. Strip any `www.besturdubooks.wordpress.com` scan watermarks.
   - Immediately after EVERY 8-page batch, append each completed page as a single valid UTF-8 JSON line (`json.dumps(..., ensure_ascii=False)`) to its own dedicated file `clean_ocr/a<N>_wXX_<slug>_pA_pB.jsonl`:
     `{"slug": "<slug>", "page": N, "text": "..."}`
4. Wait silently (`WAITING_FOR_SUBAGENTS`) until each wave finishes, then immediately dispatch the next wave until **100% of `total_pages` in `account_manifest.json`** are transcribed.

### STEP 4: Strict Quality Audit & Build Maktaba v2.0 Dataset Files
1. Audit all `clean_ocr/a<N>_*.jsonl` files via Python:
   - Verify **100% page coverage** across every assigned volume (`0` missing pages — if any tiny gap exists, run 1 targeted cleanup worker to close it).
   - Verify `0` invalid JSON lines, `0` `\ufffd` replacement characters, `0` markdown code fences inside text.
2. For each assigned volume, generate:
   - `maktaba/books/<slug>/book.json` (schema v2.0: `schema_version: "2.0"`, `slug`, `title_urdu`, `title_english`, `title_arabic`, `title_roman_urdu`, `author_urdu: "حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ"`, `author_english: "Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)"`, `language: "ur"`, `direction: "rtl"`, `category: "Tasawwuf & Islah"`, `page_count`, `page_offset`, `text_source: "vision_unicode"`, `text_pages_count`, `text_char_count`, `cover_image: "cover.webp"`, `full_text_file: "full_text.txt"`, `toc_count`, `toc: [...]`, `headings_by_page: {}`, `pages: [{page_number, printed_page, image, width, height, size_bytes, text_source: "vision_unicode", text, detected_headings: [], toc_headings: [...]}]`).
   - `maktaba/books/<slug>/full_text.txt` (clean page-delimited UTF-8 plain text).
3. Also write:
   - `account_<N>_partial_catalog.json` (array of assigned volume catalog entries + base64 cover map `covers` + 5 clean sample pages per volume `samples`).
   - `account_<N>_partial_toc.json` (all 4-language TOC entries for assigned volumes in `toc_index.json` format).

### STEP 5: Package & Deliver TWO Output ZIPs
1. **`khutbaat_faqeer_account_<N>_text_and_json.zip`** (lightweight drop-in combine package: `account_<N>_partial_catalog.json`, `account_<N>_partial_toc.json`, plus `maktaba/books/<slug>/book.json`, `full_text.txt`, and `cover.webp` for all assigned volumes — NO `pages/*.webp`).
2. **`khutbaat_faqeer_account_<N>_full_with_webps.zip`** (complete `maktaba/books/<slug>/` folders including all `pages/*.webp` scans for all assigned volumes, using `ZIP_STORED` for `.webp` files).
Show both ZIPs for download and give a concise verification table of all assigned volumes (pages, chars, TOC count).
```

---

## 2. Final Combine Prompt (After All 4 Accounts Finish)

Upload the 4 `khutbaat_faqeer_account_{1..4}_text_and_json.zip` files + `thisProjectContext.md` + `index.html` into ONE Gemini session and paste:

```text
Combine the 4 attached `khutbaat_faqeer_account_{1..4}_text_and_json.zip` archives into one unified **Maktaba Khutbaat-e-Faqeer (رحمۃ اللہ علیہ)** digital library using the exact architecture, UI/UX, and schema from the attached `thisProjectContext.md` and `index.html` template.

1. Merge all 43 volumes (`khutbaat-e-faqeer-vol-01` .. `khutbaat-e-faqeer-vol-43`, 11,384 pages) into:
   - `maktaba/catalog.json`
   - `maktaba/toc_index.json` (all 4-language TOC entries across all 43 volumes)
   - `maktaba/books/<slug>/book.json`, `full_text.txt`, `cover.webp`
2. Rebrand the attached `index.html` cleanly to **مکتبہ خطباتِ فقیر — حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ** / **Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)** while preserving 100% of all features, themes (light default), 8 Urdu fonts (Calibri default), Urdu-default RTL UI + English toggle, inline SVGs, Dual-Mode Reader, Notes/Bookmarks/Citations/Backup, and SFX.
3. Inject the new `APP_DATA` payload (all 43 books, base64 covers, full 4-language TOC tuples, and 5 clean Unicode sample pages per volume) into `index.html`, verify JS syntax with `node --check` (`exit 0`), and visually audit.
4. Package `maktaba_khutbaat_faqeer_unified_app_and_json.zip` (containing `index.html` + `maktaba/catalog.json` + `maktaba/toc_index.json` + all 43 `book.json`, `full_text.txt`, `cover.webp`) so I can unzip it alongside my 4 WebP archives into GitHub Pages and deploy immediately.
```