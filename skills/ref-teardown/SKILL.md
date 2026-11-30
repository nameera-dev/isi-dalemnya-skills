# Reference Teardown — Bedah Terukur Video Referensi

Membongkar video referensi (Shorts/Reels/TikTok) menjadi angka gaya yang terukur dan daftar tegas tentang apa yang boleh diambil dari formatnya. Dua tujuan: angka yang bisa dipakai untuk membuat video sendiri dengan gaya serupa, dan garis jelas antara format (boleh diikuti) dan karya orang lain (tidak disalin).

Diadaptasi dari ide skill publik David Alfa Sunarna (repo `3d-engineering-video-claude-skills`, GPL-3.0); teks dan cara kerja di sini versi kita, memakai alat yang sudah kita punya (yt-dlp, ffmpeg, faster-whisper, ekstraksi frame).

## Langkah

1. Ambil video referensi ke folder kerja (file lokal user, atau unduh dengan yt-dlp bila user memberi tautan untuk dianalisis).
2. Ukur dasar dengan ffprobe: resolusi, fps, durasi, stream audio.
3. Buat contact sheet 1 frame per detik (ffmpeg) dan **periksa frame-nya secara visual** — analisis berbasis ASR/narasi saja pernah membuat kita melewatkan semua hook visual referensi (pelajaran 2026-11-24). Baca bahasa visualnya dari 6–8 frame besar: set, sudut kamera, warna, karakter, cara label/angka tampil, gaya caption dan di mana pita caption-nya.
4. Transkrip dengan faster-whisper (word timings): hitung jumlah kata, kata per detik, jumlah dan panjang kartu caption.
5. Deteksi potongan: jalankan `python3 tools/ref_compare.py video.mp4` (ffmpeg `select='gt(scene,0.25)',showinfo`, TANPA `-v error` — showinfo hanya tercetak di level info, dan pernah menghasilkan "0 cut" palsu). Catat jumlah shot, median/maks panjang shot, laju shot/detik. Lalu bandingkan beberapa frame di awal/tengah/akhir satu shot panjang untuk memutuskan apakah kamera di dalam shot statis atau bergerak — jangan berasumsi kamera "harus" bergerak; acuan HOWCOME ternyata statis di dalam shot. Kamera yang bergerak terus adalah temuan, bukan kegagalan alat, begitu pula kamera yang diam.
5b. Ukur juga: campuran jenis shot (hitung dari contact sheet), ada/tidaknya DOF (apakah latar tajam), bahasa panah/label, prop skor dan keadaannya, serta tampilan caption (huruf, warna, posisi % tinggi, kata per kartu).
6. Audio: loudness terintegrasi (ffmpeg loudnorm print), pola jeda, dan apakah ada musik di bawah narasi (lantai noise tinggi tanpa jeda = kemungkinan ada musik/efek; identitasnya tidak bisa dipastikan dari sini — catat sebagai batas analisis).

## Dokumen hasil

Simpan sebagai `videoNN-reference-analysis.md` di arsip produksi (`~/workspace/audits/` atau folder riset terkait), dengan bagian:

1. **Angka terukur**: resolusi, fps, durasi, jumlah kata, kata/detik, jumlah dan panjang kartu caption, jumlah cut, loudness, ada/tidaknya musik.
2. **Struktur beat**: tiap beat dengan timing, jumlah kata, dan fungsinya (hook, masalah, solusi, fakta mengejutkan, penutup) — fungsi ditulis dengan kata sendiri, bukan kutipan.
3. **Bahasa visual**: set, kamera, warna, karakter, label, gaya caption.
4. **Diambil / tidak diambil**: yang diambil hanya tata bahasa formatnya (durasi, pace, gaya caption, pola kamera, fungsi beat). Yang TIDAK diambil: kalimat, analogi khas, karakter, footage, audio, tata letak set.
5. **Implikasi produksi**: gaya caption (`cards` = 1–2 kata per kartu, atau `phrases` = frasa terisi kata per kata), hard cut atau satu gerakan kamera, durasi target, dan anggaran panjang skrip di bahasa target (Inggris: durasi × 2,7 kata; Indonesia: durasi × 6,3 suku kata).
6. **Batas analisis**: apa yang tidak bisa diukur dan apa yang hanya perkiraan, dengan rentang ketidakpastiannya.

## Aturan

- Kreator boleh disebut namanya sebagai sumber referensi; skripnya tidak ditulis ulang di dokumen mana pun. Kutipan bila benar-benar perlu hanya beberapa kata.
- Fakta di video referensi adalah petunjuk, bukan sumber. Video baru memakai fakta yang diverifikasi mandiri (lihat gerbang fact-check di skill `explainer-3d`).
- Kalau user hanya meminta analisis, berhenti di dokumen hasil dan ringkasannya. Produksi adalah wilayah skill `explainer-3d`.
