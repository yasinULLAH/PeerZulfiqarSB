import datetime
import hashlib
import json
import os
import sys
import time
import zipfile
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAK = os.path.join(ROOT, "maktaba")
BOOKS_DIR = os.path.join(MAK, "books")
DOWNLOADS_DIR = os.path.join(MAK, "downloads")

INK_THRESH = 235
MIN_SAVED_RATIO = 0.03
MAX_SAVED_RATIO = 0.65
PAD_RATIO = 0.018
PAD_MIN = 18
WEBP_QUALITY = 72


def find_safe_bbox(gray_arr):
    h, w = gray_arr.shape
    if h < 120 or w < 120:
        return None
    dark = gray_arr < INK_THRESH
    total_dark = int(dark.sum())
    if total_dark < 60:
        return None

    row_counts = dark.sum(axis=1)
    col_counts = dark.sum(axis=0)
    min_row_px = max(3, int(w * 0.002))
    min_col_px = max(3, int(h * 0.002))

    rows = np.where(row_counts >= min_row_px)[0]
    cols = np.where(col_counts >= min_col_px)[0]
    if len(rows) < 10 or len(cols) < 10:
        return None

    top = int(rows[0])
    bottom = int(rows[-1]) + 1
    left = int(cols[0])
    right = int(cols[-1]) + 1

    edge_band = max(4, int(min(h, w) * 0.01))
    if top < edge_band and row_counts[top:min(h, top + 6)].mean() < min_row_px * 2:
        inner_rows = np.where(row_counts[edge_band:] >= min_row_px)[0]
        if len(inner_rows):
            top = int(inner_rows[0]) + edge_band
    if bottom > h - edge_band and row_counts[max(0, bottom - 6):bottom].mean() < min_row_px * 2:
        inner_rows = np.where(row_counts[:h - edge_band] >= min_row_px)[0]
        if len(inner_rows):
            bottom = int(inner_rows[-1]) + 1

    pad = max(PAD_MIN, round(max(h, w) * PAD_RATIO))
    top = max(0, top - pad)
    left = max(0, left - pad)
    bottom = min(h, bottom + pad)
    right = min(w, right + pad)

    if right - left < 80 or bottom - top < 80:
        return None

    orig_area = float(w * h)
    new_area = float((right - left) * (bottom - top))
    saved_ratio = 1.0 - (new_area / orig_area)
    if saved_ratio < MIN_SAVED_RATIO or saved_ratio > MAX_SAVED_RATIO:
        return None
    return (left, top, right, bottom)


def process_one(args):
    slug, img_path = args
    try:
        before = os.path.getsize(img_path)
        with Image.open(img_path) as im:
            im.load()
            if im.mode not in ("RGB", "RGBA"):
                im = im.convert("RGB")
            orig_w, orig_h = im.size
            gray = np.array(im.convert("L"))
            bbox = find_safe_bbox(gray)
            if bbox is None:
                return (slug, img_path, before, before, orig_w, orig_h, False, None)
            cropped = im.crop(bbox)
            new_w, new_h = cropped.size
            tmp = img_path + ".tmp"
            cropped.save(
                tmp,
                "WEBP",
                quality=WEBP_QUALITY,
                method=6,
                smart_subsampling=True,
                use_sharp_yuv=True,
            )
            after = os.path.getsize(tmp)
            os.replace(tmp, img_path)
            return (slug, img_path, before, after, new_w, new_h, True, None)
    except Exception as exc:
        return (slug, img_path, 0, 0, 0, 0, False, str(exc))


def rebuild_book_zip(slug):
    book_dir = os.path.join(BOOKS_DIR, slug)
    out_path = os.path.join(DOWNLOADS_DIR, slug + ".zip")
    tmp_path = out_path + ".tmp"
    os.makedirs(DOWNLOADS_DIR, exist_ok=True)
    files = [(f"books/{slug}/book.json", os.path.join(book_dir, "book.json"), True)]
    ft = os.path.join(book_dir, "full_text.txt")
    if os.path.isfile(ft):
        files.append((f"books/{slug}/full_text.txt", ft, True))
    cov = os.path.join(book_dir, "cover.webp")
    if os.path.isfile(cov):
        files.append((f"books/{slug}/cover.webp", cov, False))
    pdir = os.path.join(book_dir, "pages")
    if os.path.isdir(pdir):
        for fn in sorted(os.listdir(pdir)):
            if fn.lower().endswith(".webp"):
                files.append((f"books/{slug}/pages/{fn}", os.path.join(pdir, fn), False))
    with zipfile.ZipFile(tmp_path, "w", allowZip64=True) as zf:
        for arcname, src, compress in files:
            zi = zipfile.ZipInfo.from_file(src, arcname)
            zi.compress_type = zipfile.ZIP_DEFLATED if compress else zipfile.ZIP_STORED
            with open(src, "rb") as fh:
                zf.writestr(zi, fh.read(), compress_type=zi.compress_type, compresslevel=9 if compress else None)
    os.replace(tmp_path, out_path)
    h = hashlib.sha256()
    with open(out_path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1048576), b""):
            h.update(chunk)
    return os.path.getsize(out_path), h.hexdigest()


def main():
    started = time.time()
    tasks = []
    slugs = sorted(d for d in os.listdir(BOOKS_DIR) if os.path.isdir(os.path.join(BOOKS_DIR, d)))
    for slug in slugs:
        pdir = os.path.join(BOOKS_DIR, slug, "pages")
        if not os.path.isdir(pdir):
            continue
        for fn in sorted(os.listdir(pdir)):
            if fn.lower().endswith(".webp"):
                tasks.append((slug, os.path.join(pdir, fn)))

    print(f"Scanning {len(tasks)} WebP pages across {len(slugs)} books...", flush=True)
    workers = min(8, max(2, os.cpu_count() or 2))
    cropped_by_slug = {}
    size_updates = {}
    total_before = 0
    total_after = 0
    cropped_count = 0
    fail_count = 0
    done = 0

    with ProcessPoolExecutor(max_workers=workers) as pool:
        futs = [pool.submit(process_one, t) for t in tasks]
        for fut in as_completed(futs):
            slug, img_path, before, after, w, h, changed, err = fut.result()
            done += 1
            if err:
                fail_count += 1
                print(f"ERROR {img_path}: {err}", flush=True)
            else:
                total_before += before
                total_after += after
                if changed:
                    cropped_count += 1
                    cropped_by_slug[slug] = cropped_by_slug.get(slug, 0) + 1
                    size_updates[(slug, os.path.basename(img_path))] = (w, h, after)
            if done % 500 == 0 or done == len(tasks):
                elapsed = time.time() - started
                pct = done / max(1, len(tasks)) * 100
                print(
                    f"[{done}/{len(tasks)} | {pct:.1f}%] cropped={cropped_count} fail={fail_count} "
                    f"{total_before/1048576:.1f} -> {total_after/1048576:.1f} MB ({elapsed:.0f}s)",
                    flush=True,
                )

    catalog_path = os.path.join(MAK, "catalog.json")
    catalog = json.load(open(catalog_path, encoding="utf-8"))
    total_webp = 0
    total_archive = 0
    archives = []
    touched_slugs = sorted(cropped_by_slug.keys())
    print(f"Updating book.json & offline ZIPs for {len(touched_slugs)} modified books...", flush=True)

    for entry in catalog["books"]:
        slug = entry["slug"]
        bpath = os.path.join(BOOKS_DIR, slug, "book.json")
        book = json.load(open(bpath, encoding="utf-8"))
        if slug in cropped_by_slug:
            webp_bytes = 0
            for p in book.get("pages", []):
                fn = os.path.basename(p.get("image") or f"page-{p['page_number']:04d}.webp")
                upd = size_updates.get((slug, fn))
                if upd:
                    p["width"], p["height"], p["size_bytes"] = upd
                webp_bytes += int(p.get("size_bytes") or 0)
            cov = os.path.join(BOOKS_DIR, slug, "cover.webp")
            if os.path.isfile(cov):
                webp_bytes += os.path.getsize(cov)
            book["total_webp_bytes"] = webp_bytes
            with open(bpath, "w", encoding="utf-8", newline="\n") as fh:
                json.dump(book, fh, ensure_ascii=False, indent=2)
                fh.write("\n")
            entry["total_webp_mb"] = round(webp_bytes / 1048576.0, 2)
            zsize, zsha = rebuild_book_zip(slug)
            entry["archive"] = f"downloads/{slug}.zip"
            entry["archive_bytes"] = zsize
            entry["archive_sha256"] = zsha
            print(f"  rebuilt {slug}.zip ({cropped_by_slug[slug]} pages cropped -> {zsize/1048576:.2f} MB)", flush=True)
        else:
            webp_bytes = int(book.get("total_webp_bytes") or round(entry.get("total_webp_mb", 0) * 1048576))
            zsize = int(entry.get("archive_bytes") or 0)
            zsha = entry.get("archive_sha256") or ""
        total_webp += webp_bytes
        total_archive += zsize
        archives.append({
            "slug": slug,
            "title_urdu": entry.get("title_urdu"),
            "title_english": entry.get("title_english"),
            "file": entry.get("archive"),
            "bytes": zsize,
            "sha256": zsha,
            "pages": entry.get("page_count"),
        })

    catalog["total_webp_mb"] = round(total_webp / 1048576.0, 2)
    catalog["total_archive_mb"] = round(total_archive / 1048576.0, 2)
    catalog["archives"] = archives
    catalog["generated_at"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with open(catalog_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(catalog, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    print(
        f"DONE in {time.time() - started:.0f}s | scanned={len(tasks)} cropped={cropped_count} "
        f"books_modified={len(touched_slugs)} fail={fail_count} | "
        f"webp={total_webp/1048576:.2f} MB archives={total_archive/1048576:.2f} MB",
        flush=True,
    )


if __name__ == "__main__":
    main()
