"""Seleksi teks lengkap — cek ketersediaan teks lengkap untuk 194 rekaman yang lolos.

Dijalankan: python scripts/fulltext_availability.py
Masukan  : data/screening/verifikasi_paket.csv, data/search/openalex_*.json, data/search/arxiv_*.csv
Keluaran : data/screening/teks_lengkap_194.csv  (satu baris per rekaman yang lolos)
           data/screening/ringkasan_teks_lengkap.txt

Kolom `keputusan_teks_lengkap` (saran otomatis):
  tersedia_otomatis  = ada URL PDF/teks lengkap langsung (arXiv, OA, pdf_url)
  akses_lembaga      = OA tetapi hanya landing page/URL yang perlu dicek
  cari_manual        = tertutup / tidak ada URL teks lengkap
Kolom `verifikasi_manusia` dibiarkan kosong untuk diisi penilai setelah membuka teks lengkap.
"""
import csv
import glob
import json
import os
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEARCH = os.path.join(BASE, "data", "search")
OUT = os.path.join(BASE, "data", "screening")


def load_oa():
    d = {}
    for p in glob.glob(os.path.join(SEARCH, "openalex_*.json")):
        raw = json.load(open(p, encoding="utf-8"))
        for items in raw.values():
            for w in items:
                d[w.get("id")] = w
    return d


def main():
    paket = list(csv.DictReader(open(os.path.join(OUT, "verifikasi_paket.csv"), encoding="utf-8-sig", newline=""), delimiter=";"))
    oa = load_oa()
    ax = {}
    for p in glob.glob(os.path.join(SEARCH, "arxiv_*.csv")):
        for r in csv.DictReader(open(p, encoding="utf-8-sig", newline=""), delimiter=";"):
            ax[r["arxiv_id"]] = r

    rows = []
    for r in paket:
        source, sid = r["sumber"], r["id_sumber"]
        is_oa, oa_status, oa_url, pdf_url, has_fulltext = "", "", "", "", ""
        if source == "OpenAlex":
            w = oa.get(sid, {})
            o = w.get("open_access") or {}
            is_oa = "y" if o.get("is_oa") else "n"
            oa_status = o.get("oa_status") or ""
            oa_url = o.get("oa_url") or ""
            best = w.get("best_oa_location") or {}
            pdf_url = best.get("pdf_url") or ""
            has_fulltext = "y" if w.get("has_fulltext") else "n"
        else:
            a = ax.get(sid, {})
            oa_url = a.get("pdf_url", "")
            pdf_url = a.get("pdf_url", "")
            is_oa = "y" if pdf_url else "n"
            oa_status = "arxiv"
            has_fulltext = "y" if pdf_url else "n"

        if pdf_url or oa_url:
            kep = "tersedia_otomatis"
        elif is_oa == "y":
            kep = "akses_lembaga"
        else:
            kep = "cari_manual"
        rows.append({
            "record_id": r["record_id"], "judul": r["judul"], "tahun": r["tahun"],
            "venue": r["venue"], "tipe": r["tipe"], "doi": r["doi"],
            "sumber": source, "id_sumber": sid,
            "is_oa": is_oa, "oa_status": oa_status, "has_fulltext": has_fulltext,
            "oa_url": oa_url, "pdf_url": pdf_url,
            "keputusan_teks_lengkap": kep,
        })

    fields = list(rows[0].keys())
    with open(os.path.join(OUT, "teks_lengkap_194.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";")
        w.writeheader()
        w.writerows(rows)

    c = Counter(r["keputusan_teks_lengkap"] for r in rows)
    lines = [
        "SELEKSI TEKS LENGKAP (194 rekaman lolos verifikasi judul-abstrak)",
        f"tersedia_otomatis (ada URL PDF/teks lengkap) : {c.get('tersedia_otomatis', 0)}",
        f"akses_lembaga (OA, perlu dicek landing page) : {c.get('akses_lembaga', 0)}",
        f"cari_manual (tertutup / tanpa URL)           : {c.get('cari_manual', 0)}",
        "Sumber URL: arXiv (pdf_url) + OpenAlex open_access/best_oa_location.",
        "(Hasil uji HTTP URL ada di ringkasan_teks_lengkap.txt setelah check_urls.py dijalankan.)",
    ]
    open(os.path.join(OUT, "ringkasan_teks_lengkap.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
