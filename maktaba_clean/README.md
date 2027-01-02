# Maktaba Khutbaat-e-Faqeer — Clean Text-Only Dataset

Text-only companion dataset for the **51 books** that are not part of the 4-language
translation results set (`results/pz_backup_latest.zip`). No page scans, no covers —
just clean full text plus structured JSON data per book.

## Folder Layout

```text
maktaba_clean/
├── index.json                       # Manifest: every book, its files and removed pages
├── README.md                        # This file
└── books/
    └── <slug>/
        ├── full_text.txt            # Page-marked plain Unicode text (copyright pages removed)
        └── <slug>.json              # Metadata + TOC + pages[].text only (no image fields)
```

## What Was Removed

Front-matter pages that carry publisher / copyright / edition information were dropped,
for example:

- Title pages and half-title pages (book title, author, publisher imprint)
- The `جملہ حقوق محفوظ ہیں` / `© جملہ حقوق طباعت و اشاعت محفوظ ہیں` rights notice
- Edition list (`اشاعت اول`, `اشاعت دوم`, ...), print run (`تعداد`), price (`قیمت`)
- Publisher address / phone block (`مکتبۃ الفقیر`, `223 سنت پورہ فیصل آباد`, `041-2618003`)
- Composing / cover credits (`کمپیوٹر کمپوزنگ`, `سرورق`), `ISBN`
- Leading blank or Bismillah-only decorative pages that belong to that same front block

`فہرست` (table of contents), `پیش لفظ`, `عرض ناشر`, `عرض مرتب`, `انتساب` and every body
page are **kept untouched**.

Total removed: **153 pages** across the 51 books (mostly pages 1–4 of each volume).

## Page Numbering

Page numbers are **not renumbered**. Each JSON page keeps its original `page_number`
and `printed_page`. Removed pages therefore appear as a gap at the start of the book,
and they are listed explicitly in both files:

- `full_text.txt` header line: `REMOVED: front-matter pages ... (1-4)`
- JSON: `"removed_pages": {"page_numbers": [1, 2, 3, 4], "reason": "front_matter_copyright_publisher"}`

`source_page_count` keeps the original page count, `page_count` is the kept count.

## JSON Schema (`books/<slug>/<slug>.json`)

| Field | Meaning |
| --- | --- |
| `schema_version` | `2.0-text-only` |
| `slug`, `vol_num`, `title_urdu`, `title_english`, `title_arabic`, `title_roman_urdu` | Identity |
| `author_urdu`, `author_english` | Author (`رحمۃ اللہ علیہ` / `Rahmatullahi Alayh`) |
| `language`, `direction`, `category` | Reading metadata |
| `page_count` | Pages kept |
| `source_page_count` | Pages in the original volume |
| `page_offset`, `text_source` | Original scan metadata |
| `text_pages_count`, `text_char_count` | Text statistics of the kept pages |
| `toc[]` | 4-language table of contents (ur / en / ar / roman) |
| `headings_by_page` | Heading index (entries for removed pages are filtered out) |
| `removed_pages` | Removed page numbers + reason |
| `pages[]` | `{page_number, printed_page, text}` — text only, no WebP/image keys |

## Rebuild

```bash
python tools/build_clean_text.py            # write maktaba_clean/ (skips done + already built)
python tools/build_clean_text.py --dry-run --verbose   # show what would be removed
python tools/build_clean_text.py --include-done        # rebuild all 90 books
python tools/build_clean_text.py --force               # overwrite existing output
python tools/build_clean_text.py --only khutbaat-e-faqeer-vol-01
```

"Done" books are read from `results/pz_backup_latest.zip`
(`books/<slug>/matan_4lang.json`). As the translation job finishes more volumes, drop a
fresh backup in `results/` and re-run the script — already-built books are skipped.
