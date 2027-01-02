# -*- coding: utf-8 -*-
"""Terapkan verifikasi penilai atas lembar ekstraksi ke paket_ekstraksi_145.csv.

Dijalankan: python scripts/apply_extraction_verification.py
Membaca  : data/extraction/verifikasi_ekstraksi_145.csv (kolom verifikasi_penilai, catatan_penilai)
Menulis  : data/extraction/paket_ekstraksi_145.csv
           -> verifikasi_penilai = nilai lembar (y/koreksi/ragu/t)
           -> catatan_penilai  = catatan lama + ' | VERIFIKASI <tanggal>: <catatan>' (bila catatan diisi)
Rekaman yang belum diisi di lembar tidak diubah. Skrip aman dijalankan berulang:
catatan VERIFIKASI lama diganti, bukan ditumpuk.
"""
import csv
import os
import re
from collections import Counter
from datetime import date

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXT = os.path.join(BASE, "data", "extraction")
PAKET = os.path.join(EXT, "paket_ekstraksi_145.csv")
LEMBAR = os.path.join(EXT, "verifikasi_ekstraksi_145.csv")
VALID = {"y", "koreksi", "ragu", "t"}
MARK = "VERIFIKASI "


def main():
    paket = list(csv.DictReader(open(PAKET, encoding="utf-8-sig", newline=""), delimiter=";"))
    fields = list(paket[0].keys())
    lembar = {r["record_id"]: r for r in csv.DictReader(open(LEMBAR, encoding="utf-8-sig", newline=""), delimiter=";")}
    today = date.today().strftime("%d %b %Y")
    changed = 0
    bad = []
    for r in paket:
        l = lembar.get(r["record_id"])
        if not l:
            continue
        v = (l.get("verifikasi_penilai") or "").strip().lower()
        note = (l.get("catatan_penilai") or "").strip()
        if v and v not in VALID:
            bad.append((r["record_id"], v))
            continue
        if not v:
            continue
        r["verifikasi_penilai"] = v
        base = r["catatan_penilai"]
        # buang catatan VERIFIKASI sebelumnya
        base = re.sub(r"\s*\|\s*" + MARK + r".*$", "", base).strip()
        if note:
            r["catatan_penilai"] = (base + f" | {MARK}{today}: {note}").strip(" |")
        else:
            r["catatan_penilai"] = base
        changed += 1
    with open(PAKET, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";")
        w.writeheader()
        w.writerows(paket)
    c = Counter(r["verifikasi_penilai"] or "(kosong)" for r in paket)
    print("diterapkan:", changed, "| nilai tidak valid:", bad)
    print(dict(c))


if __name__ == "__main__":
    main()
