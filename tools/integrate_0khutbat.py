import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAK = os.path.join(ROOT, "maktaba")
SRC_DIR = r"C:\phpserver\www\0Khutbat"

BOOK_MAP = {
    3271: "khutbaat-e-faqeer-vol-11",
    3255: "khutbaat-e-faqeer-vol-29",
    3256: "khutbaat-e-faqeer-vol-30",
    3252: "khutbaat-e-faqeer-vol-31",
    3265: "khutbaat-e-faqeer-vol-39",
    3266: "khutbaat-e-faqeer-vol-40",
    3249: "khutbaat-e-faqeer-vol-41",
}

EXTRA_SYNS = [
    ["توبہ", "استغفار", "ندامت", "رجوع"],
    ["ذکر", "تسبیح", "تہلیل", "اوراد", "وظائف"],
    ["محبت", "عشق", "الفت", "مؤدت"],
    ["خشوع", "خضوع", "عاجزی", "انکساری", "تواضع"],
    ["نماز", "صلوۃ", "صلاۃ", "سجدہ", "رکوع"],
    ["روزہ", "صوم", "رمضان", "افطار", "سحری"],
    ["حج", "عمرہ", "طواف", "حرم", "کعبہ", "مکہ", "مدینہ"],
    ["نکاح", "شادی", "ازدواج", "ولیمہ", "رخصتی"],
    ["تکبر", "غرور", "انانیت", "کبر", "فخر"],
    ["حسد", "جلن", "بغض", "کینہ", "عداوت"],
    ["پردہ", "حجاب", "حیا", "عفت", "پاکدامنی", "شرم"],
    ["تربیت", "پرورش", "اصلاح", "تزکیہ", "اخلاق"],
    ["اولاد", "بچے", "بچیوں", "بیٹا", "بیٹی"],
    ["موت", "وفات", "انتقال", "جنازہ", "قبر", "آخرت"],
    ["دعا", "مناجات", "التجا", "فریاد", "استدعا"],
]


def norm(s):
    s = (s or "").strip().lower()
    s = re.sub(r"[\u064b-\u065f\u0670\u06d6-\u06ed]", "", s)
    s = s.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ٱ", "ا")
    s = s.replace("ى", "ی").replace("ي", "ی").replace("ئ", "ی")
    s = s.replace("ك", "ک").replace("ة", "ہ").replace("ھ", "ہ")
    s = re.sub(r"[^\w\u0600-\u06ff]+", " ", s).strip()
    return re.sub(r"\s+", " ", s)


def extract_synonyms():
    ft_path = os.path.join(SRC_DIR, "fatawa.js")
    txt = open(ft_path, encoding="utf-8-sig", errors="ignore").read()
    raw_groups = re.findall(r'inp\.rp\("([^"]+)"\)', txt)
    groups = []
    seen = set()

    for raw in raw_groups:
        parts = []
        for p in raw.split("-"):
            p = p.replace("٪", "").replace("%", "").strip()
            if len(p) >= 2 and p not in parts:
                parts.append(p)
        if len(parts) >= 2:
            key = tuple(sorted(norm(x) for x in parts))
            if key not in seen:
                seen.add(key)
                groups.append(parts)

    for parts in EXTRA_SYNS:
        key = tuple(sorted(norm(x) for x in parts))
        if key not in seen:
            seen.add(key)
            groups.append(parts)

    out_path = os.path.join(MAK, "search_synonyms.json")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(groups, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print(f"Wrote {out_path}: {len(groups)} synonym groups")
    return groups


def extract_extra_khutbaat_titles():
    catalog = json.load(open(os.path.join(MAK, "catalog.json"), encoding="utf-8"))
    by_slug = {b["slug"]: b for b in catalog["books"]}
    existing_toc = json.load(open(os.path.join(MAK, "toc_index.json"), encoding="utf-8"))["entries"]
    existing_keys = {(e["book_slug"], norm(e["title_urdu"])) for e in existing_toc}

    am_path = os.path.join(SRC_DIR, "data.AM")
    raw = open(am_path, encoding="utf-8-sig", errors="ignore").read()

    extra = []
    seen_extra = set()
    for ln in raw.splitlines():
        m = re.search(r'read-book-(\d+)#page-(\d+)[^>]*>(.*?)</a>', ln)
        if not m:
            continue
        bid = int(m.group(1))
        if bid not in BOOK_MAP:
            continue
        slug = BOOK_MAP[bid]
        binfo = by_slug.get(slug)
        if not binfo:
            continue
        printed = int(m.group(2))
        title = re.sub(r"<[^>]+>", "", m.group(3)).strip()
        title = re.sub(r"\s+", " ", title)
        if len(title) < 3 or title == "﷽":
            continue
        nt = norm(title)
        if not nt or (slug, nt) in existing_keys or (slug, nt) in seen_extra:
            continue
        seen_extra.add((slug, nt))
        offset = int(binfo.get("page_offset") or 0)
        page_count = int(binfo.get("page_count") or 1)
        pdf_page = max(1, min(page_count, printed + offset))
        extra.append({
            "book_slug": slug,
            "toc_id": f"{slug}-ext-{len(extra)+1:04d}",
            "level": 2,
            "type": "khutbah_index",
            "printed_page": printed,
            "pdf_page": pdf_page,
            "title_urdu": title,
            "title_english": "",
            "title_arabic": "",
            "title_roman_urdu": "",
            "source": "0Khutbat",
        })

    out_path = os.path.join(MAK, "extra_toc_index.json")
    mj_path = r"C:\phpserver\www\Maktaba Jibreel Andriod Version With Books and info\islahi_dataset\islahi_books.jsonl"
    mj_added = 0
    if os.path.isfile(mj_path):
        with open(mj_path, encoding="utf-8", errors="ignore") as fh:
            for line in fh:
                if "ذوالفقار" not in line and "ذو الفقار" not in line:
                    continue
                try:
                    o = json.loads(line)
                except Exception:
                    continue
                title_book = (o.get("title") or "").strip()
                author = (o.get("author") or "").strip()
                if not any(k in (title_book + " " + author) for k in ("ذوالفقار", "ذو الفقار", "خطبات فقیر")):
                    continue
                slug = None
                m_vol = re.search(r"خطبات فقیر جلد\s*(\d+)", title_book)
                if m_vol:
                    slug = f"khutbaat-e-faqeer-vol-{int(m_vol.group(1)):02d}"
                elif "اہل دل" in title_book and "1" in title_book:
                    slug = "ahl-e-dil-ke-tarpa-dene-wale-waqiaat-vol-01"
                elif "برکات رمضان" in title_book:
                    slug = "barakaat-e-ramzan"
                elif "تابہ منزل" in title_book:
                    slug = "ta-ba-manzil-sirf-deewanay-gaye"
                elif "بدنظری" in title_book:
                    slug = "bad-nazri"
                if not slug or slug not in by_slug:
                    continue
                binfo = by_slug[slug]
                page_count = int(binfo.get("page_count") or 1)
                for h in o.get("toc") or []:
                    ht = re.sub(r"\s+", " ", (h.get("heading") or "").strip())
                    if len(ht) < 3 or ht in ("فہرست", "﷽"):
                        continue
                    nt = norm(ht)
                    if not nt or (slug, nt) in existing_keys or (slug, nt) in seen_extra:
                        continue
                    seen_extra.add((slug, nt))
                    raw_pg = str(h.get("page") or "1")
                    m_pg = re.search(r"\d+", raw_pg)
                    pdf_page = int(m_pg.group(0)) if m_pg else 1
                    pdf_page = max(1, min(page_count, pdf_page))
                    extra.append({
                        "book_slug": slug,
                        "toc_id": f"{slug}-mj-{len(extra)+1:04d}",
                        "level": 2,
                        "type": "mj_index",
                        "printed_page": None,
                        "pdf_page": pdf_page,
                        "title_urdu": ht,
                        "title_english": "",
                        "title_arabic": "",
                        "title_roman_urdu": "",
                        "source": "MaktabaJibreel",
                    })
                    mj_added += 1

    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(
            {
                "schema_version": "2.0",
                "source": "0Khutbat/data.AM + MaktabaJibreel/islahi_books.jsonl (Peer Zulfiqar books only)",
                "total_entries": len(extra),
                "entries": extra,
            },
            fh,
            ensure_ascii=False,
            indent=2,
        )
        fh.write("\n")
    print(f"Wrote {out_path}: {len(extra)} new alternate Urdu headings ({mj_added} from Maktaba Jibreel, 0 existing TOC touched)")
    return extra


def main():
    extract_synonyms()
    extract_extra_khutbaat_titles()


if __name__ == "__main__":
    main()
