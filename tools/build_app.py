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

    app_data_path = os.path.join(ROOT, "app_data.js")
    with open(app_data_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("window.__APP_DATA__ = " + payload + ";\n")
        fh.write("if (typeof window.__appDataReady === 'function') { window.__appDataReady(); }\n")
        fh.write("else { window.__appDataLoaded = true; }\n")
    app_data_bytes = os.path.getsize(app_data_path)

    html = html[: m.start()] + html[m.end() :]
    html = apply_boot_architecture(html, app_data_bytes)

    with open(OUT_INDEX, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html)

    print(
        f"Built index.html: {os.path.getsize(OUT_INDEX)/1024:.1f} KB + app_data.js: {app_data_bytes/1024:.1f} KB "
        f"({n_books} vols, {n_pages_s} pages, {n_toc_s} TOC, {chars_m} chars, "
        f"{len(app_data['covers'])} covers, {sum(len(v) for v in app_data['samples'].values())} samples)"
    )


BOOT_SCRIPT_HEAD = (
    "  <script>(function(){var r=document.documentElement;"
    "try{var l=JSON.parse(localStorage.getItem('khutbaat_faqeer_uiLang')||'\"ur\"');"
    "r.lang=l==='en'?'en':'ur';r.dir=l==='en'?'ltr':'rtl';"
    "var t=JSON.parse(localStorage.getItem('khutbaat_faqeer_theme')||'\"light\"');"
    "if(t==='auto')t=window.matchMedia&&window.matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light';"
    "r.setAttribute('data-theme',t==='dark'?'dark':'light');}catch(e){}"
    "setTimeout(function(){r.classList.add('booted');},20000);})();</script>"
)

SPLASH_CSS = """  <style>
    #bootSplash{position:fixed;inset:0;z-index:9999;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#0b4f4b;color:#ffffff;font-family:'Inter',-apple-system,'Segoe UI',Roboto,'Noto Naskh Arabic',Tahoma,sans-serif;opacity:1;transition:opacity .4s ease}
    html.booted #bootSplash{opacity:0;pointer-events:none}
    #bootSplash .bs-logo{width:64px;height:64px;border-radius:18px;background:rgba(255,255,255,.14);display:flex;align-items:center;justify-content:center;margin-bottom:18px}
    #bootSplash .bs-logo svg{width:34px;height:34px}
    #bootSplash .bs-title{font-size:1.2rem;font-weight:700;line-height:1.8;text-align:center;max-width:min(560px,88vw)}
    #bootSplash .bs-sub{font-size:.8rem;opacity:.8;margin-top:8px;text-align:center;padding:0 24px}
    #bootSplash .bs-spin{width:34px;height:34px;margin-top:24px;border-radius:50%;border:3px solid rgba(255,255,255,.25);border-top-color:#5eead4;animation:bs-rotate 1s linear infinite}
    @keyframes bs-rotate{to{transform:rotate(360deg)}}
    html.data-error #bootSplash .bs-spin{display:none}
    html.data-error #bootSplash .bs-sub::after{content:" \u26a0 Internet connection check karein / Check your internet connection and reload";display:block;margin-top:10px;color:#fecaca;font-weight:600}
    #bootSplash .bs-bar{width:min(260px,72vw);height:4px;border-radius:999px;background:rgba(255,255,255,.18);overflow:hidden;margin-top:26px;position:relative}
    #bootSplash .bs-fill{height:100%;width:0%;border-radius:999px;background:#5eead4;transition:width .15s linear}
    #bootSplash .bs-fill.bs-ind{width:36%;animation:bs-slide 1.1s ease-in-out infinite}
    @keyframes bs-slide{0%{transform:translateX(-110%)}100%{transform:translateX(330%)}}
    #bootSplash .bs-stats{font-size:.72rem;opacity:.85;margin-top:10px;font-variant-numeric:tabular-nums;letter-spacing:.2px;min-height:1em}
    #gprogTop{position:fixed;top:0;left:0;right:0;height:3px;z-index:80;pointer-events:none;opacity:0;transition:opacity .2s ease}
    #gprogTop.on{opacity:1}
    #gprogTop .gprog-track{height:100%;overflow:hidden;position:relative}
    #gprogTop .gprog-bar{height:100%;width:0%;background:var(--accent,#0f766e);border-radius:0 2px 2px 0;transition:width .2s linear}
    #gprogTop.ind .gprog-bar{width:34%;animation:bs-slide 1.05s ease-in-out infinite}
    #gprogChip{position:fixed;bottom:calc(84px + env(safe-area-inset-bottom));left:50%;transform:translateX(-50%);z-index:80;display:flex;align-items:center;gap:10px;padding:9px 14px;border-radius:999px;background:var(--bg-surface,#ffffff);border:1px solid var(--border-subtle,#e2e8f0);box-shadow:var(--shadow-md,0 6px 18px rgba(15,23,42,.08));opacity:0;pointer-events:none;transition:opacity .2s ease;max-width:calc(100vw - 24px)}
    #gprogChip.on{opacity:1}
    #gprogChip .gp-label{font-size:11px;font-weight:600;color:var(--text-secondary,#475569);max-width:38vw;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
    #gprogChip .gp-barwrap{width:120px;height:4px;border-radius:999px;background:var(--bg-elevated,#f1f5f9);overflow:hidden;flex-shrink:0;position:relative}
    #gprogChip .gp-bar{display:block;height:100%;width:0%;background:var(--accent,#0f766e);border-radius:999px;transition:width .2s linear}
    #gprogChip .gp-bar.gp-ind{width:34%;animation:bs-slide 1.05s ease-in-out infinite}
    #gprogChip .gp-pct{font-size:11px;font-weight:700;color:var(--accent,#0f766e);min-width:30px;text-align:center;font-variant-numeric:tabular-nums}
    #gprogChip .gp-meta{font-size:10px;color:var(--text-muted,#526074);font-variant-numeric:tabular-nums;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:44vw}
  </style>"""

SPLASH_MARKUP = """<body>
  <div id="bootSplash" role="status" aria-live="polite">
    <div class="bs-logo">
      <svg fill="none" stroke="#ffffff" stroke-width="1.8" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M12 6.042A8.967 8.967 0 006 3.75c-1.052 0-2.062.18-3 .512v14.25A8.987 8.987 0 016 18c2.305 0 4.408.867 6 2.292m0-14.25a8.966 8.966 0 016-2.292c1.052 0 2.062.18 3 .512v14.25A8.987 8.987 0 0018 18a8.967 8.967 0 00-6 2.292m0-14.25v14.25"/></svg>
    </div>
    <div class="bs-title">""" + TITLE_UR + """</div>
    <div class="bs-sub"><span>\u0644\u0648\u0688 \u06c1\u0648 \u0631\u06c1\u0627 \u06c1\u06d2\u2026</span> \u00b7 <span dir="ltr">Loading library\u2026</span></div>
    <div class="bs-bar"><div id="bsBarFill" class="bs-fill"></div></div>
    <div id="bsStats" class="bs-stats"></div>
    <div class="bs-spin"></div>
  </div>
  <div id="gprogTop" aria-hidden="true"><div class="gprog-track"><div id="gprogTopBar" class="gprog-bar"></div></div></div>
  <div id="gprogChip" aria-hidden="true"><span id="gprogLabel" class="gp-label" dir="auto"></span><span class="gp-barwrap"><span id="gprogChipBar" class="gp-bar"></span></span><span id="gprogPct" class="gp-pct"></span><span id="gprogMeta" class="gp-meta"></span></div>
"""


def data_loader_script(app_data_bytes):
    return (
        "  <script>\n"
        "    (function () {\n"
        "      var TOTAL = " + str(app_data_bytes) + ";\n"
        "      var st = { phase: 'download', received: 0, total: TOTAL, startTs: Date.now() };\n"
        "      window.__appDataProgress = st;\n"
        "      var timer = setInterval(tick, 140);\n"
        "      function tick() {\n"
        "        if (st.phase === 'done' || st.phase === 'error') { clearInterval(timer); return; }\n"
        "        var bar = document.getElementById('bsBarFill');\n"
        "        if (!bar) return;\n"
        "        var stats = document.getElementById('bsStats');\n"
        "        if (st.phase === 'prepare') {\n"
        "          bar.classList.add('bs-ind');\n"
        "          bar.style.width = '';\n"
        "          if (stats) stats.textContent = '';\n"
        "          return;\n"
        "        }\n"
        "        if (st.total > 0 && st.received > 0) {\n"
        "          var pct = Math.min(99, Math.round(st.received * 100 / st.total));\n"
        "          bar.style.width = pct + '%';\n"
        "          if (stats) {\n"
        "            var secs = (Date.now() - st.startTs) / 1000;\n"
        "            var rate = secs > 0.5 ? st.received / secs : 0;\n"
        "            var eta = rate > 2048 ? Math.max(1, Math.round((st.total - st.received) / rate)) : 0;\n"
        "            stats.textContent = pct + '% \u2022 ' + mb(st.received) + ' / ' + mb(st.total) + (eta ? ' \u2022 ~' + eta + 's' : '');\n"
        "          }\n"
        "        }\n"
        "      }\n"
        "      function mb(b) { return (b / 1048576).toFixed(1) + ' MB'; }\n"
        "      function fallbackScript() {\n"
        "        var s = document.createElement('script');\n"
        "        s.src = './app_data.js';\n"
        "        s.onerror = function () { st.phase = 'error'; document.documentElement.classList.add('data-error'); };\n"
        "        document.head.appendChild(s);\n"
        "      }\n"
        "      function runPayload(code) {\n"
        "        st.phase = 'prepare';\n"
        "        try { (new Function(code))(); }\n"
        "        catch (e) { fallbackScript(); }\n"
        "      }\n"
        "      if (!window.fetch || !window.TextDecoder) { fallbackScript(); return; }\n"
        "      fetch('./app_data.js', { cache: 'default' }).then(function (res) {\n"
        "        if (!res.ok) throw new Error('HTTP ' + res.status);\n"
        "        var total = parseInt(res.headers.get('Content-Length') || '0', 10);\n"
        "        if (res.headers.get('Content-Encoding')) total = TOTAL;\n"
        "        if (!total) total = TOTAL;\n"
        "        st.total = total;\n"
        "        if (!res.body || !res.body.getReader) {\n"
        "          return res.text().then(function (t) { st.received = st.total; return t; });\n"
        "        }\n"
        "        var reader = res.body.getReader();\n"
        "        var chunks = [];\n"
        "        var received = 0;\n"
        "        function pump() {\n"
        "          return reader.read().then(function (r) {\n"
        "            if (r.done) {\n"
        "              var all = new Uint8Array(received);\n"
        "              var off = 0;\n"
        "              chunks.forEach(function (c) { all.set(c, off); off += c.length; });\n"
        "              return new TextDecoder('utf-8').decode(all);\n"
        "            }\n"
        "            chunks.push(r.value);\n"
        "            received += r.value.length;\n"
        "            st.received = received;\n"
        "            return pump();\n"
        "          });\n"
        "        }\n"
        "        return pump();\n"
        "      }).then(runPayload).catch(function () { fallbackScript(); });\n"
        "    })();\n"
        "  </script>\n"
    )


def apply_boot_architecture(html, app_data_bytes):
    skipped = []

    def swap(old, new, label, required=False):
        nonlocal html
        if html.count(old) == 1:
            html = html.replace(old, new, 1)
        else:
            if required:
                raise SystemExit("boot architecture anchor missing: " + label)
            skipped.append(label)

    boot_line_idx = None
    style_line_idx = None
    lines = html.split("\n")
    for i, ln in enumerate(lines):
        if "data-ui-boot','1'" in ln and boot_line_idx is None:
            boot_line_idx = i
        if 'data-ui-boot="1"' in ln and style_line_idx is None:
            style_line_idx = i
    if boot_line_idx is not None and style_line_idx is not None:
        lines[boot_line_idx] = BOOT_SCRIPT_HEAD
        lines[style_line_idx] = SPLASH_CSS
        html = "\n".join(lines)
    else:
        skipped.append("head-boot-lines")

    swap("\n<body>\n", "\n" + SPLASH_MARKUP, "splash-markup", required=True)
    swap(
        '  <link rel="stylesheet" href="./fonts/fonts.css" />\n',
        '  <link rel="stylesheet" href="./fonts/fonts.css" />\n' + data_loader_script(app_data_bytes),
        "data-loader",
        required=True,
    )
    swap(
        "    (function () {\n      'use strict';\n",
        "    (function () {\n"
        "      'use strict';\n"
        "      function bootApp() {\n"
        "        if (window.__appBooted) return;\n"
        "        if (!window.__APP_DATA__) return;\n"
        "        window.__appBooted = true;\n"
        "        const APP_DATA = window.__APP_DATA__;\n",
        "bootApp-wrap",
        required=True,
    )
    tail_old = "\n    })();\n    })();\n  </script>\n"
    tail_new = (
        "\n    })();\n"
        "    }\n"
        "    function tryBoot() {\n"
        "      if (window.__APP_DATA__ && !window.__appBooted && document.getElementById('statBooks')) bootApp();\n"
        "    }\n"
        "    tryBoot();\n"
        "    window.__appDataReady = tryBoot;\n"
        "    document.addEventListener('DOMContentLoaded', tryBoot);\n"
        "    })();\n"
        "  </script>\n"
    )
    swap(tail_old, tail_new, "boot-tail", required=True)
    swap(
        "      scheduleAutoDownloadDefaultBook();\n",
        "      scheduleAutoDownloadDefaultBook();\n"
        "      (function () {\n"
        "        const splash = document.getElementById('bootSplash');\n"
        "        if (!splash) return;\n"
        "        const finishBoot = () => {\n"
        "          document.documentElement.classList.add('booted');\n"
        "          setTimeout(() => { if (splash.parentNode) splash.parentNode.removeChild(splash); }, 500);\n"
        "        };\n"
        "        if (window.requestAnimationFrame) window.requestAnimationFrame(() => window.requestAnimationFrame(finishBoot));\n"
        "        else setTimeout(finishBoot, 60);\n"
        "      })();\n",
        "splash-dismiss",
    )
    if skipped:
        print("[boot-architecture] skipped (not in template): " + ", ".join(skipped))
    return html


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
