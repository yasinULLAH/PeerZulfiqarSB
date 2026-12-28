import os
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from merge_new_books import NEW_DIR, normalize_book_and_rebuild_catalog

WAVE3_STD_ZIPS = [
    "books_wave3_account_3_full_with_webps.zip",
    "books_wave3_account_4_full_with_webps.zip",
]


def main():
    new_slugs = []
    for zn in WAVE3_STD_ZIPS:
        zp = os.path.join(NEW_DIR, zn)
        if not os.path.isfile(zp):
            print(f"SKIP missing {zn}")
            continue
        print(f"Extracting {zn} ...", flush=True)
        with zipfile.ZipFile(zp, "r") as zf:
            members = [m for m in zf.namelist() if m.startswith("maktaba/books/")]
            found = sorted({m.split("/")[2] for m in members if len(m.split("/")) > 2})
            zf.extractall(os.path.dirname(NEW_DIR), members=members)
            new_slugs.extend(found)
            print(f"  -> {len(members)} files ({found})", flush=True)
    normalize_book_and_rebuild_catalog(set(new_slugs))


if __name__ == "__main__":
    main()
