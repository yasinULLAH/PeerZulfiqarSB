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

WAVE2_STD_ZIPS = [
    "books_wave2_account_1_full_with_webps.zip",
    "books_wave2_account_3_full_with_webps.zip",
    "books_wave2_account_4_full_with_webps.zip",
]
WAVE2_FLAT_ZIP = "books_wave2_account_2_full_with_webps.zip"
WAVE2_FLAT_SLUGS = ["ba-adab-ba-naseeb", "bad-nazri", "ilm-e-nafe"]


def extract_std():
    slugs = []
    for zn in WAVE2_STD_ZIPS:
        zp = os.path.join(NEW_DIR, zn)
        if not os.path.isfile(zp):
            continue
        print(f"Extracting {zn} ...", flush=True)
        with zipfile.ZipFile(zp, "r") as zf:
            members = [m for m in zf.namelist() if m.startswith("maktaba/books/")]
            found = sorted({m.split("/")[2] for m in members if len(m.split("/")) > 2})
            zf.extractall(os.path.dirname(NEW_DIR), members=members)
            slugs.extend(found)
            print(f"  -> {len(members)} files ({found})", flush=True)
    return slugs


def extract_flat():
    zp = os.path.join(NEW_DIR, WAVE2_FLAT_ZIP)
    if not os.path.isfile(zp):
        return []
    print(f"Extracting & converting {WAVE2_FLAT_ZIP} ...", flush=True)
    now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    slugs = []
    with zipfile.ZipFile(zp, "r") as zf:
        names = set(zf.namelist())
        for slug in WAVE2_FLAT_SLUGS:
            book_dir = os.path.join(BOOKS_DIR, slug)
            pages_dir = os.path.join(book_dir, "pages")
            os.makedirs(pages_dir, exist_ok=True)
            if f"{slug}/cover.webp" in names:
                with open(os.path.join(book_dir, "cover.webp"), "wb") as out:
                    out.write(zf.read(f"{slug}/cover.webp"))
            page_files = sorted(n for n in names if n.startswith(f"{slug}/pages/") and n.lower().endswith(".webp"))
            for pf in page_files:
                with open(os.path.join(pages_dir, os.path.basename(pf)), "wb") as out:
                    out.write(zf.read(pf))

            raw_meta = json.loads(zf.read(f"{slug}/book.json").decode("utf-8"))
            raw_toc = json.loads(zf.read(f"{slug}/toc.json").decode("utf-8"))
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
            slugs.append(slug)
            print(f"  -> converted {slug}: {len(pages)} pages, {book['text_pages_count']} text, {len(norm_toc)} toc", flush=True)
    return slugs


def main():
    new_slugs = extract_std() + extract_flat()
    normalize_book_and_rebuild_catalog(set(new_slugs))


if __name__ == "__main__":
    main()
