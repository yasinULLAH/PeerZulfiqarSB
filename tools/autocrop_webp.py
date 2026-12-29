import argparse
import datetime
import hashlib
import json
import os
import shutil
import time
import zipfile
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAK = os.path.join(ROOT, "maktaba")
BOOKS_DIR = os.path.join(MAK, "books")
DOWNLOADS_DIR = os.path.join(MAK, "downloads")

INK_THRESH = 178
MIN_SAVED_RATIO = 0.02
MAX_SAVED_RATIO = 0.68
PAD_RATIO = 0.005
PAD_MIN = 5
WEBP_QUALITY = 68
WATERMARK_CHROMA = 16
NEIGHBOR_MIN = 6


def despeckle_mask(dark):
    p = np.pad(dark.astype(np.uint8), 2, mode="constant")
    h, w = dark.shape
    acc = np.zeros((h, w), dtype=np.uint8)
    for dy in range(5):
        for dx in range(5):
            acc += p[dy:dy + h, dx:dx + w]
    return dark & (acc >= NEIGHBOR_MIN)


def find_content_span(counts, min_px, min_run=2, win=4):
    active = counts >= min_px
    idx = np.where(active)[0]
    if len(idx) == 0:
        return None
    n = len(counts)
    start = None
    for i in idx:
        hi = min(n, i + win)
        if active[i:hi].sum() >= min_run:
            start = int(i)
            break
    if start is None:
        return None
    end = None
    for i in idx[::-1]:
        lo = max(0, i - win + 1)
        if active[lo:i + 1].sum() >= min_run:
            end = int(i) + 1
            break
    if end is None or end <= start:
        return None
    return start, end


def strip_edge_bars(row_counts, w, h, top, bottom, min_row_px, clean_arr=None, wm_blue_arr=None):
    edge_zone = int(h * 0.14)
    gap_min = max(12, int(h * 0.018))
    while bottom - top > int(h * 0.4):
        zone_start = max(top, h - edge_zone)
        if bottom <= zone_start:
            break
        sub = row_counts[zone_start:bottom]
        ink_rows = np.where(sub >= min_row_px)[0]
        if len(ink_rows) == 0:
            break
        last_rel = int(ink_rows[-1])
        first_rel = last_rel
        while first_rel > 0 and sub[first_rel - 1] >= min_row_px:
            first_rel -= 1
        band_h = last_rel - first_rel + 1
        band_abs_start = zone_start + first_rel
        band_abs_end = zone_start + last_rel + 1
        band_mean = float(sub[first_rel:last_rel + 1].mean())
        is_thin_bar = band_h <= 22 and band_mean >= w * 0.12
        if not is_thin_bar and clean_arr is not None and band_h <= 30:
            cols_hit = np.where(clean_arr[band_abs_start:band_abs_end, :].sum(axis=0) > 0)[0]
            if len(cols_hit) >= 2:
                span_ratio = float(cols_hit[-1] - cols_hit[0] + 1) / float(w)
                if span_ratio >= 0.72 and band_mean >= w * 0.05:
                    is_thin_bar = True
        is_small_speck_band = band_h <= 12 and band_mean < max(min_row_px * 2.5, w * 0.025)
        has_watermark_color = False
        if wm_blue_arr is not None and band_h <= 38:
            wm_px = int(wm_blue_arr[band_abs_start:band_abs_end, :].sum())
            has_watermark_color = wm_px >= 60
        if not (is_thin_bar or is_small_speck_band or has_watermark_color):
            break
        prev_ink = np.where(row_counts[top:band_abs_start] >= min_row_px)[0]
        if len(prev_ink) == 0:
            break
        prev_end = top + int(prev_ink[-1]) + 1
        req_gap = 2 if has_watermark_color else gap_min
        if band_abs_start - prev_end < req_gap:
            break
        bottom = prev_end
    return top, bottom


def strip_side_shadows(col_counts, w, h, left, right, min_col_px):
    edge_zone = int(w * 0.12)
    gap_min = max(14, int(w * 0.018))
    while right - left > int(w * 0.55):
        zone_end = min(right, left + edge_zone)
        if left >= zone_end:
            break
        sub = col_counts[left:zone_end]
        ink_cols = np.where(sub >= min_col_px)[0]
        if len(ink_cols) == 0:
            break
        first_rel = int(ink_cols[0])
        last_rel = first_rel
        while last_rel + 1 < len(sub) and sub[last_rel + 1] >= min_col_px:
            last_rel += 1
        band_w = last_rel - first_rel + 1
        band_abs_end = left + last_rel + 1
        if band_w > 18:
            break
        next_ink = np.where(col_counts[band_abs_end:right] >= min_col_px)[0]
        if len(next_ink) == 0:
            break
        next_start = band_abs_end + int(next_ink[0])
        if next_start - band_abs_end < gap_min:
            break
        left = next_start
    while right - left > int(w * 0.55):
        zone_start = max(left, right - edge_zone)
        if right <= zone_start:
            break
        sub = col_counts[zone_start:right]
        ink_cols = np.where(sub >= min_col_px)[0]
        if len(ink_cols) == 0:
            break
        last_rel = int(ink_cols[-1])
        first_rel = last_rel
        while first_rel > 0 and sub[first_rel - 1] >= min_col_px:
            first_rel -= 1
        band_w = last_rel - first_rel + 1
        band_abs_start = zone_start + first_rel
        if band_w > 18:
            break
        prev_ink = np.where(col_counts[left:band_abs_start] >= min_col_px)[0]
        if len(prev_ink) == 0:
            break
        prev_end = left + int(prev_ink[-1]) + 1
        if band_abs_start - prev_end < gap_min:
            break
        right = prev_end
    return left, right


def find_safe_bbox(rgb_arr):
    h, w, _ = rgb_arr.shape
    if h < 120 or w < 120:
        return None

    r = rgb_arr[:, :, 0].astype(np.int32)
    g = rgb_arr[:, :, 1].astype(np.int32)
    b = rgb_arr[:, :, 2].astype(np.int32)
    gray = (r * 77 + g * 150 + b * 29) >> 8
    chroma = np.maximum(np.maximum(r, g), b) - np.minimum(np.minimum(r, g), b)

    dark = gray < INK_THRESH
    wm_blue = (chroma > 24) & ((b - r) > 14)
    bot_cut = int(h * 0.86)
    dark[bot_cut:, :] &= ~wm_blue[bot_cut:, :]

    if int(dark.sum()) < 80:
        return None

    clean = despeckle_mask(dark)
    if int(clean.sum()) < 80:
        clean = dark

    row_counts = clean.sum(axis=1)
    col_counts = clean.sum(axis=0)

    min_row_px = max(6, int(w * 0.006))
    min_col_px = max(12, int(h * 0.012))

    rspan = find_content_span(row_counts, min_row_px)
    cspan = find_content_span(col_counts, min_col_px)
    if rspan is None or cspan is None:
        return None

    top, bottom = rspan
    left, right = cspan

    top, bottom = strip_edge_bars(row_counts, w, h, top, bottom, min_row_px, clean, wm_blue)

    sub_col_counts = clean[top:bottom, :].sum(axis=0)
    cspan2 = find_content_span(sub_col_counts, min_col_px)
    if cspan2 is not None:
        left, right = cspan2

    left, right = strip_side_shadows(sub_col_counts, w, h, left, right, min_col_px)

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
    slug, img_path, preview_dir = args
    try:
        before = os.path.getsize(img_path)
        with Image.open(img_path) as im:
            im.load()
            rgb = im.convert("RGB")
            orig_w, orig_h = rgb.size
            arr = np.array(rgb)
            bbox = find_safe_bbox(arr)
            if preview_dir:
                fn = os.path.basename(img_path)
                b_out = os.path.join(preview_dir, f"{slug}__{fn}__BEFORE.webp")
                a_out = os.path.join(preview_dir, f"{slug}__{fn}__AFTER.webp")
                shutil.copy2(img_path, b_out)
                if bbox is None:
                    shutil.copy2(img_path, a_out)
                    return (slug, img_path, before, before, orig_w, orig_h, orig_w, orig_h, False, None)
                cropped = rgb.crop(bbox)
                new_w, new_h = cropped.size
                cropped.save(
                    a_out,
                    "WEBP",
                    quality=WEBP_QUALITY,
                    method=6,
                    smart_subsampling=True,
                    use_sharp_yuv=True,
                )
                after = os.path.getsize(a_out)
                return (slug, img_path, before, after, orig_w, orig_h, new_w, new_h, True, None)
            if bbox is None:
                return (slug, img_path, before, before, orig_w, orig_h, orig_w, orig_h, False, None)
            cropped = rgb.crop(bbox)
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
            return (slug, img_path, before, after, orig_w, orig_h, new_w, new_h, True, None)
    except Exception as exc:
        return (slug, img_path, 0, 0, 0, 0, 0, 0, False, str(exc))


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
    parser = argparse.ArgumentParser()
    parser.add_argument("--books", default="")
    parser.add_argument("--preview-dir", default="")
    parser.add_argument("--sample-per-book", type=int, default=0)
    args = parser.parse_args()

    started = time.time()
    all_slugs = sorted(d for d in os.listdir(BOOKS_DIR) if os.path.isdir(os.path.join(BOOKS_DIR, d)))
    if args.books:
        wanted = {s.strip() for s in args.books.split(",") if s.strip()}
        slugs = [s for s in all_slugs if s in wanted]
    else:
        slugs = all_slugs

    if args.preview_dir:
        os.makedirs(args.preview_dir, exist_ok=True)

    tasks = []
    for slug in slugs:
        pdir = os.path.join(BOOKS_DIR, slug, "pages")
        if not os.path.isdir(pdir):
            continue
        files = sorted(fn for fn in os.listdir(pdir) if fn.lower().endswith(".webp"))
        if args.sample_per_book > 0 and len(files) > args.sample_per_book:
            n = args.sample_per_book
            idxs = [int((i + 1) * len(files) / (n + 1)) for i in range(n)]
            files = [files[i] for i in idxs]
        for fn in files:
            tasks.append((slug, os.path.join(pdir, fn), args.preview_dir))

    print(f"Scanning {len(tasks)} WebP pages across {len(slugs)} books...", flush=True)
    workers = min(8, max(2, os.cpu_count() or 2))
    cropped_by_slug = {}
    size_updates = {}
    total_before = 0
    total_after = 0
    cropped_count = 0
    fail_count = 0
    done = 0
    preview_rows = []

    with ProcessPoolExecutor(max_workers=workers) as pool:
        futs = [pool.submit(process_one, t) for t in tasks]
        for fut in as_completed(futs):
            slug, img_path, before, after, ow, oh, nw, nh, changed, err = fut.result()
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
                    size_updates[(slug, os.path.basename(img_path))] = (nw, nh, after)
                if args.preview_dir:
                    preview_rows.append((slug, os.path.basename(img_path), ow, oh, nw, nh, before, after, changed))
            if not args.preview_dir and (done % 500 == 0 or done == len(tasks)):
                elapsed = time.time() - started
                pct = done / max(1, len(tasks)) * 100
                print(
                    f"[{done}/{len(tasks)} | {pct:.1f}%] cropped={cropped_count} fail={fail_count} "
                    f"{total_before/1048576:.1f} -> {total_after/1048576:.1f} MB ({elapsed:.0f}s)",
                    flush=True,
                )

    if args.preview_dir:
        preview_rows.sort()
        print(f"{'BOOK / PAGE':56s} {'BEFORE':11s} {'AFTER':11s} {'TRIM (W,H)':14s} {'KB DIFF':>8s}")
        print("-" * 106)
        for slug, fn, ow, oh, nw, nh, b, a, chg in preview_rows:
            label = f"{slug} / {fn}"
            if chg:
                print(f"{label:56s} {ow:4d}x{oh:<6d} {nw:4d}x{nh:<6d} {nw-ow:+4d},{nh-oh:+5d} px {(a-b)/1024:+7.1f}K")
            else:
                print(f"{label:56s} {ow:4d}x{oh:<6d} {nw:4d}x{nh:<6d} {'unchanged':14s} {(a-b)/1024:+7.1f}K")
        print("-" * 106)
        print(
            f"PREVIEW DONE in {time.time() - started:.1f}s | total={len(tasks)} cropped={cropped_count} "
            f"fail={fail_count} | {total_before/1048576:.2f} -> {total_after/1048576:.2f} MB",
            flush=True,
        )
        return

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
