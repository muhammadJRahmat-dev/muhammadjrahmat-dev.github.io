# Muhammad Jamaludin Rahmat — Profil Profesional

Landing page profil profesional & portofolio untuk `https://muhammadjrahmat-dev.github.io/`.

## Fitur
- **Performa Cepat:** Tailwind CSS **build lokal** (minified ~23KB, tanpa CDN/runtime), preload hero image, `fetchpriority="high"`, `decoding="async"`, `dns-prefetch`, `content-visibility: auto`, dan `requestAnimationFrame` throttling.
- **SEO Lengkap:** Meta description, canonical URL, Open Graph (WhatsApp/Facebook), Twitter Card, JSON-LD `Person` Schema, `robots.txt`, dan `sitemap.xml`.
- **Animasi & UI:** Scroll progress bar, staggered reveal (`IntersectionObserver`), subtle 3D tilt, ambient golden-hour glow, SVG favicon, dan dukungan `prefers-reduced-motion`.

## Struktur
```
├── index.html              # Halaman utama
├── 404.html                # Halaman 404 kustom (otomatis dipakai GitHub Pages)
├── profile.jpg             # Foto profil hero (900×1200, ~203KB, rasio 3:4) — fallback + og:image
├── site.webmanifest        # Manifest PWA (nama, ikon, theme color)
├── assets/
│   ├── favicon.svg
│   ├── fonts/inter-latin-wght-normal.woff2   # Inter variable self-hosted (48KB, subset latin)
│   ├── icons/              # apple-touch-icon.png (180), icon-192.png, icon-512.png
│   ├── img/
│   │   ├── og-image.jpg    # Banner Open Graph 1200×630 untuk share WhatsApp/Facebook/X
│   │   └── profile.webp    # Hero WebP (900×1200, ~123KB) — dipakai via <picture>
│   ├── css/
│   │   ├── input.css       # Sumber Tailwind (jangan edit tailwind.css langsung)
│   │   ├── tailwind.css    # HASIL BUILD — commit file ini agar GitHub Pages jalan tanpa build
│   │   ├── fonts.css       # @font-face Inter lokal
│   │   └── style.css       # Style kustom (animasi, reveal, tilt)
│   └── js/main.js
├── docs/image-prompts.md   # Prompt AI siap pakai untuk membuat/mengganti gambar
├── scripts/make_og.py      # Komposisi ulang OG image dari profile.jpg (butuh Python + Pillow)
├── package.json            # Skrip build Tailwind (opsional, butuh Node.js)
└── robots.txt / sitemap.xml
```

## Mengganti Gambar
- `profile.jpg` — timpa langsung dengan foto baru (rasio **3:4**, ideal 900×1200, ≤ 250 KB).
- Setelah `profile.jpg` diganti, buat ulang turunannya:
  ```bash
  pip install pillow
  python3 scripts/make_og.py                                   # → assets/img/og-image.jpg
  python3 -c "from PIL import Image; Image.open('profile.jpg').save('assets/img/profile.webp','WEBP',quality=80,method=6)"  # → hero WebP
  ```
  (kalau font Inter tidak terpasang di sistem, tambahkan `--font-dir <folder-font-inter>` pada `make_og.py`).
  Jangan lupa hapus cache CDN/browser saat mengecek perubahan.
- Prompt AI untuk membuat gambar dari nol ada di [`docs/image-prompts.md`](docs/image-prompts.md).

## Development
Jika mengubah class di `index.html`, build ulang CSS-nya:

```bash
# Opsi 1: via Node.js
npm install
npm run build    # atau `npm run watch` untuk mode auto-rebuild

# Opsi 2: via Tailwind standalone CLI (tanpa Node.js)
# Unduh dari https://github.com/tailwindlabs/tailwindcss/releases
./tailwindcss -i ./assets/css/input.css -o ./assets/css/tailwind.css --minify
```

> **Penting:** selalu commit `assets/css/tailwind.css` bersama perubahan HTML, karena GitHub Pages menampilkan file apa adanya tanpa proses build.

## Cara Deploy
1. Push semua file ke repository `muhammadJRahmat-dev/muhammadjrahmat-dev.github.io`.
2. Daftarkan `https://muhammadjrahmat-dev.github.io/sitemap.xml` di Google Search Console agar cepat terindeks Google.
3. Setelah share pertama kali, preview cache WhatsApp/Facebook mungkin perlu beberapa saat untuk memperbarui OG image (`assets/img/og-image.jpg`).