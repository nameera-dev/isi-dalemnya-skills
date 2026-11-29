# Explainer 3D — Produksi Video Penjelasan Animasi 3D (Isi Dalemnya)

Workflow produksi video explainer 3D vertikal (1080×1920, 30fps) untuk channel Isi Dalemnya, ditulis sendiri untuk tumpukan alat kita: riset → skrip → VO AI Studio → timing kata → scene Blender Python → render di Mac user → rakit + caption + watermark → gerbang QC → arsip.

Diadaptasi dari ide workflow publik David Alfa Sunarna (repo `3d-engineering-video-claude-skills`, GPL-3.0) — urutan kerja dan konsep pemeriksanya — tetapi semua kode dan teks di sini versi kita; tidak ada komponen Higgsfield: VO tetap AI Studio, render tetap Mac user.

Prinsip inti: **setiap gerakan mengikuti timing kata narasi.** Urutan kerja tidak bisa ditukar: skrip, suara, timing kata, scene, render.

## 0. Gerbang riset (wajib, sebelum produksi)

- Topik harus lolos research gate: ATM dari konten terbukti di niche (frame-level visual audit referensi, bukan cuma ASR — pakai skill `ref-teardown`) atau topik trending yang cocok dengan format channel.
- Baca `~/workspace/audits/LESSONS.md` SEBELUM menulis scene apa pun. Setiap cacat yang pernah ditemukan wajib dicek ulang di produksi ini.
- Simpan semua audit sebagai file bertanggal di `~/workspace/audits/`.

## 1. Skrip

- Satu baris = satu gambar yang berubah di layar. Format kerja: `S01|teks`. Kalimat panjang dipecah di koma.
- Angka ditulis sebagai kata ("lima puluh ton"), singkatan ditulis seperti dibaca. Alasan teknis: deretan digit dibaca sebagai beberapa kata sehingga caption dan timing kata tidak bisa dicocokkan.
- Estimasi durasi SEBELUM buat VO: Inggris ≈ jumlah kata / 2,7 detik; Indonesia ≈ jumlah suku kata / 6,3 detik; tambah ±2 detik. **Target format 80–90 detik** (standar 2026-11-28, lihat Bagian 1A). Kalau jauh lebih panjang, laporkan estimasinya dan usulkan baris yang dipotong — jangan memotong skrip user tanpa izin.
- Fact-check setiap angka dan klaim sebab-akibat dengan sumber primer/institusional. Tabel: klaim | sumber | penyederhanaan yang dipilih. Angka dari video referensi adalah petunjuk, bukan sumber.
- Angka hanya boleh tampil di layar kalau ada di tabel fact-check; kalau tidak ada angka terverifikasi, pakai label tanpa angka.
- Rancangan visual per baris: apa yang terlihat, apa yang bergerak. Satu set (lokasi) untuk seluruh video, sisi potongan (cutaway) menghadap kamera.
- **Gerbang review user:** kirim skrip final baris per baris + rencana visual singkat sebelum VO dibuat. Produksi sebelumnya membuktikan: deviasi hook dan salah ucap yang lolos review akan terkirim ke video final.

## 1A. Standar durasi & hook (2026-11-28, dari riset pesaing + data Studio sendiri — LESSONS #56)

- **Durasi target 80–90 detik.** Semua pemenang niche berjalan 70–115 detik (HOWCOME median ±1:37; nol video November-nya di bawah 1:14). Format lama 45–55 detik DITINGGALKAN. Yang menentukan bukan panjangnya, melainkan **kepadatan eskalasi**: ±8–9 langkah eskalasi yang berbeda jenis, re-hook/reveal kecil tiap ±10 detik, mini-reveal di ±50% durasi. Durasi panjang dengan jumlah beat yang sama = molor (pola guardrail, APV 34%) dan dilarang.
- **Hook = KEJADIAN, bukan klaim.** Frame 1 wajib menampilkan kejadian yang terlihat: aksi paradoks atau cara yang salah gagal lebih dulu (pola pesaing: membanjiri rumah sendiri "ON PURPOSE"; cara salah selalu ditampilkan gagal sebelum cara benar). S01 ditulis sebagai narasi atas kejadian itu, bukan kalimat pernyataan hasil. Overlay teks hook 1–3 kata kapital di frame pertama (dirender di finishing). Kartu pernyataan TIDAK lagi menjadi hook utama. Bukti internal: stayed-to-watch genteng (50 dtk) 58,7% vs guardrail (75 dtk) 57,4% — nyaris identik; swipe diputuskan di detik pertama.
- Judul menamai kejadian/kontradiksi yang terlihat di hook, bukan sekadar topiknya.
- Video yang sudah jadi dengan standar lama boleh tayang sebagai baseline data; produksi baru tidak boleh kembali ke standar lama tanpa keputusan user.

## 2. VO dan timing kata

- VO dibuat di Google AI Studio (akun sesuai aturan fallback kuota yang berlaku). Dengarkan hasilnya — kata yang salah ucap harus ketahuan di sini, bukan setelah render.
- Proses VO: rapatkan jeda (hening > 0,28 dtk dipangkas ke ±0,32 dtk) dan atur tempo supaya pas ke target durasi; jangan menerima take yang > 5 detik di atas target tanpa keputusan user (terima / take baru / potong baris). Maksimal 2 take tanpa bertanya.
- Timing kata dari faster-whisper (Mac bila tersedia, kalau tidak venv VM): simpan sebagai daftar segmen berisi kata + waktu mulai/akhir per kata.
- **Verifikasi transkrip vs skrip (wajib, simpan sebagai audit bertanggal):** jumlah kata cocok, tidak ada kata yang membentang melewati jeda, daftar selisih hanya beda ejaan. Kata yang terdengar beda dicatat dengan detiknya untuk laporan akhir. Setelah scene mulai ditulis, JANGAN jalankan transkripsi ulang — hasilnya bisa bergeser ±0,2 detik antar-run.

## 3. Scene (Blender Python)

- Mulai dari fondasi bersama (`common.py` di folder produksi lane terkait) — rumah, karakter manekin, kalender, strata, material prosedural. Jangan bangun ulang yang sudah ada.
- **Protagonis dulu:** karakter harus sudah ada dan berpose di beat-beat kunci sebelum render panjang apa pun dimulai. Video yang hanya menampilkan bangunan adalah scope yang terbuang.
- **DILARANG merakit karakter/hewan/objek hero dari primitif mentah** (bola/kerucut/silinder/kubus yang diskala lalu ditempel — hasilnya terbaca mainan blobby di close-up dan GAGAL di gerbang still). Yang kita bangun sendiri wajib DIMODELKAN: lofting parametrik mengikuti spine, profil ekstrusi, pita melengkung berlapis, mesh yang diedit dengan bevel/subdivision secukupnya. Acuan terbukti: Ayam v2 (`ayam_v2_builder.py`, aset permanen di library) — badan satu loft utuh, leher-kepala satu loft kurva-S, jengger ekstrusi bergerigi, ekor kipas pita berlapis, kaki berjari bercakar, plus pivot kepala/sayap/ekor untuk animasi. Primitif hanya boleh sebagai bahan awal yang kemudian diedit, bagian kecil yang memang berbentuk itu (mata, telur), atau dressing latar non-hero. Setiap karakter buatan sendiri dinilai dari still close-up di gerbang sebelum masuk scene.
- Aturan kamera (LESSONS #26): kamera kita mengarah lurus +Y tanpa look-at, jadi **sumbu x kamera harus sejajar sumbu x subjek** (selisih ≤ ±0,15 untuk makro, ≤ ±0,3 untuk medium). Hitung perataannya secara aritmetika SEBELUM render, bukan sesudah melihat frame gagal.
- Kamera selalu bergerak (minimal 2 keyframe), roll ≤ ±2°. Karakter menghadap kamera kecuali beat memang menuntut sebaliknya. Beat aksi: ≥ 60% close-up/makro dengan DOF f/2.0–2.8.
- Setiap objek animasi wajib punya keyframe awal di frame kemunculannya — nilai dari scene lain bisa bocor masuk (kasus ember scene03). Sembunyikan objek dengan menenggelamkan atau skala semua sumbu; skala satu sumbu menyisakan lembaran terlihat.
- Prop genggam kecil yang tidak terbaca dari kamera render lebih baik dihapus daripada dipaksakan (LESSONS #27, kasus teko).
- **Beat gelap/malam wajib punya sumber cahaya tetap DI DALAM frame di lokasi aksi** (LESSONS #58, pola lampu beat tikus kandang v4 yang terbukti terbaca vs pendekatan biawak yang tertelan gelap): lampu halaman/lampu kerja yang masuk akal secara cerita, tidak ter-parent ke tokoh yang keluar frame. Kegelapan tidak boleh menelan subjek — subjek beat malam harus terbaca jelas di still gate, dan rentang frame beat malam/gelap wajib diukur luminansinya sebelum gate (frame dengan subjek tak terbaca = gate GAGAL, bukan catatan).
- **Lingkungan wide tidak boleh terasa "diorama di pulau"** (LESSONS #58): latar belakang wide harus terbaca DARATAN/pekarangan — pagar + vegetasi/pepohonan berlapis sampai horizon, palet hijau-cokelat; pita horizon biru gelap mirip laut = cacat. Wide wajib ber-dressing (beberapa pohon bervariasi, semak, batu, tumpukan kayu/jerami, ember/perkakas — tersebar wajar, tidak menutupi aksi) dan tanah halaman wajib bervariasi tekstur/warna, bukan satu bidang rata polos. Ini penegasan terukur dari LESSONS #51.

## 3A. Standar animasi & 3D kelas HOWCOME (2026-11-29 — LESSONS #63)

Acuan: video Yakhchal HOWCOME (bedah frame di `~/workspace/howcome-yakhchal/`) — manekinnya memerankan SEMUA langkah (berlutut menggapai es, menuang, memanjat, tidur, menggigil), lingkungannya bertekstur dan berlapis sampai horizon, dan satu termometer tampil berulang dengan angka berubah sebagai alat re-hook. Jarak kualitas kita dari dia bukan di alat (sama-sama Blender) melainkan di kerajinan gerak. Aturan di bawah ini GERBANG TERUKUR dengan pola yang sama seperti aturan anti-primitif di Bagian 3 — bukan nasihat: brief produksi wajib memuat buktinya, gerbang still dan gerbang pra-render memeriksanya satu per satu, dan pelanggaran = GAGAL.

- **Peta kata kerja per baris (wajib ada di brief produksi):** setiap baris `Sxx` dipetakan ke SATU kata kerja tubuh yang terlihat di layar (menuang, memanjat, menggali, mengangkat, tidur, menggigil, menyapu, …). Baris yang hanya bisa dipetakan ke "tokoh berdiri/menatap" atau "kamera menatap bangunan" = baris GAGAL — tulis ulang barisnya atau rancang aksinya sebelum VO dan scene dibuat. Tidak ada beat diorama diam.
- **Prinsip animasi wajib di aksi hero:** (a) antisipasi — gerakan persiapan berlawanan arah ≥3 frame sebelum aksi utama; (b) follow-through/overshoot di akhir gerak; (c) kurva ease (Bezier) pada gerak kamera dan objek hero — interpolasi LINEAR dilarang untuk keduanya; (d) gerakan sekunder untuk setiap proses tak terlihat yang disebut VO (panas, udara, air, asap): partikel/panah/garis aliran yang BERGERAK di dalam scene, bukan hanya diceritakan; (e) mikro-gerak idle (napas, ayunan kecil, kain/daun/ranting bergerak) pada tokoh dan set yang nominalnya diam — tidak boleh ada rentang >1 detik di mana tidak ada apa pun yang bergerak di frame.
- **Disiplin kamera terukur:** shot berganti ATAU kamera bergerak bermakna (push-in, pan, tracking mengikuti aksi) paling lambat tiap 4 detik; tidak boleh ada rentang >4 detik dengan kamera statis dan subjek statis sekaligus. Kuota jenis shot per video 80–90 detik: ≥1 wide establishing, ≥1 top-down, ≥1 cross-section/potongan bila topiknya struktur/bangunan — di luar syarat ≥60% close-up/makro untuk beat aksi di Bagian 3. Dua shot berurutan tidak boleh memakai sudut + jarak yang sama.
- **Waktu harus terlihat berjalan:** bila skrip melintasi jam, hari, atau musim, perubahannya WAJIB divisualkan — elevasi matahari/siklus siang–malam yang dikeyframe (key di node Sky Texture, bukan soket input), bayangan yang bergeser, atau penanda kalender/musim. Lompatan siang→malam tanpa transisi visual = cacat kontinuitas.
- **Prop pengukur berulang:** bila topik punya besaran kunci (suhu, tinggi, tekanan, volume, berat), rancang sejak brief SATU prop penunjuk angka (termometer, penggaris ukur, timbangan, manometer) yang tampil ≥3 kali dengan nilai BERUBAH mengikuti eskalasi — prop ini alat re-hook visual (pola termometer HOWCOME). Angka yang tampil di prop tetap tunduk pada tabel fact-check Bagian 1.
- **Eskalasi harus terlihat beda:** tiap langkah eskalasi wajib menghadirkan minimal satu dari: struktur baru, material baru, atau jenis shot yang belum dipakai di langkah sebelumnya. Eskalasi yang hanya mengulang visual langkah sebelumnya dengan VO baru = GAGAL.
- **Kepadatan & tekstur (penegasan, bukan aturan baru):** interior berfurnitur, material hero bertekstur, lingkungan berlapis sampai horizon — sudah diatur di Bagian 3 dan LESSONS #51/#58; di gerbang, ketiganya dinilai bersama checklist Bagian 3A ini, tidak terpisah.
- **Gerbang still diperluas — frame tengah-gerakan:** selain still pose per beat, gerbang wajib menilai SATU frame TENGAH-GERAKAN per beat aksi (diambil di ±50% rentang frame aksinya): anggota tubuh harus terbaca di posisi transisi dan/atau objek sekunder terbaca tertinggal/mengalir. Frame tengah yang terbaca sebagai pose diam = beat itu diorama = GAGAL. Checklist animasi per beat aksi (antisipasi ada / ease bukan linear / gerak sekunder ada / idle hidup / kata kerja sesuai peta baris) dicentang satu per satu di audit gerbang.

## 4. Gerbang pemeriksa scene (tanpa render, wajib)

- Jalankan pemeriksa kita pada SETIAP file scene yang berubah, sebelum masuk antrean render:

```bash
# di Mac, dari folder produksi
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup \
  --python tools/scene_check.py -- sceneXX.py
```

- Pemeriksa (`~/workspace/tile-blender/tools/scene_check.py`, salinan di Mac sefolder produksi) menyapu semua frame tanpa render dan melaporkan: loncatan kamera antar-frame, kilatan objek 1–2 frame, objek hilang-lalu-muncul lagi (re-entry), dan loncatan skala > 0,5 dalam 1 frame (indikasi keyframe hilang — kilatan biasanya tertangkap di sini karena rampa Bezier melebarkan jendela visibilitasnya).
- Perbaiki semua temuan yang bukan disengaja SEBELUM render. Untuk gerak dengan batas fisik (katup tidak boleh menembus piston, arah putar mesin), tulis pemeriksa kecil khusus di folder job.
- Setelah itu: still QC berlapis (stills di detik beat + motion strip 5–7 frame di sekitar pergantian objek), dinilai dari gambarnya, bukan dari log. Plus frame tengah-gerakan per beat aksi dan checklist animasi Bagian 3A — keduanya syarat lulus gerbang, bukan pelengkap.

## 5. Render dan rakit

- Render di Mac user lewat antrean job yang sudah ada (runner + caffeinate, detached). Monitor hanya dari hitungan frame dan isi folder job — JANGAN pernah memakai pola pgrep yang mengandung string perintah Blender di baris perintah monitor (LESSONS #25, deadlock).
- Kalau user menutup laptop: laporkan persis scene mana yang selesai dan mana yang masih antre, lanjutkan saat Mac kembali tanpa bertanya ulang.
- Rakit: frame → MP4 senyap (crf 18, lanczos 1080×1920), audio master dari VO terproses, caption dibakar di VM (ffmpeg Mac tidak punya libass).
- Caption: frasa per potongan napas (putus di jeda ASR > 0,22 dtk atau maks 3 kata, tidak pernah memotong di tengah frasa dan tidak pernah melewati batas segmen), reveal progresif kata per kata, audit tumpang-tindih wajib mencetak 0. Diff kosakata caption terhadap skrip sebelum dibakar (LESSONS #20).
- Watermark sesuai standar channel (Isi Dalemnya: hybrid badge 84px 75% + teks @IsiDalemnya, kanan atas, durasi penuh).
- Loudness target ± −14 LUFS, true peak ≤ −1 dBTP.

## 6. Gerbang QC pra-upload

- Tonton penuh video rakitan (full-watch), bukan cuma still — still yang lolos satu per satu bisa tetap terlihat seperti mainan saat digabung.
- Cek: caption 0 overlap, sampel frame di momen caption padat, loudness, durasi, watermark, dan batas fakta di metadata (judul/deskripsi/komentar tidak menyajikan dramatisasi sebagai fakta literal).
- **VO referensi tidak pernah boleh ikut ter-upload** — video uji yang memakai audio referensi wajib diganti VO sendiri sebelum publik.
- **GERBANG RILIS PERFECT (aturan user, 2026-11-29 — LESSONS #59):** video TIDAK dirilis dengan cacat visual yang sudah diketahui, sekecil apa pun dan sedekat apa pun slot tayangnya. Cacat yang teridentifikasi di review wajib direvisi dan lulus review ulang dulu; "tayang saja, jadi pelajaran" BUKAN vonis yang sah. Tekanan jadwal tidak menurunkan standar — yang digeser jadwalnya, bukan kualitasnya.

## 7. Laporan dan arsip

Laporan ke user, kesimpulan dulu:

- File final + durasi + suara yang dipakai, dan biaya (kredit/waktu) per item bila ada.
- Yang sudah dicek: hasil pemeriksa scene, scan frame, format, loudness, md5, sinkron caption.
- Yang TIDAK bisa gw cek: audio belum didengarkan manusia dan gerak belum ditonton manusia sampai user menontonnya — cantumkan kata-kata yang terdengar beda oleh ASR beserta detiknya supaya user tahu harus mendengarkan di mana.
- Yang tidak dibuat: musik/SFX bila memang tidak termasuk scope.

Arsip per video: catatan produksi bertanggal (hasil, angka terukur, deviasi dari rencana, pelajaran) di `~/workspace/audits/`, dan folder job berisi job env, `script.txt`, timing kata, file scene, contact sheet QC, dan README singkat. Pelajaran umum baru diusulkan masuk ke `~/workspace/audits/LESSONS.md`.
