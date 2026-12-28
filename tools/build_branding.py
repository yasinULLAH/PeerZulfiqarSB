import json
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_IMG = r"C:\Users\Yasin\.gemini\antigravity-cli\brain\c8b31aee-6790-46a6-9cd3-671f4d2d3237\khutbaat_e_faqeer_app_icon_1798441130110.jpg"
CATALOG_PATH = os.path.join(ROOT, "maktaba", "catalog.json")


def find_font(candidates, size):
    for p in candidates:
        if os.path.isfile(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def make_squircle(img, size, radius_ratio=0.22, border_color=(212, 160, 58, 170), border_width=6):
    base = img.resize((size, size), Image.Resampling.LANCZOS).convert("RGBA")
    scale = 4
    mask = Image.new("L", (size * scale, size * scale), 0)
    md = ImageDraw.Draw(mask)
    r = int(size * radius_ratio * scale)
    md.rounded_rectangle([0, 0, size * scale - 1, size * scale - 1], radius=r, fill=255)
    mask = mask.resize((size, size), Image.Resampling.LANCZOS)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(base, (0, 0), mask)
    if border_width > 0:
        bd = ImageDraw.Draw(out)
        bd.rounded_rectangle(
            [border_width // 2, border_width // 2, size - border_width // 2 - 1, size - border_width // 2 - 1],
            radius=int(size * radius_ratio),
            outline=border_color,
            width=border_width,
        )
    return out


def build_icons(src):
    full = src.convert("RGBA")
    logo_1024 = make_squircle(full, 1024, radius_ratio=0.22, border_color=(180, 145, 72, 180), border_width=8)
    logo_1024.save(os.path.join(ROOT, "logo.png"), "PNG")

    maskable_1024 = full.resize((1024, 1024), Image.Resampling.LANCZOS)
    maskable_1024.save(os.path.join(ROOT, "logo-maskable.png"), "PNG")

    apple = full.resize((180, 180), Image.Resampling.LANCZOS)
    apple.save(os.path.join(ROOT, "apple-touch-icon.png"), "PNG")

    for s in (72, 96, 128, 144, 152, 192, 384, 512):
        bw = max(1, round(s * 0.008))
        im = make_squircle(full, s, radius_ratio=0.22, border_color=(180, 145, 72, 170), border_width=bw)
        im.save(os.path.join(ROOT, f"icon-{s}.png"), "PNG")

    for s in (192, 512):
        im = full.resize((s, s), Image.Resampling.LANCZOS)
        im.save(os.path.join(ROOT, f"icon-maskable-{s}.png"), "PNG")

    fav_sizes = [(16, 16), (32, 32), (48, 48), (64, 64)]
    logo_1024.save(os.path.join(ROOT, "favicon.ico"), format="ICO", sizes=fav_sizes)

    tauri_ico_dir = os.path.join(ROOT, "src-tauri", "icons")
    os.makedirs(tauri_ico_dir, exist_ok=True)
    tauri_sizes = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    logo_1024.save(os.path.join(tauri_ico_dir, "icon.ico"), format="ICO", sizes=tauri_sizes)

    res_dir = os.path.join(ROOT, "android", "app", "src", "main", "res", "mipmap-xxxhdpi")
    os.makedirs(res_dir, exist_ok=True)
    make_squircle(full, 192, radius_ratio=0.22, border_color=(180, 145, 72, 170), border_width=2).save(
        os.path.join(res_dir, "ic_launcher.png"), "PNG"
    )
    bg = full.resize((432, 432), Image.Resampling.LANCZOS)
    solid_bg = Image.new("RGBA", (432, 432), (11, 79, 75, 255))
    solid_bg.save(os.path.join(res_dir, "ic_launcher_background.png"), "PNG")
    fg = Image.new("RGBA", (432, 432), (0, 0, 0, 0))
    inner = full.resize((324, 324), Image.Resampling.LANCZOS)
    fg.paste(inner, ((432 - 324) // 2, (432 - 324) // 2))
    fg.save(os.path.join(res_dir, "ic_launcher_foreground.png"), "PNG")
    print("Built all PWA, favicon, Tauri, and Android icons.")
    return logo_1024


def build_social_preview(logo_1024):
    catalog = json.load(open(CATALOG_PATH, encoding="utf-8"))
    n_books = catalog["total_books"]
    n_pages = f"{catalog['total_pages']:,}"

    w, h = 1280, 640
    bg = Image.new("RGBA", (w, h), (9, 63, 59, 255))
    px = bg.load()
    for y in range(h):
        for x in range(w):
            dx = (x - w * 0.35) / (w * 0.85)
            dy = (y - h * 0.5) / (h * 0.9)
            t = min(1.0, (dx * dx + dy * dy) ** 0.5)
            r = int(15 * (1 - t) + 7 * t)
            g = int(102 * (1 - t) + 46 * t)
            b = int(94 * (1 - t) + 44 * t)
            px[x, y] = (r, g, b, 255)

    draw = ImageDraw.Draw(bg)
    step = 96
    grid_col = (212, 175, 85, 24)
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for gy in range(0, h + step, step):
        for gx in range(0, w + step, step):
            od.rectangle([gx - 22, gy - 22, gx + 22, gy + 22], outline=grid_col, width=1)
            od.polygon([(gx, gy - 31), (gx + 31, gy), (gx, gy + 31), (gx - 31, gy)], outline=grid_col, width=1)
    bg = Image.alpha_composite(bg, overlay)
    draw = ImageDraw.Draw(bg)

    draw.rounded_rectangle([16, 16, w - 16, h - 16], radius=22, outline=(212, 172, 72, 220), width=3)

    card_size = 456
    shadow = Image.new("RGBA", (card_size + 48, card_size + 48), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle([24, 24, card_size + 24, card_size + 24], radius=100, fill=(0, 0, 0, 120))
    shadow = shadow.filter(ImageFilter.GaussianBlur(14))
    logo_x, logo_y = 66, (h - card_size) // 2
    bg.alpha_composite(shadow, (logo_x - 24, logo_y - 16))
    card = logo_1024.resize((card_size, card_size), Image.Resampling.LANCZOS)
    bg.alpha_composite(card, (logo_x, logo_y))

    tx = 576
    serif_bold = [
        r"C:\Windows\Fonts\georgiab.ttf",
        r"C:\Windows\Fonts\timesbd.ttf",
        r"C:\Windows\Fonts\calibrib.ttf",
    ]
    sans_bold = [
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\calibrib.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
    ]
    sans_reg = [
        r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\calibri.ttf",
        r"C:\Windows\Fonts\arial.ttf",
    ]

    f_title = find_font(serif_bold, 49)
    f_sub = find_font(sans_bold, 30)
    f_author = find_font(sans_reg, 26)
    f_pill = find_font(sans_bold, 25)
    f_plat = find_font(sans_bold, 21)
    f_url = find_font(sans_reg, 24)

    cream = (248, 244, 232, 255)
    gold = (228, 184, 72, 255)
    soft_white = (226, 236, 233, 255)
    muted = (176, 208, 202, 255)

    draw.text((tx, 146), "KHUTBAAT-E-FAQEER", font=f_title, fill=cream)
    draw.rectangle([tx, 224, tx + 130, 230], fill=gold)
    draw.text((tx, 256), "DIGITAL ISLAMIC LIBRARY", font=f_sub, fill=gold)
    draw.text((tx, 308), "Hazrat Maulana Peer Zulfiqar Ahmad Naqshbandi (RA)", font=f_author, fill=soft_white)

    pills = [f"{n_books} Volumes", f"{n_pages} Pages", "100% Offline"]
    px_cur = tx
    py_cur = 368
    for text in pills:
        bbox = draw.textbbox((0, 0), text, font=f_pill)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        pw = tw + 44
        ph = 50
        draw.rounded_rectangle([px_cur, py_cur, px_cur + pw, py_cur + ph], radius=25, fill=(10, 66, 62, 190), outline=(212, 172, 72, 210), width=2)
        draw.text((px_cur + 22, py_cur + (ph - th) // 2 - 4), text, font=f_pill, fill=cream)
        px_cur += pw + 16

    draw.text((tx, 466), "ANDROID APK  •  WINDOWS EXE  •  INSTALLABLE PWA", font=f_plat, fill=gold)
    draw.text((tx, 512), "github.com/yasinULLAH/PeerZulfiqarSB", font=f_url, fill=muted)

    out_path = os.path.join(ROOT, ".github", "social-preview.png")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    bg.convert("RGB").save(out_path, "PNG", optimize=True)
    print(f"Built .github/social-preview.png ({w}x{h})")


def main():
    src = Image.open(SRC_IMG)
    logo_1024 = build_icons(src)
    build_social_preview(logo_1024)


if __name__ == "__main__":
    main()
