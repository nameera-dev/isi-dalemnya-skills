#!/usr/bin/env python3
"""Naskah -> lembar sutradara shot-per-shot (CSV + tabel markdown).

Pakai:  python3 shot_planner.py script.txt [--target 95] [--out shotlist]
Format script.txt, satu baris = satu gambar:   S01|teks narasi|kata_kerja_tubuh
  - kata_kerja_tubuh wajib (menuang, menggali, memanjat, ...). Baris tanpa kata kerja = ditolak.
  - tag opsional di akhir teks: [JOKE] lelucon tunggal, [REVEAL] reveal nama asli, [SCORE] paksa prop skor.
Durasi per baris diperkirakan dari suku kata (Indonesia ~6,3 suku kata/dtk + jeda 0,25 dtk),
lalu diskalakan ke --target bila diberikan. Profil acuan: 0,43 shot/dtk, median 2,2 dtk, maks 6 dtk.
"""
import csv, re, sys, math

TYPES = ["wide", "topdown", "cross", "medium", "score"]
QUOTA = {"wide": .17, "topdown": .17, "cross": .17, "medium": .32, "score": .10}  # sisa 7% bebas
SHOT_S = 2.3     # rata-rata shot acuan
MAX_S = 6.0
BANNED = {"menatap", "berdiri", "melihat", "diam", "memandang", "menonton", "mengamati"}
ARROW = {"cross": "panah 2D-gradien (merah=panas, biru=dingin) masuk ke potongan"}


def syl(text):
    return max(1, len(re.findall(r"[aiueo]+", text.lower())))


def parse(path):
    rows = []
    for ln in open(path, encoding="utf-8"):
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        parts = [p.strip() for p in ln.split("|")]
        if len(parts) < 3 or not parts[2]:
            sys.exit(f"DITOLAK: baris tanpa kata kerja tubuh -> {ln[:60]}")
        if parts[2].lower() in BANNED:
            sys.exit(f"DITOLAK: '{parts[2]}' bukan kata kerja aksi (diorama diam) -> {ln[:60]}")
        tags = set(re.findall(r"\[(JOKE|REVEAL|SCORE)\]", parts[1]))
        text = re.sub(r"\s*\[(JOKE|REVEAL|SCORE)\]", "", parts[1])
        rows.append(dict(id=parts[0], text=text, verb=parts[2], tags=tags))
    return rows


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    rows = parse(sys.argv[1])
    target = float(sys.argv[sys.argv.index("--target") + 1]) if "--target" in sys.argv else None
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "shotlist"
    for r in rows:
        r["dur"] = syl(r["text"]) / 6.3 + 0.25
    total = sum(r["dur"] for r in rows)
    if target:
        k = target / total
        for r in rows:
            r["dur"] *= k
        total = target
    shots, t, prev, counts = [], 0.0, None, {k: 0 for k in TYPES}
    for r in rows:
        n = max(1, round(r["dur"] / SHOT_S))
        while r["dur"] / n > MAX_S:
            n += 1
        for i in range(n):
            d = r["dur"] / n
            frac = t / total
            # pilih jenis dengan defisit kuota terbesar, bukan sama dgn shot sebelumnya
            made = max(1, len(shots))
            def deficit(k):
                return QUOTA[k] - counts[k] / made
            order = sorted(TYPES, key=deficit, reverse=True)
            if "SCORE" in r["tags"] and i == 0:
                typ = "score"
            elif "JOKE" in r["tags"] and i == 0:
                typ = "wide"
            else:
                typ = next(k for k in order if k != prev)
            counts[typ] += 1
            prev = typ
            note = []
            if typ == "cross":
                note.append(ARROW["cross"])
            if typ == "score":
                note.append("prop skor: keadaan BERUBAH dari kemunculan sebelumnya")
            if "JOKE" in r["tags"] and i == 0:
                note.append("LELUCON TUNGGAL (papan teks fisik, wajib 55-65%%; sekarang %.0f%%)" % (frac * 100))
            if "REVEAL" in r["tags"] and i == 0:
                note.append("REVEAL nama asli sebagai papan nama (wajib >=80%%; sekarang %.0f%%)" % (frac * 100))
            if i == 0 and shots and int(t // 10) != int(shots[-1]["t0"] // 10):
                note.append("RE-HOOK (tiap ~10 dtk)")
            shots.append(dict(no=len(shots) + 1, line=r["id"], t0=t, t1=t + d, dur=d, type=typ,
                              verb=r["verb"], text=r["text"] if i == 0 else "(lanjutan)", note="; ".join(note)))
            t += d
    # peringatan gerbang
    warns = []
    jokes = [s for s in shots if "LELUCON" in s["note"]]
    if len(jokes) != 1:
        warns.append(f"lelucon harus tepat 1, ada {len(jokes)}")
    elif not (.55 <= jokes[0]["t0"] / total <= .65):
        warns.append("lelucon di luar 55-65%")
    rev = [s for s in shots if "REVEAL" in s["note"]]
    if rev and rev[0]["t0"] / total < .80:
        warns.append("reveal nama asli sebelum 80%")
    if counts["score"] < 3:
        warns.append(f"prop skor baru {counts['score']}x, minimal 3x (acuan 4-5x) — tambah [SCORE]")
    rate = len(shots) / total
    if not (.35 <= rate <= .55):
        warns.append(f"laju {rate:.2f} shot/dtk di luar 0,35-0,55")
    with open(out + ".csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["no", "baris", "mulai", "akhir", "dur", "jenis", "kata_kerja", "teks", "catatan"])
        for s in shots:
            w.writerow([s["no"], s["line"], f"{s['t0']:.1f}", f"{s['t1']:.1f}", f"{s['dur']:.1f}", s["type"], s["verb"], s["text"], s["note"]])
    with open(out + ".md", "w", encoding="utf-8") as f:
        f.write("| # | baris | t | jenis | kata kerja | catatan |\n|---|---|---|---|---|---|\n")
        for s in shots:
            f.write(f"| {s['no']} | {s['line']} | {s['t0']:.1f}-{s['t1']:.1f} | {s['type']} | {s['verb']} | {s['note']} |\n")
    print(f"{len(shots)} shot, {total:.0f} dtk, {rate:.2f} shot/dtk; komposisi {counts}")
    for w_ in warns:
        print("PERINGATAN:", w_)
    sys.exit(1 if warns else 0)


if __name__ == "__main__":
    main()
