"""Terapkan keputusan verifikasi manusia (semua 'y') pada paket tema inti.

Dijalankan: python scripts/apply_verification.py --decision y
- verifikasi_paket.csv        -> verifikasi_manusia = y, catatan_penilai
- screening_judul_abstrak.csv -> verifikasi_manusia = y untuk record_id yang ada di paket
- shortlist_prioritasA.csv    -> verifikasi_manusia = y untuk record_id yang ada di paket
- ringkasan_flow.txt          -> ditambah tahap 'lolos verifikasi judul-abstrak: 194'
"""
import argparse
import csv
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "data", "screening")
PAKET = os.path.join(OUT, "verifikasi_paket.csv")
SCREEN = os.path.join(OUT, "screening_judul_abstrak.csv")
SHORT = os.path.join(OUT, "shortlist_prioritasA.csv")
FLOW = os.path.join(OUT, "ringkasan_flow.txt")


def update(path, ids, decision, note):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    fields = list(rows[0].keys())
    n = 0
    for r in rows:
        if r["record_id"] in ids:
            r["verifikasi_manusia"] = decision
            r["catatan_penilai"] = note
            n += 1
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";")
        w.writeheader()
        w.writerows(rows)
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--decision", default="y", choices=["y", "t", "ragu"])
    ap.add_argument("--note", default="disetujui penulis; tanpa eksklusi tambahan (penilai tunggal)")
    args = ap.parse_args()

    with open(PAKET, encoding="utf-8-sig", newline="") as f:
        paket = list(csv.DictReader(f, delimiter=";"))
    ids = {r["record_id"] for r in paket}

    a = update(PAKET, ids, args.decision, args.note)
    b = update(SCREEN, ids, args.decision, args.note)
    c = update(SHORT, ids, args.decision, args.note)

    lines = open(FLOW, encoding="utf-8").read().rstrip("\n").split("\n")
    lines = [l for l in lines if not l.startswith("Lolos verifikasi judul-abstrak")]
    lines.append(f"Verifikasi manusia paket tema inti (penilai tunggal): {a} rekaman -> {args.decision}")
    lines.append(f"Lolos verifikasi judul-abstrak -> seleksi teks lengkap: {a} rekaman")
    open(FLOW, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"verifikasi_paket: {a} | screening: {b} | shortlist: {c}")
    print("\n".join(lines[-2:]))


if __name__ == "__main__":
    main()
