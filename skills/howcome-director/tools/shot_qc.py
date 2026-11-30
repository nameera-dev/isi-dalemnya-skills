#!/usr/bin/env python3
"""QC rakitan: ritme (dari ref_compare) + tekstur visual + gerak ambien.

Pakai:  python3 shot_qc.py video.mp4
Perlu ffmpeg + numpy. Baris [LULUS/GAGAL] memblokir upload; baris [TARGET+] adalah target MELEBIHI acuan
(hipotesis belum teruji A/B) dan hanya memberi peringatan.
"""
import os, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "ref-teardown", "tools"))
import ref_compare as rc  # noqa: E402

W, H, FPS = 90, 160, 10


def frames(path):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={FPS},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W, 3).astype(np.float32)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    path = sys.argv[1]
    dur = rc.duration(path)
    c = rc.cuts(path, 0.25)
    edges = [0.0] + c + [dur]
    shots = [b - a for a, b in zip(edges, edges[1:])]
    a = frames(path)
    g = a.mean(3)
    lum = g.mean((1, 2))
    mx, mn = a.max(3), a.min(3)
    sat = ((mx - mn) / (mx + 1e-3)).mean((1, 2))
    mask = np.ones(H, bool)
    mask[100:112] = False  # abaikan pita caption
    d = np.abs(np.diff(g, axis=0))[:, mask, :].mean((1, 2))
    secm = [np.median(d[i * FPS:(i + 1) * FPS]) for i in range(len(d) // FPS)]
    static_share = sum(1 for x in secm if x < 0.15) / max(1, len(secm))

    rate = len(shots) / dur
    rows = [
        ("LULUS", "shot/dtk", rate, "0.35-0.55", .35 <= rate <= .55),
        ("LULUS", "median shot", float(np.median(shots)), "1.5-3.0", 1.5 <= np.median(shots) <= 3.0),
        ("LULUS", "shot terpanjang", max(shots), "<=6.5", max(shots) <= 6.5),
        ("LULUS", "saturasi rata-rata", float(sat.mean()), "0.40-0.65 (acuan 0.50)", .40 <= sat.mean() <= .65),
        ("LULUS", "luma rata-rata", float(lum.mean()), "85-125 (acuan 103)", 85 <= lum.mean() <= 125),
        ("LULUS", "luma p10 (malam terbaca)", float(np.percentile(lum, 10)), ">=55 (acuan 70)", np.percentile(lum, 10) >= 55),
        ("TARGET+", "detik tanpa gerak global", static_share, "<=0.20 (acuan 0.34)", static_share <= .20),
    ]
    print(f"{path}: {dur:.1f} dtk, {len(shots)} shot")
    bad = 0
    for kind, name, val, need, ok in rows:
        tag = "LULUS" if ok else ("GAGAL" if kind == "LULUS" else "PERINGATAN")
        print(f"  [{tag}] {name:28s} {val:8.2f}   syarat {need}")
        bad += (not ok and kind == "LULUS")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
