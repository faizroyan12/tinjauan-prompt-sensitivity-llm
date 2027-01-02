# -*- coding: utf-8 -*-
"""Pemeriksaan kualitas otomatis atas draf ekstraksi 145 rekaman.

Dijalankan: python scripts/qc_ekstraksi.py
Keluaran : data/extraction/qc_ekstraksi_145.md
           data/extraction/qc_ekstraksi_145.csv

Skrip ini HANYA menandai hal yang perlu dicek penilai lebih dulu (prioritas
verifikasi). Ia tidak mengubah berkas ekstraksi dan tidak menilai kebenaran isi.
"""
import csv
import os
import re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(BASE, "data", "extraction", "paket_ekstraksi_145.csv")
MD = os.path.join(BASE, "data", "extraction", "qc_ekstraksi_145.md")
OUT = os.path.join(BASE, "data", "extraction", "qc_ekstraksi_145.csv")

ABS_STATUS = "abstrak saja"


def flags_for(r):
    f = []
    rid = r["record_id"]
    cat = (r["catatan_penilai"] + " " + r["keterbatasan"]).lower()
    if ABS_STATUS in r["status_ekstraksi"]:
        f.append("abstrak_saja")
    if "non-studi-primer" in cat or "tidak eligible" in cat:
        f.append("kandidat_non_studi_primer")
    if "duplikat" in cat:
        f.append("kandidat_duplikat")
    if not r["ukuran_efek_statistik"].strip():
        f.append("efek_kosong")
    if not r["jumlah_prompt"].strip():
        f.append("jumlah_prompt_kosong")
    if r["jumlah_model"].strip().lower() in ("tidak jelas", "tidak disebut", "tidak disebut eksplisit", "tidak jelas di abstrak"):
        f.append("jumlah_model_tidak_jelas")
    if r["bahasa_diuji"].strip().startswith("Inggris (kemungkinan"):
        f.append("bahasa_tidak_pasti")
    if not r["doi"].strip():
        f.append("tanpa_doi")
    # angka besar tanpa satuan/konteks (efek berisi digit tetapi tidak ada satuan umum)
    ef = r["ukuran_efek_statistik"]
    if ef.strip() and re.search(r"\d", ef) and not re.search(r"%|pp|poin|persen|point|p\s*[<=>]|rho|r\s*=|d\s*=|z\s*=|CI|kali|x\b|kata|ms|detik", ef, re.I):
        f.append("efek_tanpa_satuan_jelas")
    return f


def main():
    rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig", newline=""), delimiter=";"))
    n = len(rows)
    for r in rows:
        r["_flags"] = flags_for(r)
        r["_n"] = len(r["_flags"])
        # prioritas verifikasi: lebih banyak flag & abstrak saja lebih dulu
        r["_prio"] = (0 if "abstrak_saja" in r["_flags"] else 1, -r["_n"], r["record_id"])

    cnt = Counter()
    for r in rows:
        for f in r["_flags"]:
            cnt[f] += 1
    bersih = [r["record_id"] for r in rows if not r["_flags"]]

    md = ["# QC otomatis draf ekstraksi — 145 rekaman", "",
          "Dihasilkan `scripts/qc_ekstraksi.py`. **Hanya penanda prioritas verifikasi** — bukan penilaian "
          "kebenaran. Isian ekstraksi tetap `draf_asisten` sampai penilai mengisi `verifikasi_penilai`.", "",
          "## Ringkasan flag", "", "| Flag | Rekaman |", "|---|---|"]
    for k, v in cnt.most_common():
        md.append(f"| {k} | {v} |")
    md += ["", f"Rekaman tanpa flag: **{len(bersih)}** — {', '.join(bersih) or '-'}", "",
           "## Daftar menurut prioritas verifikasi", "",
           "| # | ID | Status | Flag | Model | Jumlah model | Bahasa | Tema |",
           "|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(sorted(rows, key=lambda x: x["_prio"]), 1):
        md.append("| %d | %s | %s | %s | %s | %s | %s | %s |" % (
            i, r["record_id"], r["status_ekstraksi"].replace("draf_asisten ", ""),
            ", ".join(r["_flags"]) or "-", (r["model_dipakai"] or "-").replace("|", "/")[:70],
            r["jumlah_model"], (r["bahasa_diuji"] or "-")[:25],
            r["jenis_manipulasi"].replace("prompt sensitivity/variation", "PS")
             .replace("prompt robustness/perturbation", "PR")
             .replace("presupposition/false premise", "PRE")
             .replace("order/format", "OF").replace("framing", "FR")))
    md.append("")
    open(MD, "w", encoding="utf-8").write("\n".join(md))

    with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["record_id", "status_ekstraksi", "n_flag", "flag", "urutan_prioritas"])
        for i, r in enumerate(sorted(rows, key=lambda x: x["_prio"]), 1):
            w.writerow([r["record_id"], r["status_ekstraksi"], r["_n"], ",".join(r["_flags"]), i])
    print("ditulis:", MD)
    print("flag:", cnt.most_common())
    print("tanpa flag:", len(bersih))
    print("terbanyak flag:", [(r["record_id"], r["_flags"]) for r in sorted(rows, key=lambda x: -x["_n"])[:8]])


if __name__ == "__main__":
    main()
