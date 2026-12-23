#!/usr/bin/env python3
"""Komposisi ulang assets/img/og-image.jpg (1200x630) dari profile.jpg.

Pemakaian (butuh Pillow: `pip install pillow`):
    python3 scripts/make_og.py                  # pakai ./profile.jpg
    python3 scripts/make_og.py foto-baru.jpg    # pakai file lain
    python3 scripts/make_og.py --font-dir /path/ke/font-inter  # opsional
"""
import argparse
import os
import sys

try:
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
except ImportError:
    sys.exit("Pillow belum terpasang. Jalankan: pip install pillow")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img", "og-image.jpg")
DEFAULT_FONTS = [
    "/usr/share/fonts/opentype/inter",
    os.path.join(ROOT, "assets", "fonts"),
]


def find_font_dir(custom=None):
    candidates = ([custom] if custom else []) + DEFAULT_FONTS
    for d in candidates:
        if d and os.path.isfile(os.path.join(d, "Inter-ExtraBold.otf")):
            return d
    return None


def main():
    ap = argparse.ArgumentParser(description="Buat OG image 1200x630 dari foto profil.")
    ap.add_argument("photo", nargs="?", default=os.path.join(ROOT, "profile.jpg"))
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--font-dir", default=None,
                    help="Folder berisi Inter-ExtraBold.otf, Inter-SemiBold.otf, Inter-Medium.otf, Inter-Bold.otf, Inter-Regular.otf")
    args = ap.parse_args()

    fdir = find_font_dir(args.font_dir)
    if not fdir:
        sys.exit("Font Inter tidak ditemukan. Unduh Inter (https://rsms.me/inter/) lalu jalankan dengan --font-dir <folder>.")

    def font(name, size):
        return ImageFont.truetype(os.path.join(fdir, name), size)

    orig = Image.open(args.photo).convert("RGB")
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), (15, 23, 42))
    px = img.load()
    c_tl, c_br = (15, 23, 42), (17, 62, 62)
    for y in range(H):
        for x in range(W):
            t = x / W * 0.55 + y / H * 0.45
            px[x, y] = tuple(int(c_tl[i] + (c_br[i] - c_tl[i]) * t) for i in range(3))

    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([880, 380, 1400, 900], fill=(245, 158, 11, 95))
    gd.ellipse([-180, -180, 420, 420], fill=(13, 148, 136, 80))
    glow = glow.filter(ImageFilter.GaussianBlur(130))
    img = Image.alpha_composite(img.convert("RGBA"), glow)
    draw = ImageDraw.Draw(img)

    f_pill = font("Inter-SemiBold.otf", 19)
    f_name = font("Inter-ExtraBold.otf", 72)
    f_roles = font("Inter-Medium.otf", 25)
    f_url = font("Inter-Bold.otf", 26)
    f_url_xs = font("Inter-Regular.otf", 18)

    # ---- foto di kanan (kartu rounded 3:4)
    pw, ph = 372, 496
    px0, py0 = 768, 67
    photo = orig.resize((pw, ph), Image.LANCZOS)
    mask = Image.new("L", (pw, ph), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, pw - 1, ph - 1], radius=26, fill=255)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([px0, py0 + 14, px0 + pw, py0 + ph + 14], radius=26, fill=(0, 0, 0, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    img = Image.alpha_composite(img, sh)
    img.paste(photo, (px0, py0), mask)
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([px0, py0, px0 + pw - 1, py0 + ph - 1], radius=26, outline=(251, 191, 36), width=4)

    LX = 72

    def pill(x, y, text, fnt, fill_bg, fill_fg):
        nonlocal img, draw
        tw = draw.textlength(text, font=fnt)
        pad_x, h = 20, 42
        w = int(tw + pad_x * 2)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=fill_bg)
        img = Image.alpha_composite(img, ov)
        draw = ImageDraw.Draw(img)
        bb = draw.textbbox((0, 0), text, font=fnt)
        th = bb[3] - bb[1]
        draw.text((x + pad_x, y + (h - th) // 2 - bb[1]), text, font=fnt, fill=fill_fg)

    pill(LX, 76, "WEB & EDTECH DEVELOPER  ·  KARAWANG", f_pill, (251, 191, 36, 46), (251, 191, 36))

    y1 = 148
    draw.text((LX, y1), "Muhammad", font=f_name, fill=(248, 250, 252))
    y2 = y1 + 88
    txt2 = "Jamaludin Rahmat"
    avail = 730 - LX
    fname2, size2 = f_name, 72
    while draw.textlength(txt2, font=fname2) > avail and size2 > 40:
        size2 -= 2
        fname2 = font("Inter-ExtraBold.otf", size2)
    tmask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(tmask).text((LX, y2), txt2, font=fname2, fill=255)
    grad = Image.new("RGB", (W, H))
    gp = grad.load()
    for yy in range(H):
        for xx in range(W):
            t = max(0.0, min(1.0, (xx - LX) / max(1, avail)))
            gp[xx, yy] = (int(251 + (217 - 251) * t), int(191 + (119 - 191) * t), int(36 + (6 - 36) * t))
    img.paste(grad, (0, 0), tmask)
    draw = ImageDraw.Draw(img)

    ly = y2 + 102
    draw.rounded_rectangle([LX, ly, LX + 76, ly + 5], radius=3, fill=(13, 148, 136))
    draw.rounded_rectangle([LX + 84, ly, LX + 132, ly + 5], radius=3, fill=(251, 191, 36))

    roles = [
        "Pendidik PAUD  ·  Operator Layanan Operasional Pendidikan",
        "Sekretaris BAPOPSI Cilebar  ·  Web & EdTech Developer",
    ]
    ry = ly + 34
    avail_roles = px0 - 32 - LX
    for line in roles:
        sz, fr = 25, f_roles
        while draw.textlength(line, font=fr) > avail_roles and sz > 16:
            sz -= 1
            fr = font("Inter-Medium.otf", sz)
        draw.text((LX, ry), line, font=fr, fill=(203, 213, 225))
        ry += 42

    draw.text((LX, 546), "muhammadjrahmat-dev.github.io", font=f_url, fill=(251, 191, 36))
    draw.text((LX, 584), "Profil Profesional, Portofolio Proyek & Kontak", font=f_url_xs, fill=(148, 163, 184))

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    out = img.convert("RGB")
    out.save(args.out, "JPEG", quality=90, optimize=True, progressive=True)
    print("Tersimpan:", args.out, out.size, os.path.getsize(args.out) // 1024, "KB")


if __name__ == "__main__":
    main()