# HOWCOME Director — Lembar Sutradara Shot-per-Shot

Skill sutradara untuk explainer 3D Isi Dalemnya. Tugasnya satu: mengubah naskah menjadi **lembar sutradara shot-per-shot** yang dikunci ke profil terukur video HOWCOME Yakhchal (`explainer-3d/references/howcome-yakhchal-spec.md`), lalu menambah tujuh pengungkit untuk **melebihi** acuan, bukan sekadar menyamainya. Skill ini dipakai SEBELUM VO dan scene dibuat; produksi tetap lewat `explainer-3d`, `blender_explainer_build`, dan `shorts_build_qc`.

Prinsip: video acuan bagus karena ritmenya (46 shot / 106 dtk), kejelasan (satu subjek besar per shot), dan sebab-akibat bertangga. Semua itu bisa diukur, jadi semua itu dijadikan gerbang, bukan nasihat.

## Alur

1. **Gerbang topik dan naskah** — ikuti `explainer-3d` Bagian 0–1A (skala rumah/tubuh, framing "kamu", tangga kausal, nama asli ditahan). Tidak diulang di sini.
2. **Tulis naskah dalam format planner**, satu baris = satu gambar: `S01|teks|kata_kerja_tubuh`. Kata kerja wajib aksi nyata (menuang, menggali, memanjat, memanggul). `menatap/berdiri/melihat/diam` DITOLAK planner — itu beat diorama. Tag di akhir teks: `[SCORE]` prop skor muncul, `[JOKE]` lelucon tunggal, `[REVEAL]` nama asli.
3. **Jalankan planner:**
   ```bash
   python3 skills/howcome-director/tools/shot_planner.py script.txt --target 95 --out shotlist
   ```
   Keluaran `shotlist.csv` + `shotlist.md`: nomor shot, waktu, jenis (wide / topdown / cross / medium / score), kata kerja, panah, penanda RE-HOOK tiap ±10 dtk, dan posisi lelucon/reveal dalam persen. Planner membagi shot ke ±2,3 dtk, menjaga kuota jenis shot, melarang dua jenis sama berturutan, dan memberi PERINGATAN (exit 1) bila: lelucon bukan tepat satu atau di luar 55–65%, reveal sebelum 80%, prop skor < 3 kali, atau laju di luar 0,35–0,55 shot/dtk. Perbaiki naskah/tag sampai bersih.
4. **Gerbang review user** — kirim `shotlist.md` + naskah final sebelum VO dibuat (aturan `explainer-3d` Bagian 1).
5. **Bangun** dengan `explainer-3d` mengikuti lembar itu; satu baris lembar = satu shot di Blender. Jangan menggabung dua shot jadi satu gerak kamera panjang.
6. **QC rakitan:**
   ```bash
   python3 skills/howcome-director/tools/shot_qc.py rakitan.mp4
   ```
   Baris GAGAL memblokir upload. Baris PERINGATAN adalah target melebihi acuan (lihat pengungkit 2) dan wajib dijawab di laporan, bukan diabaikan.
7. **Bandingkan visual:** contact sheet rakitan (1 frame / 3 dtk) di samping contact sheet acuan; nilai kejelasan subjek, kejenuhan palet, kepadatan set dressing.

## Tujuh pengungkit untuk melampaui acuan

Tiap pengungkit berasal dari ukuran nyata pada video acuan. Yang bertanda **(hipotesis)** belum terbukti menaikkan retensi: terapkan di satu video, catat hasil Studio, baru jadikan standar.

1. **Hook = kejadian di frame 0.** Acuan membuka dengan tokoh berdiri di ambang pintu (±0–1,6 dtk) dan baru gagal "es nya mana" di ±5–7 dtk. Kita: frame 0 sudah memperlihatkan aksi/kegagalan paradoks (mis. tokoh menuang air manis ke baskom di bawah terik) + overlay hook 1–3 kata. Selaras `explainer-3d` 1A.
2. **Lantai gerak ambien (hipotesis).** 32–34% detik acuan nyaris tanpa perubahan piksel global (kamera statis, hanya aksi kecil). Kita: setiap shot membawa gerak ambien — daun palem bergoyang, awan bergeser, debu/pasir tertiup, kain tokoh berkibar, bayangan bergeser pelan. Target: detik tanpa gerak global ≤ 20% (`shot_qc` memberi PERINGATAN bila lebih).
3. **Jangan jatuhkan energi sesudah lelucon.** Di acuan, 9 dari 12 detik pada 63–74 dtk (±59–70%, tepat sesudah papan lelucon) hampir tanpa gerak global. Kita: sesudah lelucon, langsung perubahan skala atau struktur baru (shot wide besar, bangunan berubah bentuk, potongan baru berpanah) pada 5 dtk pertama.
4. **Prop skor beranimasi, bukan hanya berganti nilai.** Acuan menampilkan termometer ±5 kali dengan nilai berbeda antar-shot. Kita: pada kemunculan ke-2 dan seterusnya, jarum BERGERAK di dalam shot (antisipasi + overshoot + ease), dan latarnya (siang/senja) ikut berubah. Satu prop, keadaan minimal 4 macam.
5. **Mikro-reveal visual tiap ±10 dtk.** Planner menandai RE-HOOK; isi tiap penanda dengan kejutan visual (benda muncul, skala berubah, panah berbalik arah), bukan sekadar kalimat baru.
6. **Audio berlapis (hipotesis).** Acuan tidak memakai musik bed (noise floor −inf di jeda). Kita: tetap tanpa musik, tapi tambah SFX pendek bertenaga rendah sinkron dengan potongan/panah/tik prop skor (±−22 LUFS di bawah VO −14 LUFS). Uji A/B satu video dengan dan tanpa SFX.
7. **Legibilitas caption terukur.** Acuan memakai putih polos di atas latar pasir yang sibuk. Kita: bayangan lembut + gradien gelap tipis di pita caption (±60–72% tinggi) bila latar di bawah teks terang; periksa dua frame terang per video. Tetap huruf kecil, ±65% tinggi, 1–3 kata per kartu.

## Aturan keras

- Tidak ada shot > 6,5 dtk; tidak ada dua shot berurutan dengan jenis sama; tidak ada baris tanpa kata kerja aksi.
- Satu lelucon (55–65%), satu reveal nama asli (≥80%), penutup menyatakan hasil ke "kamu" lalu catchphrase kanal terbaru (`explainer-3d` 1A).
- Angka dan nilai prop skor yang tampil tunduk pada tabel fact-check.
- Fakta, kalimat, karakter, dan tata letak set video acuan TIDAK disalin; hanya tata bahasa format (lihat `ref-teardown`).

## Laporan ke user

Kesimpulan dulu: hasil `shot_qc` (angka dan LULUS/GAGAL), baris PERINGATAN beserta alasan bila dibiarkan, pengungkit mana yang diuji sebagai hipotesis, dan apa yang belum bisa dicek (gerak belum ditonton manusia).
