# Prompt Gambar — muhammadjrahmat-dev.github.io

Dokumen ini berisi prompt siap pakai untuk membuat/mengganti gambar di landing page.
Semua prompt dalam **bahasa Inggris** karena model AI gambar (Midjourney, DALL·E, Gemini/Nano Banana,
Ideogram, Canva AI, dsb.) hasilnya jauh lebih bagus dalam bahasa Inggris.

> **Catatan penting:** gambar yang terpasang saat ini (`profile.jpg` & `assets/img/og-image.jpg`)
> adalah **foto asli Anda** (dioptimasi dari 1728×2304 → 900×1200).
> Prompt di bawah hanya untuk membuat versi/gaya lain bila memang diinginkan.
> **Penting:** hasil AI dari prompt teks saja tidak akan mirip wajah Anda — gunakan fitur
> *reference image / face reference* dengan foto asli Anda (mis. Midjourney `--cref`,
> atau upload foto sebagai referensi di Gemini/Canva) supaya wajahnya tetap Anda.
> Jangan pakai foto AI untuk hal yang bersifat verifikasi resmi (mis. dokumen dinas) —
> ini murni untuk visual portofolio.

---

## Daftar gambar yang dibutuhkan

| File | Lokasi | Ukuran ideal | Format | Dipakai di |
|---|---|---|---|---|
| `profile.jpg` | root project (sejajar `index.html`) | **900×1200** (rasio 3:4, min. 720×960) | JPG | Hero + foto profil |
| `assets/img/og-image.jpg` | `assets/img/` | **1200×630** | JPG | Preview share WhatsApp/FB/X/LinkedIn |
| `assets/favicon.svg` | `assets/` | 64×64 viewBox | SVG | Favicon (sudah jadi, tidak perlu AI) |

**Aturan ukuran & file:**
- Simpan dengan nama & path **persis seperti tabel** di atas (huruf kecil semua).
- Target ukuran file: `profile.jpg` **≤ 250 KB**, `og-image.jpg` **≤ 200 KB**.
  Kompres di [squoosh.app](https://squoosh.app) atau [tinypng.com](https://tinypng.com) bila kelebihan.
- Setelah mengganti file, tidak perlu ubah `index.html` — cukup push ke GitHub.

---

## 1. `profile.jpg` — Foto profil hero (3:4, portrait)

### Opsi A — Pendidik/Profesional (batik + peci, hangat & berwibawa)
Cocok karena sesuai jati diri Anda (Kepala Sekolah PAUD & unsur pendidikan).
Gunakan bersama **foto asli Anda sebagai referensi wajah**.

```
Professional corporate portrait photograph of an Indonesian man in his early 40s, warm confident smile, wearing a black peci (songkok) and black-rimmed glasses, dressed in a crisp navy blue batik shirt with subtle classic pattern, three-quarter body pose with arms relaxed, slight turn to camera, standing in a bright modern office with softly blurred background, soft studio lighting with gentle golden rim light, clean dark slate and teal gradient backdrop, photorealistic editorial photography, 85mm lens look, sharp focus on face, natural skin texture, vertical 3:4 portrait composition, high detail
```

**Negative prompt / hindari:** `text, watermark, logo, distorted hands, extra fingers, cartoon, illustration, oversaturated, blurry face`

### Opsi B — Developer modern (smart casual + laptop)
Cocok untuk menonjolkan sisi *Web & EdTech Developer*.

```
Professional portrait photograph of an Indonesian man in his early 40s, short neat black hair, friendly confident smile, wearing a dark navy tailored blazer over a clean white shirt, sitting at a wooden desk with a laptop softly blurred in the foreground, three-quarter body pose, body slightly turned to camera, bright modern coworking space background with warm ambient lighting, shallow depth of field, natural skin texture, photorealistic editorial photography, 85mm lens, vertical 3:4 portrait composition, high detail
```

**Negative prompt / hindari:** `text, watermark, logo, distorted hands, extra fingers, cartoon, oversaturated, blurry face`

### Opsi C — Netral & formal (kemeja putih, background studio)
```
Formal professional headshot photograph of an Indonesian man in his early 40s, short neat black hair, calm confident smile, wearing a crisp white long-sleeve shirt with dark navy tie, three-quarter body pose, arms relaxed at sides, standing straight against a plain deep teal studio backdrop with soft gradient, soft key light from the left with subtle golden rim light, photorealistic portrait photography, 85mm lens, sharp focus, natural skin texture, vertical 3:4 portrait composition, high detail
```

**Tips memilih model & rasio:**
- **Midjourney:** tambahkan `--ar 3:4 --style raw --v 7` (atau versi terbaru) di akhir prompt.
- **Gemini / Nano Banana / GPT Image:** minta langsung "vertical 3:4 portrait, 900×1200".
- **Ideogram:** bagus jika nanti ingin ada teks/logo kecil di gambar.
- **Canva AI (Generate image):** pilih rasio **Portrait 3:4**.
- Kalau ingin pakai **wajah Anda sendiri**: gunakan fitur *reference image / face swap* (mis. Midjourney `--cref <url foto Anda>`, atau upload foto Anda sebagai referensi di Canva/Gemini) lalu pakai prompt di atas — hasilnya akan lebih mirip Anda.

---

## 2. `assets/img/og-image.jpg` — Banner share media sosial (1200×630, landscape)

OG image = gambar yang muncul saat link website dibagikan di WhatsApp, Facebook, X, LinkedIn, Telegram.

### Opsi A — Full banner dengan teks (langsung jadi, tanpa edit)
Gunakan model yang kuat merender teks (Ideogram, GPT Image, Gemini/Nano Banana, Canva AI).

```
Wide social media open graph banner, 1200x630 landscape. Deep dark slate blue to dark teal gradient background with a subtle warm amber glow in the bottom right corner. On the right side, a rounded-rectangle portrait card with a thin amber border showing a professional Indonesian man in his early 40s wearing a black peci and glasses and a navy batik shirt, smiling warmly. On the left side, large bold white and amber text: "Muhammad Jamaludin Rahmat" on two lines, with a small amber pill badge above it reading "WEB & EDTECH DEVELOPER", and below the name smaller light gray text "Pendidik PAUD · Operator Layanan Operasional · Web & EdTech Developer", and at the bottom an amber website URL "muhammadjrahmat-dev.github.io". Clean modern typography (Inter font style), high contrast, professional, minimal, sharp text, flat design, no watermark
```

> ⚠️ Model AI kadang salah ketik nama/URL. **Periksa ejaan** sebelum dipakai:
> `Muhammad Jamaludin Rahmat` · `WEB & EDTECH DEVELOPER` · `Pendidik PAUD · Operator Layanan Operasional · Web & EdTech Developer` · `muhammadjrahmat-dev.github.io`

### Opsi B — Background saja, teks ditambahkan sendiri (paling aman ejaannya)
Generate gambar tanpa teks, lalu tempel teks di Canva/Figma.

```
Abstract dark professional background for a social media banner, 1200x630 landscape, deep slate blue to dark teal gradient with soft amber and teal glow orbs, subtle geometric grid lines, minimal, elegant, modern tech aesthetic, lots of empty space on the left side for text, no text, no letters, no people, no watermark
```

Lalu di Canva/Figma (kanvas 1200×630), tambahkan dari kiri ke kanan:
- Badge: `WEB & EDTECH DEVELOPER · KARAWANG`
- Nama (2 baris, bold): `Muhammad` / `Jamaludin Rahmat` (baris kedua warna amber `#fbbf24`)
- Subjudul: `Pendidik PAUD · Operator Layanan Operasional · Web & EdTech Developer`
- URL: `muhammadjrahmat-dev.github.io`
- Foto profil di sisi kanan dalam kartu rounded dengan border amber.

> Alternatif tanpa AI: setelah `profile.jpg` diganti, jalankan `python3 scripts/make_og.py`
> untuk membuat ulang `assets/img/og-image.jpg` secara otomatis dari foto apa pun di `profile.jpg`
> (butuh Python + Pillow + font Inter).

---

## 3. Opsional — Thumbnail proyek (kalau nanti ingin kartu proyek bergambar)

Belum dipakai di halaman saat ini. Kalau mau menambahkan pratinjau di kartu proyek,
siapkan gambar **1200×630** (rasio 16:9) di `assets/img/projects/` dengan nama:

| Proyek | File |
|---|---|
| Cilebar Edu Data v2.5 | `assets/img/projects/cilebar-edudata.jpg` |
| Rapor PAUD | `assets/img/projects/rapor-paud.jpg` |
| Datadik Cilebar | `assets/img/projects/datadik-cilebar.jpg` |
| Portal BAPOPSI | `assets/img/projects/portal-bapopsi.jpg` |
| Portal Korwildik IX | `assets/img/projects/korwildik-ix.jpg` |

**Cara terbaik:** screenshot halaman asli proyeknya (lebih jujur & meyakinkan) lalu crop 16:9 dan
kompres. Kalau ingin versi ilustrasi AI, contoh prompt:

```
Clean browser mockup screenshot of a modern school data dashboard web app, dark slate and teal color palette with amber accents, data tables and charts, Indonesian education administration theme, shown on a laptop screen at slight angle, soft studio background, professional product shot, 16:9 landscape, high detail, no watermark
```

---

## Checklist setelah file baru siap

1. `profile.jpg` ada di root project (timpa file lama), rasio 3:4, ≤ 250 KB.
2. `assets/img/og-image.jpg` ada di `assets/img/`, 1200×630, ≤ 200 KB.
3. Tes tampil lokal: buka `index.html` (atau `python3 -m http.server`) → foto hero tampil benar.
4. Commit & push ke `main`.
5. (Opsional) Refresh cache OG di [Facebook Sharing Debugger](https://developers.facebook.com/tools/debug/).
