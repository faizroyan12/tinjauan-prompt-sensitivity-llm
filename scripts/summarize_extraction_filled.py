# -*- coding: utf-8 -*-
"""Ringkasan baca untuk rekaman yang sudah terisi ekstraksi (status != 'belum').

Dijalankan: python scripts/summarize_extraction_filled.py
Keluaran : data/extraction/ringkasan_ekstraksi_terisi.md
"""
import csv
import os
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(BASE, "data", "extraction", "paket_ekstraksi_145.csv")
MD = os.path.join(BASE, "data", "extraction", "ringkasan_ekstraksi_terisi.md")


def main():
    rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig", newline=""), delimiter=";"))
    filled = [r for r in rows if r["status_ekstraksi"] != "belum"]
    c = Counter(r["status_ekstraksi"] for r in rows)

    def cell(v):
        v = (v or "").replace("|", "/").replace("\n", " ").strip()
        return v if v else "-"

    md = ["# Ringkasan ekstraksi terisi — 145 rekaman", "",
          "Sumber: `data/extraction/paket_ekstraksi_145.csv` (satu baris per rekaman). "
          "Tabel ini hanya alat baca; angka dan nama model adalah **draf asisten** dan tetap wajib diverifikasi penilai.", "",
          "## Status", "", "| Status | Jumlah |", "|---|---|"]
    for k, v in c.most_common():
        md.append(f"| {k} | {v} |")
    md += ["", f"Terisi {len(filled)} / {len(rows)}; belum {len(rows) - len(filled)}.", "",
           "## Daftar terisi (urut prioritas baca)", "",
           "| # | ID | Tahun | Venue | Tipe | Status | Model | Jumlah model | Bahasa | Domain | Jenis manipulasi prompt | Jumlah prompt | Ukuran efek | Temuan utama | Keterbatasan | Relevansi ID |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    filled.sort(key=lambda r: (r["prioritas_baca"], r["record_id"]))
    for i, r in enumerate(filled, 1):
        md.append("| " + " | ".join([
            str(i), r["record_id"], cell(r["tahun"]), cell(r["venue"])[:60], cell(r["tipe"]),
            cell(r["status_ekstraksi"]), cell(r["model_dipakai"]), cell(r["jumlah_model"]),
            cell(r["bahasa_diuji"]), cell(r["domain_tugas"]), cell(r["jenis_manipulasi_prompt"]),
            cell(r["jumlah_prompt"]), cell(r["ukuran_efek_statistik"]), cell(r["temuan_utama"]),
            cell(r["keterbatasan"]), cell(r["relevansi_indonesia"]),
        ]) + " |")
    md.append("")
    open(MD, "w", encoding="utf-8").write("\n".join(md))
    print("ditulis:", MD, "| baris terisi:", len(filled))


if __name__ == "__main__":
    main()
