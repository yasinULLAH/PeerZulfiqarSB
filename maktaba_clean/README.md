# Maktaba PeerZulfiqarSB — Clean Text Dataset

Plain text data for the volumes of *Khutbaat-e-Faqeer* by Hazrat Maulana Peer Zulfiqar
Ahmad Naqshbandi (Rahmatullahi Alayh) that are not yet part of the 4-language
translation results. No page scans, no covers.

## Layout

```text
.
├── index.json                # book list with page and character counts
├── README.md
└── books/
    └── <slug>/
        ├── full_text.txt     # plain text
        └── <slug>.json       # pages
```

## `books/<slug>/full_text.txt`

The whole book as plain text, one page after another, separated by a blank line.
Nothing else is in the file.

## `books/<slug>/<slug>.json`

```json
{
  "slug": "khutbaat-e-faqeer-vol-01",
  "pages": [
    { "page_number": 5, "text": "..." }
  ]
}
```

`page_number` is the page number of the printed volume and is not renumbered, so a book
can start at page 4, 5 or 12 and the sequence may contain gaps.

## `index.json`

```json
{
  "book_count": 46,
  "books": [
    {
      "slug": "khutbaat-e-faqeer-vol-01",
      "title_urdu": "خطباتِ فقیر (جلد 1)",
      "title_english": "Khutbaat-e-Faqeer (Volume 1)",
      "language": "ur",
      "page_count": 260,
      "text_char_count": 329521,
      "json": "books/khutbaat-e-faqeer-vol-01/khutbaat-e-faqeer-vol-01.json",
      "text": "books/khutbaat-e-faqeer-vol-01/full_text.txt"
    }
  ]
}
```
