# Maktaba PeerZulfiqarSB — Clean Text Dataset

Text-only data for **51 volumes** of *Khutbaat-e-Faqeer* by Hazrat Maulana Peer Zulfiqar
Ahmad Naqshbandi (Rahmatullahi Alayh). No page scans, no covers — each book is a plain
Unicode text export plus a structured JSON file.

These are the volumes that are not yet part of the 4-language translation results set.

## Layout

```text
.
├── index.json                # book list with page and character counts
├── README.md
└── books/
    └── <slug>/
        ├── full_text.txt     # page-marked plain text
        └── <slug>.json       # metadata, 4-language TOC, headings, pages[].text
```

## Source and cleaning

The text comes from the vision OCR of the printed scans. Before publishing, the
following printed pages and lines were left out:

- title and half-title pages, publisher imprint
- copyright / rights-reserved notices and edition or print-run statements
- publisher address, phone, email and website lines
- bookkeeping credits (composing, printing, cover design)
- publisher back matter: stockist and distributor lists, catalogues and book adverts
- stray imprint or contact lines that appeared as footers on body pages

Table of contents, prefaces (`پیش لفظ`, `عرض ناشر`, `عرض مرتب`), dedications and all body
pages are complete and unedited.

## Page numbering

Page numbers are the original printed scan numbers and are **not** renumbered, so a file
can start at page 4, 5 or 12 and the sequence may contain gaps where the pages above were
left out. `printed_page` holds the number printed on the page when the scan shows one.

- `page_count` — pages in this file
- `source_page_count` — pages in the original volume

## `books/<slug>/<slug>.json`

| Field | Meaning |
| --- | --- |
| `schema_version` | `2.0-text-only` |
| `slug`, `vol_num` | Identifiers |
| `title_urdu`, `title_english`, `title_arabic`, `title_roman_urdu` | Titles |
| `author_urdu`, `author_english` | Author |
| `language`, `direction`, `category` | Reading metadata |
| `page_count`, `source_page_count`, `page_offset` | Page counts |
| `text_source`, `full_text_file` | Provenance |
| `text_pages_count`, `text_char_count` | Text statistics |
| `toc[]`, `toc_count` | Table of contents (ur / en / ar / roman Urdu) |
| `headings_by_page` | Heading index |
| `generated_at` | Build timestamp |
| `pages[]` | `{page_number, printed_page, text}` |

## `index.json`

```json
{
  "schema_version": "2.0-text-only",
  "generated_at": "2027-01-02T10:30:00Z",
  "book_count": 51,
  "books": [
    {
      "slug": "khutbaat-e-faqeer-vol-01",
      "title_urdu": "خطباتِ فقیر (جلد 1)",
      "title_english": "Khutbaat-e-Faqeer (Volume 1)",
      "language": "ur",
      "page_count": 260,
      "source_page_count": 265,
      "text_char_count": 329831,
      "json": "books/khutbaat-e-faqeer-vol-01/khutbaat-e-faqeer-vol-01.json",
      "text": "books/khutbaat-e-faqeer-vol-01/full_text.txt"
    }
  ]
}
```
