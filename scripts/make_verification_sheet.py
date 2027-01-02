# -*- coding: utf-8 -*-
"""Lembar verifikasi penilai untuk 145 rekaman ekstraksi.

Dijalankan: python scripts/make_verification_sheet.py
Keluaran : data/extraction/verifikasi_ekstraksi_145.csv
           data/extraction/verifikasi_ekstraksi_145.md

Lembar diurutkan menurut prioritas QC (`qc_ekstraksi_145.csv`): rekaman abstrak
saja dan yang paling banyak flag lebih dulu. Penilai mengisi dua kolom terakhir:

  verifikasi_penilai : y       = disetujui apa adanya
                       koreksi = ada isian yang salah/dilengkapi (tulis di catatan_penilai)
                       ragu    = perlu dicek ulang ke sumber
                       t       = ditolak / tidak eligible
  catatan_penilai    : catatan singkat (wajib bila koreksi/ragu/t)

Setelah diisi: python scripts/apply_extraction_verification.py
"""
import csv
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXT = os.path.join(BASE, "data", "extraction")
CSV = os.path.join(EXT, "paket_ekstraksi_145.csv")
QC = os.path.join(EXT, "qc_ekstraksi_145.csv")
OUT = os.path.join(EXT, "verifikasi_ekstraksi_145.csv")
MD = os.path.join(EXT, "verifikasi_ekstraksi_145.md")

COLS = ["record_id", "judul", "tahun", "venue", "status_ekstraksi", "flag_qc",
        "model_dipakai", "jumlah_model", "bahasa_diuji", "domain_tugas",
        "jenis_manipulasi_prompt", "jumlah_prompt", "ukuran_efek_statistik",
        "temuan_utama", "keterbatasan", "relevansi_indonesia",
        "verifikasi_penilai", "catatan_penilai"]


def main():
    rows = {r["record_id"]: r for r in csv.DictReader(open(CSV, encoding="utf-8-sig", newline=""), delimiter=";")}
    qc = list(csv.DictReader(open(QC, encoding="utf-8-sig", newline=""), delimiter=";"))
    qc.sort(key=lambda x: int(x["urutan_prioritas"]))

    out = []
    for q in qc:
        r = rows[q["record_id"]]
        d = {c: r.get(c, "") for c in COLS}
        d["flag_qc"] = q["flag"]
        d["verifikasi_penilai"] = ""
        d["catatan_penilai"] = ""
        out.append(d)
    with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=COLS, delimiter=";")
        w.writeheader()
        w.writerows(out)

    md = ["# Lembar verifikasi penilai — 145 rekaman ekstraksi (urut prioritas QC)", "",
          "Sumber isian: `data/extraction/paket_ekstraksi_145.csv` (draf asisten). Isi kolom `verifikasi_penilai` "
          "di `verifikasi_ekstraksi_145.csv`: `y` (setuju), `koreksi`, `ragu`, atau `t` (tolak); tulis alasan di "
          "`catatan_penilai`. Lalu jalankan `python scripts/apply_extraction_verification.py`.", "",
          "| # | ID | Status | Flag QC | Model | Jumlah | Bahasa | Domain | Manipulasi | Jumlah prompt | Efek | Temuan |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, d in enumerate(out, 1):
        def c(v, n):
            v = (v or "-").replace("|", "/").replace("\n", " ")
            return v[:n - 1] + "…" if len(v) > n else v
        md.append("| " + " | ".join([
            str(i), d["record_id"], d["status_ekstraksi"].replace("draf_asisten ", ""),
            c(d["flag_qc"], 40), c(d["model_dipakai"], 60), d["jumlah_model"], d["bahasa_diuji"],
            c(d["domain_tugas"], 40), c(d["jenis_manipulasi_prompt"], 60), c(d["jumlah_prompt"], 40),
            c(d["ukuran_efek_statistik"], 50), c(d["temuan_utama"], 140),
        ]) + " |")
    md.append("")
    open(MD, "w", encoding="utf-8").write("\n".join(md))
    print("ditulis:", OUT, len(out), "baris")
    print("ditulis:", MD)


if __name__ == "__main__":
    main()
