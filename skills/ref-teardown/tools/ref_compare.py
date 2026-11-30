#!/usr/bin/env python3
"""Ukur ritme potongan + loudness sebuah video, bandingkan dengan profil acuan HOWCOME Yakhchal.

Pakai:  python3 ref_compare.py video.mp4 [--thr 0.25]
Perlu: ffmpeg + ffprobe. Exit code 1 bila ada metrik GAGAL (dipakai sebagai gerbang pra-render/pra-upload).

Profil acuan diukur 2026-11-30 dari "Kulkas Tanpa Listrik di Tengah Gurun" (HOWCOME), 720x1280, 106,1 dtk:
  46 shot, rata-rata 2,31 dtk, median 2,18 dtk, min 0,6, maks 6,0, 0,43 shot/dtk, -14,3 LUFS.
Ambang di bawah adalah pita toleransi di sekitar angka itu, bukan angka mutlak.
"""
import json, re, statistics as st, subprocess, sys


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", path])
    return float(json.loads(r.stdout)["format"]["duration"])


def cuts(path, thr):
    # showinfo hanya tercetak di level log info -> jangan pakai -v error
    r = run(["ffmpeg", "-nostats", "-i", path, "-vf", f"select='gt(scene,{thr})',showinfo", "-an", "-f", "null", "-"])
    return [float(x) for x in re.findall(r"pts_time:([0-9.]+)", r.stderr)]


def loudness(path):
    r = run(["ffmpeg", "-nostats", "-i", path, "-af", "loudnorm=print_format=json", "-f", "null", "-"])
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    if not m:
        return None, None
    j = json.loads(m.group(0))
    return float(j["input_i"]), float(j["input_tp"])


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    path = sys.argv[1]
    thr = float(sys.argv[sys.argv.index("--thr") + 1]) if "--thr" in sys.argv else 0.25
    dur = duration(path)
    c = cuts(path, thr)
    edges = [0.0] + c + [dur]
    shots = [b - a for a, b in zip(edges, edges[1:])]
    med, mean, mx, mn = st.median(shots), st.mean(shots), max(shots), min(shots)
    rate = len(shots) / dur
    long_share = sum(1 for s in shots if s > 4.0) / len(shots)
    lufs, tp = loudness(path)

    rows = []  # (nama, nilai, syarat, lulus)
    rows.append(("shot/dtk", rate, "0.35-0.55 (acuan 0.43)", 0.35 <= rate <= 0.55))
    rows.append(("median shot (dtk)", med, "1.5-3.0 (acuan 2.18)", 1.5 <= med <= 3.0))
    rows.append(("shot terpanjang (dtk)", mx, "<= 6.5 (acuan 6.0)", mx <= 6.5))
    rows.append(("porsi shot > 4 dtk", long_share, "<= 0.15", long_share <= 0.15))
    if lufs is not None:
        rows.append(("loudness LUFS", lufs, "-15.0..-13.0", -15.0 <= lufs <= -13.0))
        rows.append(("true peak dBTP", tp, "<= -1.0", tp <= -1.0))

    print(f"{path}\ndurasi {dur:.1f} dtk | {len(shots)} shot | rata-rata {mean:.2f} | min {mn:.2f}")
    bad = 0
    for name, val, need, ok in rows:
        print(f"  [{'LULUS' if ok else 'GAGAL'}] {name:24s} {val:8.2f}   syarat {need}")
        bad += 0 if ok else 1
    print("Catatan: deteksi scene cuma menangkap hard cut; gerak kamera mulus tidak terhitung (justru itu yang tidak dipakai acuan).")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
