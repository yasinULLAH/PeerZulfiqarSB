import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from compress_webp import compress_one

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    slugs = json.load(open(os.path.join(ROOT, "tools", "new_slugs.json"), encoding="utf-8"))
    files = []
    for slug in slugs:
        book = os.path.join(ROOT, "maktaba", "books", slug)
        cover = os.path.join(book, "cover.webp")
        if os.path.isfile(cover):
            files.append(cover)
        pages = os.path.join(book, "pages")
        if os.path.isdir(pages):
            for name in sorted(os.listdir(pages)):
                if name.lower().endswith(".webp"):
                    files.append(os.path.join(pages, name))
    print(f"Compressing {len(files)} WebP files across {len(slugs)} new books...", flush=True)
    total_before = 0
    total_after = 0
    done = 0
    failures = 0
    started = time.time()
    workers = min(12, max(2, (os.cpu_count() or 4)))
    with ProcessPoolExecutor(max_workers=workers) as pool:
        futs = [pool.submit(compress_one, f) for f in files]
        for fut in as_completed(futs):
            res = fut.result()
            done += 1
            if len(res) == 7:
                failures += 1
                print("FAILED", res[0], res[6], flush=True)
                continue
            _, before, after, _, _, _ = res
            total_before += before
            total_after += after
            if done % 250 == 0 or done == len(files):
                elapsed = time.time() - started
                print(
                    f"{done}/{len(files)}  {total_before/1048576:.1f} MB -> {total_after/1048576:.1f} MB "
                    f"({(1 - total_after / max(1, total_before)) * 100:.1f}%)  {elapsed:.0f}s",
                    flush=True,
                )
    print(
        f"DONE: {total_before/1048576:.2f} MB -> {total_after/1048576:.2f} MB "
        f"(saved {(1 - total_after / max(1, total_before)) * 100:.1f}%, failures={failures})",
        flush=True,
    )


if __name__ == "__main__":
    main()
