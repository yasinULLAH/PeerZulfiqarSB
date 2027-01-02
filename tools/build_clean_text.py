"""Build a text-only, copyright-stripped dataset for the books that are not
yet part of the 4-language results set.

For every remaining book it writes:
    <out>/books/<slug>/full_text.txt
    <out>/books/<slug>/<slug>.json

Front-matter publisher / copyright pages are detected and removed. Original
page numbers are preserved as gaps (nothing is renumbered).
"""

import argparse
import json
import re
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOKS_DIR = ROOT / "maktaba" / "books"
DEFAULT_BACKUP = ROOT / "results" / "pz_backup_latest.zip"
DEFAULT_OUT = ROOT / "maktaba_clean"

FRONT_SCAN_LIMIT = 8
TRIVIAL_LEN = 70

STRONG_COPYRIGHT = [
    re.compile(r"جملہ\s*حقوق"),
    re.compile(r"حقوق\s*(?:طباعت|اشاعت|بحق\s*ناشر)?\s*(?:و\s*اشاعت\s*)?(?:بحق\s*ناشر\s*)?محفوظ"),
    re.compile(r"©"),
    re.compile(r"\bisbn\b", re.I),
    re.compile(r"copyright", re.I),
    re.compile(r"all\s+rights\s+reserved", re.I),
    re.compile(r"کمپیوٹر\s*(?:کمپوزنگ|کتابت)"),
    re.compile(r"کمپوزنگ\s*[:：]"),
    re.compile(r"مطبع"),
    re.compile(r"ملنے\s*کا\s*پتہ"),
    re.compile(r"اشاعت\s*(?:اول|دوم|سوم|چہارم|پنجم|ششم|ہفتم|ہشتم|نہم|دہم|گیارہ|بارہ|تیرہ|چودہ|پندرہ|سولہ|سترہ|اٹھارہ|انیس|بیس|اکیس|بائیس|تئیس|چوبیس|پچیس)"),
    re.compile(r"(?:پہلی|دوسری|تیسری|چوتھی|پانچویں|چھٹی|ساتویں|آٹھویں|نویں|دسویں)\s*اشاعت"),
    re.compile(r"نام\s*کتاب\s*[:：—-]"),
    re.compile(r"تفصیلات"),
    re.compile(r"ناشر\s*[:：]"),
    re.compile(r"قیمت\s*[:：]"),
    re.compile(r"تعداد\s*[:：]"),
    re.compile(r"published\s+by", re.I),
    re.compile(r"printed\s+by", re.I),
    re.compile(r"publisher\s*[:：]", re.I),
    re.compile(r"first\s+(?:edition|printing)", re.I),
    re.compile(r"price\s*[:：]", re.I),
]

CONTENT_START = [
    re.compile(r"پیش\s*لفظ"),
    re.compile(r"پیشِ\s*لفظ"),
    re.compile(r"عرض\s*ناشر"),
    re.compile(r"عرضِ?\s*مرتب"),
    re.compile(r"عرض\s*مرتب"),
    re.compile(r"دیباچہ"),
    re.compile(r"تمہید"),
    re.compile(r"مقدمہ"),
    re.compile(r"کتاب\s*سے\s*پہلے"),
    re.compile(r"حرفِ?\s*اول"),
    re.compile(r"فہرست"),
    re.compile(r"منہاج|باب\s*(?:اول|\d)"),
    re.compile(r"عنوان\s*[|｜]?\s*صفحہ"),
    re.compile(r"صفحہ\s*نمبر"),
    re.compile(r"^preface\b", re.I),
    re.compile(r"^foreword\b", re.I),
    re.compile(r"^introduction\b", re.I),
    re.compile(r"^contents\b", re.I),
]

TITLE_MARKERS = [
    (re.compile(r"ذوالفقار\s*احمد"), 2),
    (re.compile(r"مکتبۃ|مکتبہ|MAKTABA", re.I), 1),
    (re.compile(r"ناشر"), 2),
    (re.compile(r"از\s*افادات|افاداتِ|افادات\s*:"), 1),
    (re.compile(r"مرتب"), 1),
    (re.compile(r"معاون\s*خصوصی"), 1),
    (re.compile(r"فیصل\s*آباد|سنت\s*پورہ|اردو\s*بازار|کراچی|لاہور|راولپنڈی|دیوبند|گجرات"), 1),
    (re.compile(r"جلد\s*(?:اول|دوم|سوم|چہارم|پنجم|ششم|ہفتم|ہشتم|نہم|دہم|اکیس|انتیس|\d+)"), 1),
    (re.compile(r"اشاعت"), 1),
    (re.compile(r"دارالعلوم|جامعہ|مہتمم"), 1),
    (re.compile(r"published\s+by|printed\s+by", re.I), 2),
]

PHONE_RE = re.compile(r"(?:\+?92|\b0)\s?\d{2,4}[\s\-]?\d{6,8}")

SPACE_RE = re.compile(r"[ \t\u00a0]+")
STOP_TOKENS = {
    "کے", "کی", "کا", "اور", "میں", "سے", "پر", "ہے", "ہیں", "کیجئے",
    "صلی", "اللہ", "علیہ", "وسلم", "جلد", "اول", "دوم", "سوم", "چہارم",
    "پنجم", "ششم", "ہفتم", "ہشتم", "نہم", "دہم", "the", "and", "for", "with",
}


def title_tokens_of(book):
    title = norm(book.get("title_urdu") or "")
    tokens = []
    for raw in title.replace("|", " ").split(" "):
        tok = raw.strip("()[]{},.:;!?۔ﷺ")
        if len(tok) >= 4 and tok not in STOP_TOKENS:
            tokens.append(tok)
    return tokens[:4]


def norm(text):
    return SPACE_RE.sub(" ", (text or "").strip())


def is_strong_copyright(text):
    t = norm(text)
    if not t or len(t) > 2000:
        return False
    return any(rx.search(t) for rx in STRONG_COPYRIGHT)


def is_content_like(text):
    t = norm(text)
    if not t:
        return False
    head = t[:600]
    if any(rx.search(head) for rx in CONTENT_START):
        return True
    if "......" in head or "۔۔۔۔" in head:
        return True
    return len(t) > 1200


def is_title_page(text, title_tokens=()):
    t = norm(text)
    if not t or len(t) > 900:
        return False
    if is_content_like(t):
        return False
    score = sum(weight for rx, weight in TITLE_MARKERS if rx.search(t))
    if PHONE_RE.search(t):
        score += 1
    lines = [ln.strip() for ln in (text or "").splitlines() if ln.strip()]
    avg_line = len(t) / max(1, len(lines))
    if score >= 3 and (avg_line <= 45 or len(t) <= 220):
        return True
    title_hit = any(tok in t for tok in title_tokens)
    return title_hit and avg_line <= 45 and len(t) <= 700


def detect_front_matter(pages, title_tokens=()):
    """Return page_number values that belong to front matter."""
    limit = min(FRONT_SCAN_LIMIT, len(pages))
    cut = -1
    for i in range(limit):
        text = pages[i].get("text") or ""
        if is_content_like(text):
            break
        if is_strong_copyright(text) or is_title_page(text, title_tokens):
            cut = i
            continue
        if cut >= 0 and i == cut + 1 and len(norm(text)) < TRIVIAL_LEN:
            cut = i
    if cut < 0:
        return []
    return [p["page_number"] for p in pages[: cut + 1]]


def build_full_text(book, pages, removed):
    title_urdu = book.get("title_urdu") or book.get("slug")
    title_english = book.get("title_english") or ""
    author_urdu = book.get("author_urdu") or ""
    author_english = book.get("author_english") or ""
    bar = "=" * 80
    lines = [
        bar,
        f"BOOK: {title_urdu} | {title_english}".rstrip(" |"),
        f"AUTHOR: {author_urdu} | {author_english}".rstrip(" |"),
        f"SLUG: {book['slug']} | PAGES: {len(pages)}",
        f"TEXT SOURCE: {book.get('text_source', 'vision_unicode')}",
    ]
    if removed:
        lines.append(
            "REMOVED: front-matter pages carrying publisher / copyright / edition "
            f"information ({min(removed)}-{max(removed)})"
        )
    lines.append(bar)
    lines.append("")
    for page in pages:
        lines.append(f"--- Page {page['page_number']} ---")
        lines.append((page.get("text") or "").strip())
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def build_book_json(book, pages, removed):
    keep_headings = {}
    for key, value in (book.get("headings_by_page") or {}).items():
        if str(key).isdigit() and int(key) in removed:
            continue
        keep_headings[key] = value
    return {
        "schema_version": "2.0-text-only",
        "slug": book["slug"],
        "vol_num": book.get("vol_num"),
        "title_urdu": book.get("title_urdu"),
        "title_english": book.get("title_english"),
        "title_arabic": book.get("title_arabic"),
        "title_roman_urdu": book.get("title_roman_urdu"),
        "author_urdu": book.get("author_urdu"),
        "author_english": book.get("author_english"),
        "language": book.get("language"),
        "direction": book.get("direction"),
        "category": book.get("category"),
        "page_count": len(pages),
        "source_page_count": book.get("page_count") or len(pages) + len(removed),
        "page_offset": book.get("page_offset"),
        "text_source": book.get("text_source"),
        "text_pages_count": sum(1 for p in pages if (p.get("text") or "").strip()),
        "text_char_count": sum(len(p.get("text") or "") for p in pages),
        "full_text_file": "full_text.txt",
        "toc_count": len(book.get("toc") or []),
        "toc": book.get("toc") or [],
        "headings_by_page": keep_headings,
        "removed_pages": {
            "page_numbers": removed,
            "reason": "front_matter_copyright_publisher",
        },
        "source_url": book.get("source_url"),
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "pages": [
            {
                "page_number": p["page_number"],
                "printed_page": p.get("printed_page"),
                "text": p.get("text") or "",
            }
            for p in pages
        ],
    }


def done_slugs(backup):
    done = set()
    if not backup.exists():
        return done
    with zipfile.ZipFile(backup) as zf:
        for name in zf.namelist():
            m = re.search(r"(?:^|/)books/([^/]+)/matan_4lang\.json$", name)
            if m:
                done.add(m.group(1))
    return done


def load_book(slug):
    with (BOOKS_DIR / slug / "book.json").open(encoding="utf-8") as f:
        return json.load(f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    ap.add_argument("--backup", default=str(DEFAULT_BACKUP))
    ap.add_argument("--include-done", action="store_true")
    ap.add_argument("--only", default="", help="comma separated slugs")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--force", action="store_true", help="rebuild even if output exists")
    args = ap.parse_args()

    sys.stdout.reconfigure(encoding="utf-8")
    out_dir = Path(args.out)
    done = set() if args.include_done else done_slugs(Path(args.backup))
    all_slugs = sorted(p.name for p in BOOKS_DIR.iterdir() if p.is_dir())
    only = {s.strip() for s in args.only.split(",") if s.strip()}
    targets = [s for s in all_slugs if (s in only if only else s not in done)]
    if not args.force and not only:
        built = [
            s
            for s in targets
            if (out_dir / "books" / s / f"{s}.json").exists()
            and (out_dir / "books" / s / "full_text.txt").exists()
        ]
        if built:
            print(f"already built (skipped): {len(built)}")
        targets = [s for s in targets if s not in set(built)]

    print(f"books total: {len(all_slugs)} | already done: {len(done)} | to build: {len(targets)}")
    report = []
    for slug in targets:
        book = load_book(slug)
        pages = book.get("pages") or []
        removed = detect_front_matter(pages, title_tokens_of(book))
        removed_set = set(removed)
        kept = [p for p in pages if p["page_number"] not in removed_set]
        report.append((slug, pages, removed, kept))

    print("\n--- detection report ---")
    total_removed = 0
    for slug, pages, removed, kept in report:
        total_removed += len(removed)
        removed_set = set(removed)
        label = f"{slug[:46]:<46} -{len(removed)}"
        print(label)
        if args.verbose:
            for p in pages[: len(removed) + 1]:
                mark = "DROP" if p["page_number"] in removed_set else "KEEP"
                snippet = norm(p.get("text"))[:110]
                print(f"      {mark} p{p['page_number']:<3} {len(norm(p.get('text'))):>5} | {snippet}")
    print(f"\npages removed: {total_removed}")
    if not report:
        return
    if args.dry_run:
        return

    summaries = []
    for slug, pages, removed, kept in report:
        book = load_book(slug)
        bdir = out_dir / "books" / slug
        bdir.mkdir(parents=True, exist_ok=True)
        with (bdir / f"{slug}.json").open("w", encoding="utf-8", newline="\n") as f:
            json.dump(build_book_json(book, kept, removed), f, ensure_ascii=False, indent=2)
            f.write("\n")
        with (bdir / "full_text.txt").open("w", encoding="utf-8", newline="\n") as f:
            f.write(build_full_text(book, kept, removed))
        summaries.append(
            {
                "slug": slug,
                "title_urdu": book.get("title_urdu"),
                "title_english": book.get("title_english"),
                "language": book.get("language"),
                "page_count": len(kept),
                "source_page_count": book.get("page_count") or len(kept) + len(removed),
                "removed_page_numbers": removed,
                "text_char_count": sum(len(p.get("text") or "") for p in kept),
                "json": f"books/{slug}/{slug}.json",
                "text": f"books/{slug}/full_text.txt",
            }
        )

    index = {
        "schema_version": "2.0-text-only",
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "book_count": len(summaries),
        "books": summaries,
    }
    with (out_dir / "index.json").open("w", encoding="utf-8", newline="\n") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"\nwritten: {len(report)} books -> {out_dir}")


if __name__ == "__main__":
    main()
