# -*- coding: utf-8 -*-
"""Daftar referensi 145 rekaman paket ekstraksi (dari metadata OpenAlex/arXiv).

Dijalankan: python scripts/make_references.py
Keluaran : manuscript/referensi_145.md  (daftar referensi bernomor + record_id)
           manuscript/referensi_145.bib (BibTeX kasar untuk penyuntingan)

Catatan: penulis diambil dari `data/screening/records_unik.csv` (string ';'-separated,
urutan asli dari OpenAlex/arXiv). Sitasi ini BELUM diformat ketat menurut gaya jurnal
tertentu dan wajib diperiksa penulis (inisial, ejaan, tahun, venue).
"""
import csv
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UNIK = os.path.join(BASE, "data", "screening", "records_unik.csv")
CSV = os.path.join(BASE, "data", "extraction", "paket_ekstraksi_145.csv")
MD = os.path.join(BASE, "manuscript", "referensi_145.md")
BIB = os.path.join(BASE, "manuscript", "referensi_145.bib")


def authors_apa(s):
    parts = [p.strip() for p in (s or "").split(";") if p.strip()]
    if not parts:
        return "Tanpa penulis tercatat"
    if len(parts) > 7:
        return ", ".join(parts[:6]) + ", dkk."
    if len(parts) == 1:
        return parts[0]
    return ", ".join(parts[:-1]) + ", & " + parts[-1]


def bibkey(rid, authors, year):
    first = (authors or "anon").split(";")[0].strip()
    last = first.split()[-1] if first.split() else "anon"
    last = re.sub(r"[^A-Za-z]", "", last) or "anon"
    return f"{last}{year}_{rid}"


def main():
    unik = {x["record_id"]: x for x in csv.DictReader(open(UNIK, encoding="utf-8-sig", newline=""), delimiter=";")}
    rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig", newline=""), delimiter=";"))
    rows.sort(key=lambda r: (authors_apa(unik.get(r["record_id"], {}).get("penulis", "")).lower(), r["tahun"], r["judul"].lower()))

    md = ["# Referensi 145 rekaman paket ekstraksi", "",
          "Dibangkitkan oleh `scripts/make_references.py` dari metadata OpenAlex/arXiv (`records_unik.csv`). "
          "Format kasar (gaya APA-like); **wajib diperiksa** sebelum masuk naskah. ID rekaman (SRxxxx) dicantumkan "
          "di akhir agar dapat dilacak ke `data/extraction/paket_ekstraksi_145.csv`.", ""]
    bib = []
    for i, r in enumerate(rows, 1):
        rid = r["record_id"]
        u = unik.get(rid, {})
        pen = authors_apa(u.get("penulis", ""))
        yr = r["tahun"] or "t.t."
        judul = r["judul"].strip().rstrip(".")
        venue = (r["venue"] or "").strip()
        doi = (r["doi"] or "").strip()
        url = (r["teks_lengkap_url"] or "").strip()
        line = f"{i}. {pen} ({yr}). *{judul}*. {venue}."
        if doi:
            line += f" {doi}"
        elif url:
            line += f" {url}"
        line += f" [ID: {rid}]"
        md.append(line)
        bib.append("@misc{%s,\n  author = {%s},\n  title = {%s},\n  year = {%s},\n  howpublished = {%s},\n  doi = {%s},\n  url = {%s}\n}\n"
                   % (bibkey(rid, u.get("penulis", ""), yr), u.get("penulis", "").replace("; ", " and "), judul, yr, venue, doi.replace("https://doi.org/", ""), url))
    open(MD, "w", encoding="utf-8").write("\n".join(md) + "\n")
    open(BIB, "w", encoding="utf-8").write("\n".join(bib))
    print("ditulis:", MD, len(rows), "entri")
    print("ditulis:", BIB)


if __name__ == "__main__":
    main()
