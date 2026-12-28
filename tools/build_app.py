import base64
import datetime
import io
import json
import os
import re
import time
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAK = os.path.join(ROOT, "maktaba")
MUFTI_INDEX = r"C:\phpserver\www\muftiSB\index.html"
OUT_INDEX = os.path.join(ROOT, "index.html")

BOOK_FIELDS = [
    "slug", "title_urdu", "title_english", "title_arabic", "title_roman_urdu",
    "subtitle_urdu", "subtitle_english", "author_urdu", "author_english",
    "publisher", "language", "direction", "category", "description_urdu",
    "description_english", "page_count", "page_offset", "toc_count",
    "text_source", "text_pages_count", "text_char_count", "total_webp_mb",
    "cover_image", "archive", "archive_bytes", "archive_sha256", "source_url",
]

PAGES_URL = "https://yasinullah.github.io/PeerZulfiqarSB/"
REPO_URL = "https://github.com/yasinULLAH/PeerZulfiqarSB"
DATA_URL = "https://yasinullah.github.io/PeerZulfiqarSB/maktaba"

AUTHOR_UR = "حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ"
AUTHOR_EN = "Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)"
AUTHOR_AR = "حضرة مولانا بير ذو الفقار أحمد النقشبندي رحمه الله تعالى"

TITLE_UR = "مکتبہ خطباتِ فقیر — حضرت مولانا پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ"
TITLE_EN = "Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh)"
TITLE_AR = "مكتبة خطبات فقير — حضرة مولانا بير ذو الفقار أحمد النقشبندي رحمه الله تعالى"


def read_json(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def make_cover_data_uri(path):
    with Image.open(path) as im:
        im.load()
        if im.mode not in ("RGB", "RGBA"):
            im = im.convert("RGB")
        w, h = im.size
        if w > 180:
            nh = max(1, round(h * 180 / float(w)))
            im = im.resize((180, nh), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "WEBP", quality=52, method=6)
        return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def pick_samples(book_data, count=5):
    pages = book_data.get("pages") or []
    candidates = [p for p in pages if len((p.get("text") or "").strip()) >= 250]
    if not candidates:
        candidates = [p for p in pages if (p.get("text") or "").strip()]
    if not candidates:
        return []
    step = max(1, len(candidates) // count)
    picked = candidates[::step][:count]
    return [
        {
            "page": p["page_number"],
            "printed_page": p.get("printed_page"),
            "text": (p.get("text") or "").strip()[:1400],
        }
        for p in picked
    ]


def build_app_data():
    catalog = read_json(os.path.join(MAK, "catalog.json"))
    toc_index = read_json(os.path.join(MAK, "toc_index.json"))

    books = []
    covers = {}
    samples = {}

    for entry in catalog["books"]:
        slug = entry["slug"]
        b = {k: entry.get(k) for k in BOOK_FIELDS}
        books.append(b)
        cover_path = os.path.join(MAK, "books", slug, "cover.webp")
        if os.path.isfile(cover_path):
            covers[slug] = make_cover_data_uri(cover_path)
        book_path = os.path.join(MAK, "books", slug, "book.json")
        if os.path.isfile(book_path):
            samples[slug] = pick_samples(read_json(book_path), 5)

    toc_tuples = [
        [
            e["book_slug"],
            e["toc_id"],
            int(e.get("level") or 1),
            e.get("type") or "khutbah",
            e.get("printed_page"),
            e.get("pdf_page"),
            e.get("title_urdu") or "",
            e.get("title_english") or "",
            e.get("title_arabic") or "",
            e.get("title_roman_urdu") or "",
        ]
        for e in toc_index.get("entries", [])
    ]

    meta = {
        "title_urdu": TITLE_UR,
        "title_english": TITLE_EN,
        "title_arabic": TITLE_AR,
        "generated_at": catalog.get("generated_at"),
        "total_books": catalog.get("total_books"),
        "total_pages": catalog.get("total_pages"),
        "total_text_pages": catalog.get("total_text_pages"),
        "total_text_chars": catalog.get("total_text_chars"),
        "total_toc_entries": catalog.get("total_toc_entries"),
        "total_webp_mb": catalog.get("total_webp_mb"),
        "total_archive_mb": catalog.get("total_archive_mb") or 0,
        "default_book_slug": catalog.get("default_book_slug") or (books[0]["slug"] if books else None),
        "source_collection_url": catalog.get("source_collection_url"),
        "schema_version": catalog.get("schema_version"),
        "toc_languages": catalog.get("toc_languages") or ["ur", "en", "ar", "ru"],
    }

    syn_path = os.path.join(MAK, "search_synonyms.json")
    synonyms = read_json(syn_path) if os.path.isfile(syn_path) else []

    ext_path = os.path.join(MAK, "extra_toc_index.json")
    ext_entries = read_json(ext_path).get("entries", []) if os.path.isfile(ext_path) else []
    extra_toc_tuples = [
        [
            e["book_slug"],
            e["toc_id"],
            int(e.get("level") or 2),
            e.get("type") or "khutbah_index",
            e.get("printed_page"),
            e.get("pdf_page"),
            e.get("title_urdu") or "",
            "",
            "",
            "",
        ]
        for e in ext_entries
    ]

    return {
        "meta": meta,
        "books": books,
        "covers": covers,
        "toc": toc_tuples,
        "extra_toc": extra_toc_tuples,
        "synonyms": synonyms,
        "samples": samples,
    }, catalog


def build_index_html(app_data, catalog):
    with open(MUFTI_INDEX, "r", encoding="utf-8") as fh:
        html = fh.read()

    n_books = catalog["total_books"]
    n_pages = catalog["total_pages"]
    n_pages_s = f"{n_pages:,}"
    n_toc = catalog["total_toc_entries"]
    n_toc_s = f"{n_toc:,}"
    chars_m = f"{catalog['total_text_chars'] / 1_000_000:.2f}M"

    replacements = [
        (
            "Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib (Rahmatullahi Alayh)",
            TITLE_EN,
        ),
        (
            "مکتبہ حضرت مفتی سید مختار الدین شاہ صاحب رحمۃ اللہ علیہ",
            TITLE_UR,
        ),
        (
            "Hazrat Mufti Syed Mukhtaruddin Shah Sahib (Rahmatullahi Alayh)",
            AUTHOR_EN,
        ),
        (
            "حضرت مفتی سید مختار الدین شاہ صاحب رحمۃ اللہ علیہ",
            AUTHOR_UR,
        ),
        (
            "مفتی سید مختار الدین شاہ صاحب رحمۃ اللہ علیہ",
            AUTHOR_UR,
        ),
        (
            "Mufti Syed Mukhtaruddin Shah (Rahmatullahi Alayh)",
            AUTHOR_EN,
        ),
        (
            "فضيلة المفتي السيد مختار الدين شاه",
            AUTHOR_AR,
        ),
        ("https://yasinullah.github.io/muftiSB/maktaba", DATA_URL),
        ("https://yasinullah.github.io/muftiSB/", PAGES_URL),
        ("https://github.com/yasinULLAH/muftiSB", REPO_URL),
        ("Maktaba Mufti", "Khutbaat-e-Faqeer"),
        ("Mukhtaruddin Shah (RA)", "Peer Zulfiqar Ahmad (RA)"),
        ("Mukhtaruddin Shah", "Peer Zulfiqar Ahmad"),
        ("مکتبہ مفتی", "خطباتِ فقیر"),
        ("مختار الدین شاہ رحمۃ اللہ علیہ", "پیر ذوالفقار احمد نقشبندی رحمۃ اللہ علیہ"),
        ("maktaba-mufti-mukhtaruddin", "maktaba-khutbaat-faqeer"),
        ("window.localStorage.getItem('maktaba_' + key)", "window.localStorage.getItem('khutbaat_faqeer_' + key)"),
        ("window.localStorage.setItem('maktaba_' + key, JSON.stringify(val))", "window.localStorage.setItem('khutbaat_faqeer_' + key, JSON.stringify(val))"),
        ("const IDB_NAME = 'maktaba_offline_v1';", "const IDB_NAME = 'khutbaat_faqeer_offline_v1';"),
        ("localStorage.setItem('maktaba_default_offline_slug', slug);", "localStorage.setItem('khutbaat_faqeer_default_offline_slug', slug);"),
        ("maktaba_backup_${day}.json", "khutbaat_faqeer_backup_${day}.json"),
        ("19 verified Islamic books", f"{n_books} verified volumes"),
        ("19 verified books", f"{n_books} verified volumes"),
        ("all 19 books", f"all {n_books} volumes"),
        ("تمام 19 کتابیں", f"تمام {n_books} جلدیں"),
        ("تمام 19 کتابوں", f"تمام {n_books} جلدوں"),
        ('id="statBooks" class="text-base sm:text-lg font-bold ink-primary">19<', f'id="statBooks" class="text-base sm:text-lg font-bold ink-primary">{n_books}<'),
        ("3,627", n_pages_s),
        ("1,077", n_toc_s),
        ("6.16M+", f"{chars_m}+"),
        ("6.16M", chars_m),
    ]

    for old, new in replacements:
        html = html.replace(old, new)

    old_topics = """      const QUICK_TOPICS = [
        { label: 'Tawhid / توحید', q: 'tawhid' },
        { label: 'Talaq / طلاق', q: 'talaq' },
        { label: 'Nikah / نکاح', q: 'nikah' },
        { label: 'Zikr / ذکر اللہ', q: 'zikr' },
        { label: 'Hajj / حج', q: 'hajj' },
        { label: 'Akhlaq / اخلاق', q: 'akhlaq' },
        { label: 'Shirk / شرک', q: 'shirk' },
        { label: 'Dua / دعا', q: 'dua' }
      ];"""

    new_topics = """      const QUICK_TOPICS = [
        { label: 'Zikr / ذکر', q: 'zikr' },
        { label: 'Mohabbat / محبت', q: 'mohabbat' },
        { label: 'Tawbah / توبہ', q: 'tawbah' },
        { label: 'Namaz / نماز', q: 'namaz' },
        { label: 'Akhlaq / اخلاق', q: 'akhlaq' },
        { label: 'Sunnat / سنت', q: 'sunnat' },
        { label: 'Quran / قرآن', q: 'quran' },
        { label: 'Dua / دعا', q: 'dua' }
      ];"""

    html = html.replace(old_topics, new_topics)

    old_toc_index = """      const tocEntries = APP_DATA.toc.map(row => {
        const [slug, id, level, type, printed, pdf, ur, en, ar, ru] = row;
        const entry = {
          slug, id, level, type, printed, pdf, ur, en, ar, ru,
          nUr: normText(ur),
          nEn: normText(en),
          nAr: normText(ar),
          nRu: normText(ru),
          nAll: normText(ur + ' ' + en + ' ' + ar + ' ' + ru)
        };
        if (tocByBook[slug]) tocByBook[slug].push(entry);
        return entry;
      });"""

    new_toc_index = """      const tocEntries = APP_DATA.toc.map(row => {
        const [slug, id, level, type, printed, pdf, ur, en, ar, ru] = row;
        const entry = {
          slug, id, level, type, printed, pdf, ur, en, ar, ru,
          nUr: normText(ur),
          nEn: normText(en),
          nAr: normText(ar),
          nRu: normText(ru),
          nAll: normText(ur + ' ' + en + ' ' + ar + ' ' + ru)
        };
        if (tocByBook[slug]) tocByBook[slug].push(entry);
        return entry;
      });
      const searchEntries = tocEntries.slice();
      (APP_DATA.extra_toc || []).forEach(row => {
        const [slug, id, level, type, printed, pdf, ur, en, ar, ru] = row;
        searchEntries.push({
          slug, id, level, type, printed, pdf, ur, en, ar, ru, extra: true,
          nUr: normText(ur),
          nEn: '',
          nAr: '',
          nRu: '',
          nAll: normText(ur)
        });
      });
      const synonymMap = new Map();
      (APP_DATA.synonyms || []).forEach(group => {
        const normGroup = group.map(w => normText(w)).filter(Boolean);
        normGroup.forEach(tok => {
          if (!synonymMap.has(tok)) synonymMap.set(tok, new Set());
          const set = synonymMap.get(tok);
          normGroup.forEach(alt => { if (alt !== tok) set.add(alt); });
        });
      });
      function expandTokens(tokens) {
        return tokens.map(tok => {
          const alts = synonymMap.get(tok);
          return alts ? [tok, ...alts] : [tok];
        });
      }"""

    if old_toc_index in html:
        html = html.replace(old_toc_index, new_toc_index, 1)

    old_search_loop = """        const scored = [];
        for (const t of tocEntries) {
          if (state.searchBook !== 'all' && t.slug !== state.searchBook) continue;
          if (!tokens.length) { scored.push({ t, score: 1 }); continue; }
          const field = state.searchLang === 'ur' ? t.nUr
            : state.searchLang === 'en' ? t.nEn
            : state.searchLang === 'ar' ? t.nAr
            : state.searchLang === 'ru' ? t.nRu
            : t.nAll;
          if (tokens.every(tok => field.includes(tok))) {
            let score = 10;
            if (field.includes(qNorm)) score += 20;
            if (field.startsWith(qNorm)) score += 15;
            if (t.level === 1) score += 3;
            scored.push({ t, score });
          }
        }
        if (tokens.length) scored.sort((a, b) => b.score - a.score);
        const matches = scored.map(x => x.t);"""

    new_search_loop = """        const expandedGroups = expandTokens(tokens);
        const scored = [];
        for (const t of searchEntries) {
          if (state.searchBook !== 'all' && t.slug !== state.searchBook) continue;
          if (!tokens.length) { if (!t.extra) scored.push({ t, score: 1 }); continue; }
          const field = state.searchLang === 'ur' ? t.nUr
            : state.searchLang === 'en' ? t.nEn
            : state.searchLang === 'ar' ? t.nAr
            : state.searchLang === 'ru' ? t.nRu
            : t.nAll;
          if (!field) continue;
          if (tokens.every(tok => field.includes(tok))) {
            let score = t.extra ? 24 : 30;
            if (field.includes(qNorm)) score += 40;
            if (field.startsWith(qNorm)) score += 30;
            if (t.level === 1) score += 4;
            scored.push({ t, score });
          } else if (expandedGroups.some(g => g.length > 1) && expandedGroups.every(g => g.some(alt => field.includes(alt)))) {
            let score = t.extra ? 6 : 10;
            if (t.level === 1) score += 2;
            scored.push({ t, score });
          }
        }
        if (tokens.length) scored.sort((a, b) => b.score - a.score);
        const matches = scored.map(x => x.t);"""

    if old_search_loop in html:
        html = html.replace(old_search_loop, new_search_loop, 1)

    old_ft_match = "if (tokens.every(tok => n.includes(tok))) {"
    new_ft_match = "if (expandedGroups.every(g => g.some(alt => n.includes(alt)))) {"
    if old_ft_match in html:
        html = html.replace(old_ft_match, new_ft_match, 1)

    m = re.search(r"    const APP_DATA = (\{.*\});\n", html)
    if not m:
        raise SystemExit("APP_DATA anchor not found in template index.html")

    payload = json.dumps(app_data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = html[: m.start()] + "    const APP_DATA = " + payload + ";\n" + html[m.end() :]

    with open(OUT_INDEX, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html)

    print(
        f"Built index.html: {os.path.getsize(OUT_INDEX)/1024:.1f} KB "
        f"({n_books} vols, {n_pages_s} pages, {n_toc_s} TOC, {chars_m} chars, "
        f"{len(app_data['covers'])} covers, {sum(len(v) for v in app_data['samples'].values())} samples)"
    )


def update_pwa_and_configs(catalog):
    n_books = catalog["total_books"]
    n_pages_s = f"{catalog['total_pages']:,}"
    n_toc_s = f"{catalog['total_toc_entries']:,}"
    chars_m = f"{catalog['total_text_chars'] / 1_000_000:.2f}M"

    manifest = {
        "id": "./",
        "name": "Maktaba Khutbaat-e-Faqeer — Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi",
        "short_name": "Khutbaat-e-Faqeer",
        "description": f"Digital Islamic library of Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (Rahmatullahi Alayh): {n_books} volumes, {n_pages_s} pages, {chars_m}+ Unicode characters, {n_toc_s} 4-language TOC entries, compact WebP scans, full-text search and backup.",
        "start_url": "./index.html",
        "scope": "./",
        "display": "standalone",
        "display_override": ["standalone", "minimal-ui"],
        "orientation": "any",
        "background_color": "#0b4f4b",
        "theme_color": "#0f766e",
        "lang": "en",
        "dir": "auto",
        "prefer_related_applications": False,
        "icons": [
            {"src": f"icon-{s}.png", "sizes": f"{s}x{s}", "type": "image/png", "purpose": "any"}
            for s in (72, 96, 128, 144, 152, 192, 384, 512)
        ] + [
            {"src": f"icon-maskable-{s}.png", "sizes": f"{s}x{s}", "type": "image/png", "purpose": "maskable"}
            for s in (192, 512)
        ],
    }
    with open(os.path.join(ROOT, "manifest.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    version_data = {
        "version": int(time.time()),
        "built_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    with open(os.path.join(ROOT, "version.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(version_data, fh, indent=2)
        fh.write("\n")

    sw_path = os.path.join(ROOT, "sw.js")
    if os.path.isfile(sw_path):
        sw = open(sw_path, encoding="utf-8").read()
        sw = sw.replace("muftiSB", "PeerZulfiqarSB").replace("maktaba-pwa", "khutbaat-faqeer-pwa")
        with open(sw_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(sw)

    offline_path = os.path.join(ROOT, "offline.html")
    if os.path.isfile(offline_path):
        off = open(offline_path, encoding="utf-8").read()
        off = off.replace("Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib (Rahmatullahi Alayh)", TITLE_EN)
        if "Maktaba Khutbaat-e-Faqeer" not in off:
            off = off.replace("Maktaba", "Maktaba Khutbaat-e-Faqeer")
        with open(offline_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(off)

    gradle_path = os.path.join(ROOT, "android", "app", "build.gradle")
    if os.path.isfile(gradle_path):
        g = open(gradle_path, encoding="utf-8").read()
        g = g.replace("com.yasinullah.maktaba", "com.yasinullah.khutbaatfaqeer")
        g = g.replace('appLabel: "Maktaba"', 'appLabel: "Khutbaat-e-Faqeer"')
        g = g.replace('appLabel: "Maktaba Live"', 'appLabel: "Khutbaat-e-Faqeer Live"')
        g = g.replace("https://yasinullah.github.io/muftiSB/", PAGES_URL)
        with open(gradle_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(g)

    tauri_path = os.path.join(ROOT, "src-tauri", "tauri.conf.json")
    if os.path.isfile(tauri_path):
        t = read_json(tauri_path)
        t["productName"] = "Khutbaat-e-Faqeer"
        t["identifier"] = "com.yasinullah.khutbaatfaqeer"
        if t.get("app", {}).get("windows"):
            t["app"]["windows"][0]["title"] = "Maktaba Khutbaat-e-Faqeer — Digital Islamic Library"
        with open(tauri_path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(t, fh, ensure_ascii=False, indent=2)
            fh.write("\n")

    wf_path = os.path.join(ROOT, ".github", "workflows", "release.yml")
    if os.path.isfile(wf_path):
        wf = open(wf_path, encoding="utf-8").read()
        wf = wf.replace("APP_NAME: Maktaba", "APP_NAME: Khutbaat-e-Faqeer")
        wf = wf.replace("https://yasinullah.github.io/muftiSB/", PAGES_URL)
        with open(wf_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(wf)


def main():
    app_data, catalog = build_app_data()
    build_index_html(app_data, catalog)
    update_pwa_and_configs(catalog)
    print("PWA, Android, Tauri, and GitHub workflow configs updated.")


if __name__ == "__main__":
    main()
