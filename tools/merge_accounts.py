import base64
import datetime
import glob
import io
import json
import os
import re
import zipfile
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAK = os.path.join(ROOT, "maktaba")
BOOKS_DIR = os.path.join(MAK, "books")

AUTHOR_UR = "حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ"
AUTHOR_EN = "Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)"
AUTHOR_AR = "حضرة مولانا بير ذو الفقار أحمد النقشبندي رحمه الله تعالى"

COLLECTION_UR = "مکتبہ خطباتِ فقیر — حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ"
COLLECTION_EN = "Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)"
COLLECTION_AR = "مكتبة خطبات فقير — حضرة مولانا بير ذو الفقار أحمد النقشبندي رحمه الله تعالى"
COLLECTION_RU = "Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi Rahmatullahi Alayh"

SOURCE_URL = "https://archive.org/details/KHUTBAATEFAQEERAllInOne"


def read_json(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def clean_honorific(value):
    if not isinstance(value, str):
        return value
    value = value.replace("دامت برکاتہم العالیہ", "رحمۃ اللہ علیہ")
    value = value.replace("دامت برکاتہم", "رحمۃ اللہ علیہ")
    value = value.replace("Damat Barakatuhum", "Rahmatullahi Alayh")
    value = value.replace("damat barakatuhum", "Rahmatullahi Alayh")
    return value


def extract_archives():
    os.makedirs(BOOKS_DIR, exist_ok=True)
    for i in range(1, 5):
        full_zip = os.path.join(ROOT, f"khutbaat_faqeer_account_{i}_full_with_webps.zip")
        if not os.path.isfile(full_zip):
            print(f"SKIP missing {full_zip}")
            continue
        print(f"Extracting {os.path.basename(full_zip)} ...", flush=True)
        with zipfile.ZipFile(full_zip, "r") as zf:
            members = [m for m in zf.namelist() if m.startswith("maktaba/books/")]
            zf.extractall(ROOT, members=members)
        print(f"  -> extracted {len(members)} files", flush=True)

    patch_matches = glob.glob(os.path.join(ROOT, "khutbaat_faqeer_account_2_vol19_patch*.zip"))
    if patch_matches:
        patch_zip = patch_matches[0]
        print(f"Applying patch {os.path.basename(patch_zip)} ...", flush=True)
        with zipfile.ZipFile(patch_zip, "r") as zf:
            members = [m for m in zf.namelist() if m.startswith("maktaba/books/")]
            zf.extractall(ROOT, members=members)
        print(f"  -> patched {len(members)} files", flush=True)


def extract_vol_num(slug):
    m = re.search(r"vol-(\d+)$", slug)
    return int(m.group(1)) if m else 0


def make_titles(vol_num):
    return (
        f"خطباتِ فقیر (جلد {vol_num})",
        f"Khutbaat-e-Faqeer (Volume {vol_num})",
        f"خطبات فقير (المجلد {vol_num})",
        f"Khutbaat-e-Faqeer (Jild {vol_num})",
    )


def normalize_and_merge():
    now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    slugs = sorted(
        [d for d in os.listdir(BOOKS_DIR) if os.path.isdir(os.path.join(BOOKS_DIR, d)) and d.startswith("khutbaat-e-faqeer-vol-")],
        key=extract_vol_num,
    )

    catalog_books = []
    global_toc = []
    total_pages = 0
    total_text_pages = 0
    total_text_chars = 0
    total_webp_bytes = 0
    audit_issues = []

    for slug in slugs:
        vol_num = extract_vol_num(slug)
        t_ur, t_en, t_ar, t_ru = make_titles(vol_num)
        book_dir = os.path.join(BOOKS_DIR, slug)
        bpath = os.path.join(book_dir, "book.json")
        if not os.path.isfile(bpath):
            audit_issues.append(f"{slug}: missing book.json")
            continue

        book = read_json(bpath)
        book["schema_version"] = "2.0"
        book["generated_at"] = now_iso
        book["slug"] = slug
        book["vol_num"] = vol_num
        book["title_urdu"] = t_ur
        book["title_english"] = t_en
        book["title_arabic"] = t_ar
        book["title_roman_urdu"] = t_ru
        book["author_urdu"] = AUTHOR_UR
        book["author_english"] = AUTHOR_EN
        book["language"] = "ur"
        book["direction"] = "rtl"
        book["category"] = "Tasawwuf & Islah"
        book["cover_image"] = "cover.webp"
        book["full_text_file"] = "full_text.txt"
        book["source_url"] = SOURCE_URL
        for key in ("subtitle_urdu", "subtitle_english", "description_urdu", "description_english"):
            if key in book:
                book[key] = clean_honorific(book[key])

        raw_toc = book.get("toc") or []
        norm_toc = []
        toc_by_page = {}
        for idx, entry in enumerate(raw_toc, start=1):
            pdf_page = entry.get("pdf_page")
            printed_page = entry.get("printed_page")
            img_rel = entry.get("image") or (f"pages/page-{int(pdf_page):04d}.webp" if pdf_page else "")
            if img_rel.startswith(f"books/{slug}/"):
                img_rel = img_rel[len(f"books/{slug}/"):]
            toc_id = f"{slug}-toc-{idx:03d}"
            item = {
                "id": toc_id,
                "order": idx,
                "level": int(entry.get("level") or 1),
                "type": entry.get("type") or "khutbah",
                "title_urdu": clean_honorific((entry.get("title_urdu") or "").strip()),
                "title_english": clean_honorific((entry.get("title_english") or "").strip()),
                "title_arabic": clean_honorific((entry.get("title_arabic") or "").strip()),
                "title_roman_urdu": clean_honorific((entry.get("title_roman_urdu") or "").strip()),
                "printed_page": printed_page,
                "pdf_page": pdf_page,
                "image": img_rel,
            }
            norm_toc.append(item)
            if isinstance(pdf_page, int):
                toc_by_page.setdefault(pdf_page, []).append(item["title_urdu"])
            global_toc.append({
                "book_slug": slug,
                "book_title_urdu": t_ur,
                "book_title_english": t_en,
                "book_title_arabic": t_ar,
                "book_title_roman_urdu": t_ru,
                "language": "ur",
                "category": "Tasawwuf & Islah",
                "toc_id": toc_id,
                "level": item["level"],
                "type": item["type"],
                "title_urdu": item["title_urdu"],
                "title_english": item["title_english"],
                "title_arabic": item["title_arabic"],
                "title_roman_urdu": item["title_roman_urdu"],
                "printed_page": printed_page,
                "pdf_page": pdf_page,
                "image": f"books/{slug}/{img_rel}" if img_rel else "",
            })

        book["toc"] = norm_toc
        book["toc_count"] = len(norm_toc)
        book["headings_by_page"] = {}

        pages = book.get("pages") or []
        text_pages = 0
        text_chars = 0
        book_webp_bytes = 0
        bad_fffd = 0
        missing_imgs = 0
        empty_pages = []
        txt_lines = [
            "=" * 80,
            f"BOOK: {t_ur} | {t_en}",
            f"AUTHOR: {AUTHOR_UR} | {AUTHOR_EN}",
            f"SLUG: {slug} | PAGES: {len(pages)}",
            "TEXT SOURCE: vision_unicode",
            "=" * 80,
            "",
        ]

        for p in pages:
            pnum = int(p.get("page_number") or 0)
            p["page_number"] = pnum
            img_rel = p.get("image") or f"pages/page-{pnum:04d}.webp"
            p["image"] = img_rel
            img_path = os.path.join(book_dir, img_rel.replace("/", os.sep))
            if os.path.isfile(img_path):
                sz = os.path.getsize(img_path)
                p["size_bytes"] = sz
                book_webp_bytes += sz
                if not p.get("width") or not p.get("height"):
                    try:
                        with Image.open(img_path) as im:
                            p["width"], p["height"] = im.size
                    except Exception:
                        pass
            else:
                missing_imgs += 1

            raw_txt = p.get("text") or ""
            raw_txt = raw_txt.replace("\r\n", "\n").replace("\r", "\n")
            if "\ufffd" in raw_txt:
                bad_fffd += raw_txt.count("\ufffd")
            raw_txt = raw_txt.replace("\ufffd", "")
            p["text"] = raw_txt
            p["text_source"] = "vision_unicode"
            p["detected_headings"] = []
            p["toc_headings"] = toc_by_page.get(pnum, [])

            if raw_txt.strip():
                text_pages += 1
            else:
                empty_pages.append(pnum)
            text_chars += len(raw_txt)

            pp = p.get("printed_page")
            header = f"--- Page {pnum} (Printed: {pp}) ---" if pp is not None else f"--- Page {pnum} ---"
            txt_lines.append(header)
            txt_lines.append(raw_txt.strip())
            txt_lines.append("")

        cover_path = os.path.join(book_dir, "cover.webp")
        cover_bytes = os.path.getsize(cover_path) if os.path.isfile(cover_path) else 0
        book_webp_bytes += cover_bytes

        book["page_count"] = len(pages)
        book["text_source"] = "vision_unicode"
        book["text_pages_count"] = text_pages
        book["text_char_count"] = text_chars
        book["total_webp_bytes"] = book_webp_bytes

        write_json(bpath, book)
        with open(os.path.join(book_dir, "full_text.txt"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(txt_lines))

        if bad_fffd:
            audit_issues.append(f"{slug}: stripped {bad_fffd} replacement chars")
        if missing_imgs:
            audit_issues.append(f"{slug}: {missing_imgs} missing webp images")
        if empty_pages:
            audit_issues.append(f"{slug}: {len(empty_pages)} empty text pages ({empty_pages[:10]})")

        total_pages += len(pages)
        total_text_pages += text_pages
        total_text_chars += text_chars
        total_webp_bytes += book_webp_bytes

        catalog_books.append({
            "slug": slug,
            "vol_num": vol_num,
            "title_urdu": t_ur,
            "title_english": t_en,
            "title_arabic": t_ar,
            "title_roman_urdu": t_ru,
            "subtitle_urdu": AUTHOR_UR,
            "subtitle_english": AUTHOR_EN,
            "author_urdu": AUTHOR_UR,
            "author_english": AUTHOR_EN,
            "publisher": "Maktaba-e-Faqeer",
            "language": "ur",
            "direction": "rtl",
            "category": "Tasawwuf & Islah",
            "description_urdu": f"حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ کے اصلاحی و ایمانی خطبات کا مجموعہ — جلد {vol_num}۔",
            "description_english": f"Collection of spiritual and reformative discourses by Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh) — Volume {vol_num}.",
            "page_count": len(pages),
            "page_offset": book.get("page_offset", 0),
            "toc_count": len(norm_toc),
            "text_source": "vision_unicode",
            "text_pages_count": text_pages,
            "text_char_count": text_chars,
            "total_webp_mb": round(book_webp_bytes / 1048576.0, 2),
            "cover_bytes": cover_bytes,
            "cover_image": f"books/{slug}/cover.webp",
            "book_json": f"books/{slug}/book.json",
            "full_text_file": f"books/{slug}/full_text.txt",
            "pages_dir": f"books/{slug}/pages",
            "source_url": SOURCE_URL,
            "pdf_download_url": "",
        })
        print(f"  {slug}: {len(pages)} pages, {text_pages} text, {text_chars:,} chars, {len(norm_toc)} toc, {book_webp_bytes/1048576:.2f} MB", flush=True)

    present_vols = {b["vol_num"] for b in catalog_books}
    missing_vols = [v for v in range(1, 44) if v not in present_vols]

    catalog = {
        "schema_version": "2.0",
        "generated_at": now_iso,
        "collection_title_urdu": COLLECTION_UR,
        "collection_title_english": COLLECTION_EN,
        "collection_title_arabic": COLLECTION_AR,
        "collection_title_roman_urdu": COLLECTION_RU,
        "source_collection_url": SOURCE_URL,
        "default_book_slug": catalog_books[0]["slug"] if catalog_books else None,
        "total_books": len(catalog_books),
        "total_pages": total_pages,
        "total_text_pages": total_text_pages,
        "total_text_chars": total_text_chars,
        "total_toc_entries": len(global_toc),
        "toc_languages": ["ur", "en", "ar", "ru"],
        "total_webp_mb": round(total_webp_bytes / 1048576.0, 2),
        "missing_volumes": missing_vols,
        "books": catalog_books,
    }
    write_json(os.path.join(MAK, "catalog.json"), catalog)

    toc_index = {
        "schema_version": "2.0",
        "generated_at": now_iso,
        "languages": ["ur", "en", "ar", "ru"],
        "total_entries": len(global_toc),
        "entries": global_toc,
    }
    write_json(os.path.join(MAK, "toc_index.json"), toc_index)

    print("\n=== MERGE SUMMARY ===")
    print(f"Books: {len(catalog_books)} / 43 (missing volumes: {missing_vols})")
    print(f"Pages: {total_pages:,} | Text pages: {total_text_pages:,} | Chars: {total_text_chars:,}")
    print(f"TOC entries: {len(global_toc):,} | Total WebP: {total_webp_bytes/1048576:.2f} MB")
    if audit_issues:
        print(f"Audit notes ({len(audit_issues)}):")
        for line in audit_issues:
            print("  -", line)
    else:
        print("Audit: 0 issues!")


def main():
    extract_archives()
    normalize_and_merge()


if __name__ == "__main__":
    main()
