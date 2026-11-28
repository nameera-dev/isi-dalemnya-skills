# Isi Dalemnya — Production Agent Skills

Skill agen produksi untuk channel YouTube **Isi Dalemnya** (@IsiDalemnya) — video penjelasan animasi 3D berbahasa Indonesia (1080×1920, 30fps).

Repo ini adalah cadangan resmi skill-skill produksi yang dipakai sehari-hari: riset → skrip → voiceover → scene Blender → render → finishing → gerbang QC → upload.

## Isi

| Skill | Fungsi |
|---|---|
| `skills/explainer-3d/` | Skill utama: workflow produksi explainer 3D end-to-end. Termasuk standar durasi 80–90 detik & hook kejadian (Bagian 1A), gerbang riset, gerbang still, dan aturan craft scene Blender. |
| `skills/ref-teardown/` | Bedah terukur video referensi kompetitor (frame-level visual audit, bukan cuma transkrip) sebagai bahan ATM (amati–tiru–modifikasi). |
| `skills/blender_explainer_build/` | Aturan pembangunan scene Blender untuk explainer (fondasi bersama, protagonis, kamera). |
| `skills/shorts_build_qc/` | Build + quality check Short cerita animasi 45–55 detik: caption, VO, dan cacat visual ditangkap sebelum publish. |

## Cara pakai

Setiap folder berisi `SKILL.md` (dan `skill.yaml` bila ada) dalam format skill Claude/Muse. Salin folder ke direktori skills agen (`custom-skills/`) untuk mengaktifkan.

## Catatan

- Standar produksi terkunci (finishing Remotion, gerbang audit bertanggal, aturan render Mac) dirujuk dari dalam SKILL.md masing-masing.
- Repo ini **private** — berisi resep produksi channel sendiri.
