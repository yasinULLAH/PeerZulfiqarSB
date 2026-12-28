import datetime
import json
import os
import re
import zipfile
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEW_DIR = os.path.join(ROOT, "newORmissingBooks")
MAK = os.path.join(ROOT, "maktaba")
BOOKS_DIR = os.path.join(MAK, "books")

AUTHOR_UR = "حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ"
AUTHOR_EN = "Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)"
AUTHOR_AR = "حضرة مولانا بير ذو الفقار أحمد النقشبندي رحمه الله تعالى"

COLLECTION_UR = "مکتبہ خطباتِ فقیر — حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ"
COLLECTION_EN = "Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)"
COLLECTION_AR = "مكتبة خطبات فقير — حضرة مولانا بير ذو الفقار أحمد النقشبندي رحمه الله تعالى"
COLLECTION_RU = "Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi Rahmatullahi Alayh"

KHUTBAAT_SOURCE = "https://archive.org/details/KHUTBAATEFAQEERAllInOne"

STD_ZIPS = [
    "khutbaat_faqeer_account_1_full_with_webps (1).zip",
    "khutbaat_faqeer_account_2_vol24_vol25_full_with_webps.zip",
    "khutbaat_faqeer_account_3_vol26_vol44_full_with_webps.zip",
    "khutbaat_faqeer_account_4_books_full_with_webps.zip",
    "books_account_1_full_with_webps.zip",
    "books_account_2_full_with_webps.zip",
    "books_account_3_full_with_webps.zip",
]

FLAT_ZIP = "books_account_4_full_with_webps.zip"
FLAT_SLUGS = [
    "misali-izdewaji-zindagi",
    "amal-se-zindagi-banti-hai",
    "gharaylu-jhagron-se-nijat",
]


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


def extract_vol_num(slug):
    m = re.search(r"^khutbaat-e-faqeer-vol-(\d+)$", slug)
    return int(m.group(1)) if m else None


def sort_key(slug):
    vn = extract_vol_num(slug)
    if vn is not None:
        return (0, vn, slug)
    if "ahl-e-dil" in slug or "ahle-dil" in slug:
        m = re.search(r"vol-(\d+)$", slug)
        return (1, int(m.group(1)) if m else 99, slug)
    return (2, 0, slug)


def extract_std_zips():
    new_slugs = []
    for zn in STD_ZIPS:
        zp = os.path.join(NEW_DIR, zn)
        if not os.path.isfile(zp):
            continue
        print(f"Extracting {zn} ...", flush=True)
        with zipfile.ZipFile(zp, "r") as zf:
            members = [m for m in zf.namelist() if m.startswith("maktaba/books/")]
            found = sorted({m.split("/")[2] for m in members if len(m.split("/")) > 2})
            zf.extractall(ROOT, members=members)
            new_slugs.extend(found)
            print(f"  -> {len(members)} files ({found})", flush=True)
    return new_slugs


def extract_and_convert_flat_zip():
    zp = os.path.join(NEW_DIR, FLAT_ZIP)
    if not os.path.isfile(zp):
        return []
    print(f"Extracting & converting {FLAT_ZIP} ...", flush=True)
    now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    new_slugs = []
    with zipfile.ZipFile(zp, "r") as zf:
        for slug in FLAT_SLUGS:
            book_dir = os.path.join(BOOKS_DIR, slug)
            pages_dir = os.path.join(book_dir, "pages")
            os.makedirs(pages_dir, exist_ok=True)

            cover_src = f"{slug}/cover.webp"
            if cover_src in zf.namelist():
                with open(os.path.join(book_dir, "cover.webp"), "wb") as out:
                    out.write(zf.read(cover_src))

            page_files = sorted(
                n for n in zf.namelist()
                if n.startswith(f"{slug}/pages/") and n.lower().endswith(".webp")
            )
            for pf in page_files:
                fname = os.path.basename(pf)
                with open(os.path.join(pages_dir, fname), "wb") as out:
                    out.write(zf.read(pf))

            raw_meta = json.loads(zf.read(f"{slug}/book.json").decode("utf-8"))
            raw_toc = json.loads(zf.read(f"{slug}/toc.json").decode("utf-8"))
            raw_jsonl = zf.read(f"{slug}/pages_text.jsonl").decode("utf-8").splitlines()
            text_by_page = {}
            for line in raw_jsonl:
                if not line.strip():
                    continue
                obj = json.loads(line)
                pnum = int(obj.get("page") or 0)
                text_by_page[pnum] = obj

            t_ur = clean_honorific(raw_meta.get("title_ur") or raw_meta.get("title_urdu") or slug)
            t_en = clean_honorific(raw_meta.get("title_en") or raw_meta.get("title_english") or slug)
            t_ar = clean_honorific(raw_meta.get("title_ar") or raw_meta.get("title_arabic") or t_ur)
            t_ru = clean_honorific(raw_meta.get("title_ru") or raw_meta.get("title_roman_urdu") or t_en)
            offset = int(raw_meta.get("page_offset") or 0)

            norm_toc = []
            toc_by_page = {}
            for idx, entry in enumerate(raw_toc, start=1):
                pdf_page = entry.get("pdf_page")
                printed_page = entry.get("printed_page")
                img_rel = f"pages/page-{int(pdf_page):04d}.webp" if pdf_page else ""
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
            for pnum in range(1, len(page_files) + 1):
                rec = text_by_page.get(pnum, {})
                txt = (rec.get("text") or "").replace("\r\n", "\n").replace("\r", "\n").replace("\ufffd", "")
                pp = rec.get("printed_page")
                img_rel = f"pages/page-{pnum:04d}.webp"
                pages.append({
                    "page_number": pnum,
                    "printed_page": pp,
                    "image": img_rel,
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
            new_slugs.append(slug)
            print(f"  -> converted {slug}: {len(pages)} pages, {book['text_pages_count']} text, {len(norm_toc)} toc", flush=True)
    return new_slugs


def normalize_book_and_rebuild_catalog(new_slugs_set):
    now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    old_catalog = read_json(os.path.join(MAK, "catalog.json"))
    old_by_slug = {b["slug"]: b for b in old_catalog.get("books", [])}

    all_slugs = sorted(
        [d for d in os.listdir(BOOKS_DIR) if os.path.isdir(os.path.join(BOOKS_DIR, d)) and os.path.isfile(os.path.join(BOOKS_DIR, d, "book.json"))],
        key=sort_key,
    )

    catalog_books = []
    global_toc = []
    total_pages = 0
    total_text_pages = 0
    total_text_chars = 0
    total_webp_bytes = 0
    audit_notes = []

    for slug in all_slugs:
        book_dir = os.path.join(BOOKS_DIR, slug)
        bpath = os.path.join(book_dir, "book.json")
        book = read_json(bpath)
        vn = extract_vol_num(slug)

        if vn is not None:
            t_ur = f"خطباتِ فقیر (جلد {vn})"
            t_en = f"Khutbaat-e-Faqeer (Volume {vn})"
            t_ar = f"خطبات فقير (المجلد {vn})"
            t_ru = f"Khutbaat-e-Faqeer (Jild {vn})"
            desc_ur = f"حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ کے اصلاحی و ایمانی خطبات کا مجموعہ — جلد {vn}۔"
            desc_en = f"Collection of spiritual and reformative discourses by Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh) — Volume {vn}."
            cat = "Tasawwuf & Islah"
        elif slug == "ahl-e-dil-ke-tarpa-dene-wale-waqiaat-vol-01":
            t_ur = "اہلِ دل کے تڑپا دینے والے واقعات (جلد 1)"
            t_en = "Ahl-e-Dil ke Tarpa Dene Wale Waqiaat (Volume 1)"
            t_ar = "أحداث مؤثرة من حياة أهل القلوب (المجلد 1)"
            t_ru = "Ahl-e-Dil ke Tarpa Dene Wale Waqiaat (Jild 1)"
            desc_ur = f"{AUTHOR_UR} کی تصنیف — {t_ur}۔"
            desc_en = f"By {AUTHOR_EN} — {t_en}."
            cat = "Tasawwuf & Islah"
        elif slug in ("ahle-dil-vol-02", "ahle-dil-vol-03", "ahle-dil-vol-04"):
            num = int(slug.split("-")[-1])
            t_ur = f"اہلِ دل کے تڑپا دینے والے واقعات (جلد {num})"
            t_en = f"Ahl-e-Dil ke Tarpa Dene Wale Waqiaat (Volume {num})"
            t_ar = f"أحداث مؤثرة من حياة أهل القلوب (المجلد {num})"
            t_ru = f"Ahl-e-Dil ke Tarpa Dene Wale Waqiaat (Jild {num})"
            desc_ur = f"{AUTHOR_UR} کی تصنیف — {t_ur}۔"
            desc_en = f"By {AUTHOR_EN} — {t_en}."
            cat = "Tasawwuf & Islah"
        else:
            t_ur = clean_honorific((book.get("title_urdu") or slug).strip())
            t_en = clean_honorific((book.get("title_english") or slug).strip())
            t_ar = clean_honorific((book.get("title_arabic") or t_ur).strip())
            t_ru = clean_honorific((book.get("title_roman_urdu") or t_en).strip())
            desc_ur = clean_honorific(book.get("description_urdu") or f"{AUTHOR_UR} کی تصنیف — {t_ur}۔")
            desc_en = clean_honorific(book.get("description_english") or f"By {AUTHOR_EN} — {t_en}.")
            cat = book.get("category") or "Tasawwuf & Islah"

        is_new = slug in new_slugs_set

        norm_toc = []
        toc_by_page = {}
        for idx, entry in enumerate(book.get("toc") or [], start=1):
            pdf_page = entry.get("pdf_page")
            printed_page = entry.get("printed_page")
            img_rel = entry.get("image") or (f"pages/page-{int(pdf_page):04d}.webp" if isinstance(pdf_page, int) else "")
            if img_rel.startswith(f"books/{slug}/"):
                img_rel = img_rel[len(f"books/{slug}/"):]
            toc_id = f"{slug}-toc-{idx:03d}"
            item = {
                "id": toc_id,
                "order": idx,
                "level": int(entry.get("level") or 1),
                "type": entry.get("type") or ("khutbah" if vn is not None else "chapter"),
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
                "category": cat,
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

        pages = book.get("pages") or []
        text_pages = 0
        text_chars = 0
        book_webp_bytes = 0
        empty_pages = []

        if is_new:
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
                    try:
                        with Image.open(img_path) as im:
                            p["width"], p["height"] = im.size
                    except Exception:
                        pass
                raw_txt = (p.get("text") or "").replace("\r\n", "\n").replace("\r", "\n").replace("\ufffd", "")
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
                txt_lines.append(f"--- Page {pnum} (Printed: {pp}) ---" if pp is not None else f"--- Page {pnum} ---")
                txt_lines.append(raw_txt.strip())
                txt_lines.append("")

            cover_path = os.path.join(book_dir, "cover.webp")
            cover_bytes = os.path.getsize(cover_path) if os.path.isfile(cover_path) else 0
            book_webp_bytes += cover_bytes

            book["schema_version"] = "2.0"
            book["generated_at"] = now_iso
            book["slug"] = slug
            book["title_urdu"] = t_ur
            book["title_english"] = t_en
            book["title_arabic"] = t_ar
            book["title_roman_urdu"] = t_ru
            book["author_urdu"] = AUTHOR_UR
            book["author_english"] = AUTHOR_EN
            book["language"] = "ur"
            book["direction"] = "rtl"
            book["category"] = cat
            book["cover_image"] = "cover.webp"
            book["full_text_file"] = "full_text.txt"
            book["toc"] = norm_toc
            book["toc_count"] = len(norm_toc)
            book["headings_by_page"] = {}
            book["page_count"] = len(pages)
            book["text_source"] = "vision_unicode"
            book["text_pages_count"] = text_pages
            book["text_char_count"] = text_chars
            book["total_webp_bytes"] = book_webp_bytes
            write_json(bpath, book)
            with open(os.path.join(book_dir, "full_text.txt"), "w", encoding="utf-8", newline="\n") as fh:
                fh.write("\n".join(txt_lines))
            if empty_pages:
                audit_notes.append(f"{slug}: {len(empty_pages)} empty text pages ({empty_pages[:10]})")
        else:
            prev = old_by_slug.get(slug, {})
            text_pages = prev.get("text_pages_count", book.get("text_pages_count", 0))
            text_chars = prev.get("text_char_count", book.get("text_char_count", 0))
            book_webp_bytes = book.get("total_webp_bytes", int(round(prev.get("total_webp_mb", 0) * 1048576)))
            cover_bytes = prev.get("cover_bytes", 0)

        prev = old_by_slug.get(slug, {})
        entry = {
            "slug": slug,
            "title_urdu": t_ur,
            "title_english": t_en,
            "title_arabic": t_ar,
            "title_roman_urdu": t_ru,
            "subtitle_urdu": AUTHOR_UR,
            "subtitle_english": AUTHOR_EN,
            "author_urdu": AUTHOR_UR,
            "author_english": AUTHOR_EN,
            "publisher": book.get("publisher") or prev.get("publisher") or "Maktaba-tul-Faqeer",
            "language": "ur",
            "direction": "rtl",
            "category": cat,
            "description_urdu": desc_ur,
            "description_english": desc_en,
            "page_count": len(pages),
            "page_offset": book.get("page_offset", prev.get("page_offset", 0)),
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
            "source_url": book.get("source_url") or prev.get("source_url") or KHUTBAAT_SOURCE,
            "pdf_download_url": prev.get("pdf_download_url") or "",
        }
        if vn is not None:
            entry["vol_num"] = vn
        if not is_new and prev.get("archive"):
            entry["archive"] = prev["archive"]
            entry["archive_bytes"] = prev.get("archive_bytes")
            entry["archive_sha256"] = prev.get("archive_sha256")
        catalog_books.append(entry)

        total_pages += len(pages)
        total_text_pages += text_pages
        total_text_chars += text_chars
        total_webp_bytes += book_webp_bytes

    present_vols = sorted(b["vol_num"] for b in catalog_books if "vol_num" in b)
    missing_vols = [v for v in range(1, max(present_vols) + 1) if v not in present_vols] if present_vols else []

    catalog = {
        "schema_version": "2.0",
        "generated_at": now_iso,
        "collection_title_urdu": COLLECTION_UR,
        "collection_title_english": COLLECTION_EN,
        "collection_title_arabic": COLLECTION_AR,
        "collection_title_roman_urdu": COLLECTION_RU,
        "source_collection_url": KHUTBAAT_SOURCE,
        "default_book_slug": catalog_books[0]["slug"] if catalog_books else None,
        "total_books": len(catalog_books),
        "total_pages": total_pages,
        "total_text_pages": total_text_pages,
        "total_text_chars": total_text_chars,
        "total_toc_entries": len(global_toc),
        "toc_languages": ["ur", "en", "ar", "ru"],
        "total_webp_mb": round(total_webp_bytes / 1048576.0, 2),
        "missing_volumes": missing_vols,
        "archives": old_catalog.get("archives", []),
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

    write_json(os.path.join(ROOT, "tools", "new_slugs.json"), sorted(new_slugs_set))

    print("\n=== MERGE SUMMARY ===")
    print(f"Total books & volumes: {len(catalog_books)} ({len(new_slugs_set)} newly merged)")
    print(f"Khutbaat-e-Faqeer vols: {len(present_vols)} (missing: {missing_vols})")
    print(f"Total pages: {total_pages:,} | Text pages: {total_text_pages:,} | Chars: {total_text_chars:,}")
    print(f"Total TOC entries: {len(global_toc):,}")
    if audit_notes:
        print(f"Audit notes ({len(audit_notes)}):")
        for line in audit_notes:
            print("  -", line)


def main():
    new_slugs = extract_std_zips() + extract_and_convert_flat_zip()
    normalize_book_and_rebuild_catalog(set(new_slugs))


if __name__ == "__main__":
    main()
