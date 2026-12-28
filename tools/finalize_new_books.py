import datetime
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from finalize_dataset import AUTHOR_EN, AUTHOR_UR, COLLECTION_EN, COLLECTION_UR, MAK, build_archive, read_json, sync_book, write_json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    new_slugs = set(json.load(open(os.path.join(ROOT, "tools", "new_slugs.json"), encoding="utf-8")))
    catalog = read_json(os.path.join(MAK, "catalog.json"))
    catalog["collection_title_urdu"] = COLLECTION_UR
    catalog["collection_title_english"] = COLLECTION_EN
    catalog["generated_at"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    total_pages = 0
    total_text_pages = 0
    total_text_chars = 0
    total_toc = 0
    total_webp = 0
    total_archive = 0
    archives = []

    for entry in catalog["books"]:
        slug = entry["slug"]
        if slug in new_slugs or not entry.get("archive_bytes"):
            book, webp_bytes, cover_bytes = sync_book(slug)
            entry["author_urdu"] = AUTHOR_UR
            entry["author_english"] = AUTHOR_EN
            entry["page_count"] = len(book.get("pages", []))
            entry["toc_count"] = book.get("toc_count") or len(book.get("toc", []))
            entry["text_pages_count"] = book["text_pages_count"]
            entry["text_char_count"] = book["text_char_count"]
            entry["total_webp_mb"] = round(webp_bytes / 1048576.0, 2)
            entry["cover_bytes"] = cover_bytes
            print(f"Archiving {slug} ...", flush=True)
            size, digest = build_archive(slug)
            entry["archive"] = f"downloads/{slug}.zip"
            entry["archive_bytes"] = size
            entry["archive_sha256"] = digest
            print(f"  -> {size / 1048576.0:.2f} MB (sha256 {digest[:12]}...)", flush=True)
        else:
            bpath = os.path.join(MAK, "books", slug, "book.json")
            bdata = read_json(bpath)
            webp_bytes = bdata.get("total_webp_bytes") or int(round(entry.get("total_webp_mb", 0) * 1048576))
            size = entry["archive_bytes"]
            digest = entry["archive_sha256"]

        total_pages += entry["page_count"]
        total_text_pages += entry["text_pages_count"]
        total_text_chars += entry["text_char_count"]
        total_toc += entry["toc_count"]
        total_webp += webp_bytes
        total_archive += size
        archives.append({
            "slug": slug,
            "title_urdu": entry.get("title_urdu"),
            "title_english": entry.get("title_english"),
            "file": entry["archive"],
            "bytes": size,
            "sha256": digest,
            "pages": entry["page_count"],
        })

    catalog["total_books"] = len(catalog["books"])
    catalog["total_pages"] = total_pages
    catalog["total_text_pages"] = total_text_pages
    catalog["total_text_chars"] = total_text_chars
    catalog["total_toc_entries"] = total_toc
    catalog["total_webp_mb"] = round(total_webp / 1048576.0, 2)
    catalog["total_archive_mb"] = round(total_archive / 1048576.0, 2)
    catalog["default_book_slug"] = catalog["books"][0]["slug"]
    catalog["archives"] = archives
    write_json(os.path.join(MAK, "catalog.json"), catalog)
    print(
        f"TOTAL: {catalog['total_books']} books, {total_pages:,} pages, {total_text_pages:,} text pages, "
        f"{total_text_chars:,} chars, {total_toc:,} toc, webp {total_webp / 1048576.0:.2f} MB, "
        f"archives {total_archive / 1048576.0:.2f} MB",
        flush=True,
    )


if __name__ == "__main__":
    main()
