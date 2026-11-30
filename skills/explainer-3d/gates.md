# Checklist Gerbang Bernomor — Explainer 3D (Isi Dalemnya)

Satu baris per gerbang: ID, yang diperiksa, alat/cara. Setiap audit gerbang memuat satu baris per ID dengan vonis **LULUS / GAGAL / N-A + alasan**; ID tanpa baris = GAGAL, dan produksi tidak boleh dinyatakan "lulus" tanpa tabel yang lengkap (aturan skill explainer-3d Bagian 4, adopsi usulan Claude 2026-11-30).

| ID | Gerbang | Yang diperiksa | Alat / cara |
|---|---|---|---|
| G-01 | Gerbang skrip | Tangga kausal + uji tukar, framing "kamu", beban konsep per baris, pembanding skala angka, 3 kandidat hook, peta re-hook + open loop, satu lelucon 55–65%, nama asli ditahan ≥ ±80%, urutan penutup terkunci + pagu penutup ≤ 12%, tabel fact-check | Paket skrip + review user |
| G-02 | Verifikasi VO | Transkrip ASR vs skrip baris per baris (jumlah kata, kata membentang jeda, kata terdengar beda + detiknya), kamus `~/workspace/pelafalan.json` diterapkan sebelum take 1, jeda dua tingkat, durasi vs target | faster-whisper + audit bertanggal |
| G-03 | Gerbang playblast | Animatic Workbench 540×960 + VO: ritme potong, obstruksi, sinkron aksi-ke-kata, protokol 3 detik pertama, potongan pada batas ucapan ≥ 85% | Playblast + `ref_compare.py` + full-watch tahap 1 |
| G-04 | Gerbang hook-first | 0–3,0 detik dirender preset Eevee final + VO + overlay Remotion + SFX hook; checklist protokol 3 detik pertama (Bagian 1A) | Render parsial + klip dan frame 0,0/1,0/2,0 dtk ke user |
| G-05 | Gerbang still | Still per beat + frame showcase + frame tengah-gerakan per beat aksi; checklist animasi 3A; material anti-zebra; horizon berlapis + perspektif atmosfer; luminansi figur–latar (metrik uji); kontak tangan–prop; zona aman 9:16 (peringatan) | Render still dari scene final |
| G-06 | Probe obstruksi | Raycast otomatis tiap frame ke-3, 5 titik (pusat + 4 sudut bbox subjek); GAGAL bila ≥ 2 dari 5 ray terhalang mesh non-whitelist > 0,2 detik berturut-turut | scene_check (probe raycast) |
| G-07 | Gerbang kemiripan ritme | Laju potong 0,35–0,55 shot/dtk, median shot 1,5–3,0 dtk, terpanjang ≤ 6,5 dtk, shot > 4 dtk ≤ 15%; contact sheet rakitan vs acuan | `skills/ref-teardown/tools/ref_compare.py` pada rakitan |
| G-08 | Pemindai frame pasca-render | Jumlah frame = durasi × 30; frame luma rata-rata < 8; ≥ 4 frame berturut nyaris identik di luar hold payoff tercatat; piksel magenta ≤ 0,01%; fireflies ≤ 20/frame; flicker temporal (metrik uji) | Pemindai frame (keluarga tooling scene_check) sebelum rakit |
| G-09 | Tes cerita tanpa suara | Peninjau buta (tanpa skrip/VO) merekonstruksi dari contact sheet 1 frame/1,5 dtk + frame tengah-gerakan: taruhan 3 detik pertama cocok hook, ≥ 75% langkah eskalasi cocok dan berurutan, keadaan akhir cocok | Contact sheet + audit bertanggal |
| G-10 | QC pra-upload | Full-watch rakitan; caption 0 overlap + diff kosakata vs skrip; loudness −14 ± 0,5 LUFS / TP ≤ −1,0 pada file final; watermark; durasi; deskripsi membawa sumber; `audio_cues.csv` lengkap; keterbacaan teks popup; cover frame + tes ukuran kecil; Rilis Perfect — nol cacat yang diketahui | Audit pra-upload bertanggal |
