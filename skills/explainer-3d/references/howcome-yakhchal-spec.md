# Spesifikasi acuan: HOWCOME "Kulkas Tanpa Listrik di Tengah Gurun" (Yakhchal)

Diukur 2026-11-30 langsung dari file video (720x1280, 30 fps, 106,1 dtk, h264 + aac). Ini bahan ATM: yang diambil hanya tata bahasa format, bukan kalimat, karakter, atau tata letak set (lihat skill `ref-teardown`). Alat ukur: `skills/ref-teardown/tools/ref_compare.py`.

## 1. Angka terukur

| Metrik | Acuan | Aturan lama di skill kita |
|---|---|---|
| Durasi | 106,1 dtk | 80–90 dtk |
| Jumlah shot (hard cut) | 46 | tidak diukur |
| Panjang shot | median 2,18 / rata-rata 2,31 / min 0,6 / maks 6,0 dtk | "ganti shot atau gerak kamera tiap ≤4 dtk" |
| Laju potong | 0,43 shot/dtk | ±0,25 shot/dtk |
| Porsi shot > 4 dtk | 9% (4 dari 46) | tidak dibatasi |
| Kamera di dalam shot | hampir statis; energi datang dari potongan + aksi tokoh/prop | "selalu bergerak, ≥2 keyframe, push-in" |
| Fokus | deep focus: latar (palem, gunung) tetap tajam | DOF f/2.0–2.8 pada ≥60% beat |
| Peristiwa caption | ±270 kemunculan kata/frasa, 1–3 kata per kartu | gaya tidak ditetapkan |
| Jeda hening > 0,25 dtk | 19 kali (± tiap 5,5 dtk) | trim > 0,28 dtk |
| Loudness | −14,3 LUFS, true peak −3,9 dBTP, LRA 2,9 | −14 LUFS, ≤ −1 dBTP (sudah cocok) |
| Musik bed | tidak terdeteksi (noise floor −inf di jeda) | n/a |

## 2. Campuran jenis shot (36 frame sampel tiap 3 dtk, hitungan kasar)

Top-down ±7 · potongan/cross-section berpanah ±7 · medium/close tokoh ±8 · wide establishing ±8 · prop skor close ±4 · prop lelucon 1. Distribusinya MERATA, bukan didominasi close-up/makro. Subjek selalu besar dan tunggal dalam frame; satu shot = satu ide.

## 3. Bahasa visual

- Palet: pasir oranye-hangat vs langit biru jenuh dengan awan volumetrik; bayangan keras searah. Malam = biru-ungu senja yang masih terbaca (bukan hitam), dicapai lewat potongan ke shot dengan langit/grade berbeda, bukan lewat gerak matahari di dalam satu shot.
- Tokoh: manekin gaya figur mainan dengan material berdetail (syal rajut bertekstur, mantel berlipit, tas dengan logo kanal), mengerjakan kata kerja nyata (menggali, mengaduk, mengangkat, tidur, memanjat, memanggul es).
- Panah: panah 2D-gradien besar berwarna (merah = panas, biru = dingin/angin) di atas potongan tanah, bergerak masuk ke dalam adegan. Setiap proses tak terlihat digambar sebagai panah/garis alir.
- Potongan tanah: strata berlapis dengan lapisan merah-oranye di permukaan, batu tertanam.
- Prop skor: satu termometer bertiang tampil ±5 kali dengan jarum berubah (0 → 40 → −2 → 40 ...). Latar termometer selalu berbeda (siang/malam), jadi keadaannya terbaca tanpa suara.
- Set dressing: pijakan kaki/kerikil tersebar di pasir, palem, gunung berlapis kabut, rumah lumpur; tanah tidak pernah satu bidang polos.
- Lelucon tunggal: papan "TOKO MATERIAL – BUKA 2000 TAHUN LAGI" ±63% durasi. Nama asli ("yakhchal") baru muncul sebagai papan nama ±86%.

## 4. Caption

- Huruf kecil semua, putih, sans-serif geometris tebal (mirip Plus Jakarta Sans/Inter Bold), tanpa kotak, bayangan lembut.
- Posisi: tengah horizontal, ±65% tinggi frame (di bawah subjek, di atas zona UI platform). Ukuran ±64–72 px pada lebar 1080.
- Isi: frasa napas 1–3 kata, kata muncul satu per satu lalu bertambah dalam kartu yang sama ("terus" → "terus kamu" → "terus kamu campur"), kartu diganti saat frasa berikutnya. Kata tidak pernah dipotong di tengah frasa.
- Satu posisi tetap sepanjang video; tidak ada animasi pop/skala berlebihan.

## 5. Struktur naskah (fungsi, kata sendiri)

0–4 dtk situasi "kamu" + keinginan; 4–10 dtk cara naif gagal → 10–20 dtk percobaan 1 dan hasil mengejutkan; 20–35 dtk penjelasan sebab (kenapa) lewat termometer + panah; tiap 8–10 dtk satu langkah yang LAHIR dari kegagalan langkah sebelumnya; ±63% satu lelucon papan; 80–90% reveal nama + konteks sejarah; penutup menyatakan hasil ke "kamu" lalu catchphrase kanal.
