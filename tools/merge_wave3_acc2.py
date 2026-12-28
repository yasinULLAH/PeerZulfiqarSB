import datetime
import json
import os
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from merge_new_books import (
    AUTHOR_EN,
    AUTHOR_UR,
    BOOKS_DIR,
    KHUTBAAT_SOURCE,
    NEW_DIR,
    clean_honorific,
    normalize_book_and_rebuild_catalog,
    write_json,
)

ZIP_NAME = "books_wave3_account_2_full_with_webps.zip"
SLUGS = [
    "quran-majeed-ke-adbi-asrar-o-ramooz",
    "soo-e-haram",
    "sunnat-e-nabvi-aur-jadeed-sciencey-inkishafaat",
    "ta-ba-manzil-sirf-deewanay-gaye",
    "ulama-e-deoband-ka-tareekhi-pas-e-manzar",
    "umoor-e-khana-dari-mein-husn-e-intizam",
    "zaad-e-haram",
]


def main():
    zp = os.path.join(NEW_DIR, ZIP_NAME)
    if not os.path.isfile(zp):
        raise SystemExit(f"Missing {zp}")
    print(f"Extracting & converting {ZIP_NAME} ...", flush=True)
    now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    converted = []
    with zipfile.ZipFile(zp, "r") as zf:
        names = set(zf.namelist())
        for slug in SLUGS:
            book_dir = os.path.join(BOOKS_DIR, slug)
            pages_dir = os.path.join(book_dir, "pages")
            os.makedirs(pages_dir, exist_ok=True)
            for cov_candidate in (f"covers/{slug}.webp", f"{slug}/cover.webp"):
                if cov_candidate in names:
                    with open(os.path.join(book_dir, "cover.webp"), "wb") as out:
                        out.write(zf.read(cov_candidate))
                    break
            page_files = sorted(
                n for n in names
                if (n.startswith(f"pages/{slug}/") or n.startswith(f"{slug}/pages/")) and n.lower().endswith(".webp")
            )
            for pf in page_files:
                with open(os.path.join(pages_dir, os.path.basename(pf)), "wb") as out:
                    out.write(zf.read(pf))

            raw_meta = json.loads(zf.read(f"{slug}/book.json").decode("utf-8"))
            toc_path = f"toc/{slug}.json" if f"toc/{slug}.json" in names else f"{slug}/toc.json"
            raw_toc = json.loads(zf.read(toc_path).decode("utf-8"))
            if isinstance(raw_toc, dict):
                raw_toc = raw_toc.get("entries") or raw_toc.get("toc") or []
            text_by_page = {}
            jsonl_name = f"{slug}/pages_text.jsonl"
            if jsonl_name in names:
                for line in zf.read(jsonl_name).decode("utf-8").splitlines():
                    if not line.strip():
                        continue
                    obj = json.loads(line)
                    text_by_page[int(obj.get("page") or 0)] = obj

            t_ur = clean_honorific(raw_meta.get("title_ur") or raw_meta.get("title_urdu") or slug)
            t_en = clean_honorific(raw_meta.get("title_en") or raw_meta.get("title_english") or slug)
            t_ar = clean_honorific(raw_meta.get("title_ar") or raw_meta.get("title_arabic") or t_ur)
            t_ru = clean_honorific(raw_meta.get("title_ru") or raw_meta.get("title_roman_urdu") or t_en)
            raw_offset = raw_meta.get("page_offset")
            try:
                offset = int(raw_offset) if raw_offset not in (None, "") else 0
            except (ValueError, TypeError):
                offset = 0

            norm_toc = []
            toc_by_page = {}
            for idx, entry in enumerate(raw_toc, start=1):
                pdf_page = entry.get("pdf_page")
                printed_page = entry.get("printed_page")
                img_rel = f"pages/{os.path.basename(page_files[pdf_page - 1])}" if isinstance(pdf_page, int) and 1 <= pdf_page <= len(page_files) else ""
                item = {
                    "id": f"{slug}-toc-{idx:03d}",
                    "order": idx,
                    "level": int(entry.get("level") or 1),
                    "type": entry.get("type") or "chapter",
                    "title_urdu": clean_honorific((entry.get("title_ur") or entry.get("title_urdu") or "").strip()),
                    "title_english": clean_honorific((entry.get("title_en") or entry.get("title_english") or "").strip()),
                    "title_arabic": clean_honorific((entry.get("title_ar") or entry.get("title_arabic") or "").strip()),
                    "title_roman_urdu": clean_honorific((entry.get("title_ru") or entry.get("title_roman_urdu") or "").strip()),
                    "printed_page": printed_page,
                    "pdf_page": pdf_page,
                    "image": img_rel,
                }
                norm_toc.append(item)
                if isinstance(pdf_page, int):
                    toc_by_page.setdefault(pdf_page, []).append(item["title_urdu"])

            pages = []
            for pnum, pf in enumerate(page_files, start=1):
                rec = text_by_page.get(pnum, {})
                txt = (rec.get("text") or "").replace("\r\n", "\n").replace("\r", "\n").replace("\ufffd", "")
                pages.append({
                    "page_number": pnum,
                    "printed_page": rec.get("printed_page"),
                    "image": f"pages/{os.path.basename(pf)}",
                    "width": 0,
                    "height": 0,
                    "size_bytes": 0,
                    "text_source": "vision_unicode",
                    "text": txt,
                    "detected_headings": [],
                    "toc_headings": toc_by_page.get(pnum, []),
                })

            book = {
                "schema_version": "2.0",
                "generated_at": now_iso,
                "slug": slug,
                "title_urdu": t_ur,
                "title_english": t_en,
                "title_arabic": t_ar,
                "title_roman_urdu": t_ru,
                "author_urdu": AUTHOR_UR,
                "author_english": AUTHOR_EN,
                "publisher": raw_meta.get("publisher") or "Maktaba-tul-Faqeer",
                "language": raw_meta.get("language") or "ur",
                "direction": "rtl",
                "category": "Tasawwuf & Islah",
                "page_count": len(pages),
                "page_offset": offset,
                "text_source": "vision_unicode",
                "text_pages_count": sum(1 for p in pages if p["text"].strip()),
                "text_char_count": sum(len(p["text"]) for p in pages),
                "cover_image": "cover.webp",
                "full_text_file": "full_text.txt",
                "source_url": raw_meta.get("source_url") or KHUTBAAT_SOURCE,
                "toc_count": len(norm_toc),
                "toc": norm_toc,
                "headings_by_page": {},
                "pages": pages,
            }
            write_json(os.path.join(book_dir, "book.json"), book)
            converted.append(slug)
            print(f"  -> converted {slug}: {len(pages)} pages, {book['text_pages_count']} text, {len(norm_toc)} toc", flush=True)
    normalize_book_and_rebuild_catalog(set(converted))


if __name__ == "__main__":
    main()
