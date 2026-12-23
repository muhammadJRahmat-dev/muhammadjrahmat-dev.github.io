# Muhammad Jamaludin Rahmat — Profil Profesional

Landing page profil profesional & portofolio untuk `https://muhammadjrahmat-dev.github.io/`.

## Fitur
- **Performa Cepat:** Tailwind CSS **build lokal** (minified ~23KB, tanpa CDN/runtime), preload hero image, `fetchpriority="high"`, `decoding="async"`, `dns-prefetch`, `content-visibility: auto`, dan `requestAnimationFrame` throttling.
- **SEO Lengkap:** Meta description, canonical URL, Open Graph (WhatsApp/Facebook), Twitter Card, JSON-LD `Person` Schema, `robots.txt`, dan `sitemap.xml`.
- **Animasi & UI:** Scroll progress bar, staggered reveal (`IntersectionObserver`), subtle 3D tilt, ambient golden-hour glow, SVG favicon, dan dukungan `prefers-reduced-motion`.

## Struktur
```
├── index.html              # Halaman utama
├── profile.jpg             # Foto profil hero (900×1200, ~200KB, rasio 3:4)
├── assets/
│   ├── favicon.svg
│   ├── img/og-image.jpg    # Banner Open Graph 1200×630 untuk share WhatsApp/Facebook/X
│   ├── css/
│   │   ├── input.css       # Sumber Tailwind (jangan edit tailwind.css langsung)
│   │   ├── tailwind.css    # HASIL BUILD — commit file ini agar GitHub Pages jalan tanpa build
│   │   └── style.css       # Style kustom (animasi, reveal, tilt)
│   └── js/main.js
├── package.json            # Skrip build Tailwind (opsional, butuh Node.js)
└── robots.txt / sitemap.xml
```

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