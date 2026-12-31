"""Templat ekstraksi per rekaman (145 rekaman dengan URL teks lengkap HTTP ok).

Dijalankan: python scripts/make_extraction_pack.py
Masukan  : data/screening/teks_lengkap_194.csv, cek_url_194.csv, verifikasi_paket.csv,
           data/extraction/draf_ekstraksi_194.csv
Keluaran : data/extraction/paket_ekstraksi_145.csv     (semua kolom isian, kosong untuk penilai)
           data/extraction/paket_ekstraksi_145.md      (per rekaman: metadata + abstrak + URL + kolom isian)
           data/extraction/urutan_ekstraksi.txt        (prioritas baca)

Kosongkan = belum diekstrak. Nilai draf otomatis ditandai `(draf: ...)` dan tetap harus
diverifikasi dari teks lengkap.
"""
import csv
import os
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCR = os.path.join(BASE, "data", "screening")
EXTR = os.path.join(BASE, "data", "extraction")

FIELDS = ["record_id", "judul", "tahun", "venue", "tipe", "doi", "teks_lengkap_url", "sumber", "id_sumber",
          "jenis_manipulasi", "prioritas_baca",
          "model_dipakai", "jumlah_model", "bahasa_diuji", "domain_tugas",
          "jenis_manipulasi_prompt", "jumlah_prompt", "ukuran_efek_statistik",
          "temuan_utama", "keterbatasan", "relevansi_indonesia", "status_ekstraksi", "verifikasi_penilai", "catatan_penilai"]


def main():
    ft = {r["record_id"]: r for r in csv.DictReader(open(os.path.join(SCR, "teks_lengkap_194.csv"), encoding="utf-8-sig", newline=""), delimiter=";")}
    cek = {r["record_id"]: r for r in csv.DictReader(open(os.path.join(SCR, "cek_url_194.csv"), encoding="utf-8-sig", newline=""), delimiter=";")}
    vp = {r["record_id"]: r for r in csv.DictReader(open(os.path.join(SCR, "verifikasi_paket.csv"), encoding="utf-8-sig", newline=""), delimiter=";")}
    dr = {r["record_id"]: r for r in csv.DictReader(open(os.path.join(EXTR, "draf_ekstraksi_194.csv"), encoding="utf-8-sig", newline=""), delimiter=";")}

    rows = []
    for rid, r in ft.items():
        c = cek.get(rid, {})
        if c.get("cek_url_ok") != "y":
            continue
        d = dr.get(rid, {})
        v = vp.get(rid, {})
        # prioritas baca: artikel/prosiding peer-review + topik inti + tahun terbaru
        pri = "1" if r["tipe"] in ("article", "conference-paper", "book-chapter") else "2"
        if r["tipe"] in ("preprint", "other", "report", "dissertation", "peer-review"):
            pri = "2" if (v.get("tema_inti") or "").startswith(("framing", "prompt sensitivity")) else "3"
        rows.append({
            "record_id": rid, "judul": r["judul"], "tahun": r["tahun"], "venue": r["venue"], "tipe": r["tipe"],
            "doi": r["doi"], "teks_lengkap_url": c.get("url", ""), "sumber": r["sumber"], "id_sumber": r["id_sumber"],
            "jenis_manipulasi": v.get("tema_inti", ""),
            "prioritas_baca": pri,
            "model_dipakai": "", "jumlah_model": "", "bahasa_diuji": "", "domain_tugas": "",
            "jenis_manipulasi_prompt": "", "jumlah_prompt": "", "ukuran_efek_statistik": "",
            "temuan_utama": "", "keterbatasan": "", "relevansi_indonesia": "",
            "status_ekstraksi": "belum", "verifikasi_penilai": "", "catatan_penilai": "",
            "_draf_model": d.get("model", ""), "_draf_bahasa": d.get("bahasa", ""),
            "_draf_domain": d.get("domain_tugas", ""), "_draf_jumlah_prompt": d.get("jumlah_prompt_disebut", ""),
            "_draf_efek": d.get("ukuran_efek_disebut", ""), "_abstrak": v.get("abstrak", ""),
        })

    rows.sort(key=lambda x: (x["prioritas_baca"], x["tahun"], x["record_id"]))
    with open(os.path.join(EXTR, "paket_ekstraksi_145.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS + ["_draf_model", "_draf_bahasa", "_draf_domain", "_draf_jumlah_prompt", "_draf_efek"], delimiter=";", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    md = ["# Paket ekstraksi teks lengkap — 145 rekaman (HTTP ok)",
          "",
          "Isi kolom pada `paket_ekstraksi_145.csv`. Nilai draf otomatis (italic) hanya petunjuk dari judul+abstrak — "
          "verifikasi ulang dari teks lengkap. `temuan_utama` dan `keterbatasan` wajib diisi penilai.",
          "",
          "Urutan baca: prioritas 1 (artikel/prosiding), 2 (preprint relevan), 3 (preprint lain).",
          ""]
    for i, r in enumerate(rows, 1):
        md += [f"## {i}. {r['judul']}",
               f"`{r['record_id']}` · {r['tahun']} · {r['venue'][:60] or '-'} · {r['tipe']} · prioritas {r['prioritas_baca']} · tema: {r['jenis_manipulasi'] or '-'}",
               f"- DOI: {r['doi'] or '-'}",
               f"- Teks lengkap: {r['teks_lengkap_url']}",
               f"- *Draf: model={r['_draf_model']}; bahasa={r['_draf_bahasa']}; domain={r['_draf_domain']}*",
               f"- Abstrak: {(r['_abstrak'] or '-')[:600]}",
               "- Isian: model_dipakai = ___ | jumlah_model = ___ | bahasa_diuji = ___ | domain_tugas = ___ | "
               "jenis_manipulasi_prompt = ___ | jumlah_prompt = ___ | ukuran_efek = ___ | "
               "temuan_utama = ___ | keterbatasan = ___ | relevansi_indonesia = y/t",
               ""]
    open(os.path.join(EXTR, "paket_ekstraksi_145.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")

    c5 = Counter(r["prioritas_baca"] for r in rows)
    lines = [f"Paket ekstraksi: {len(rows)} rekaman (URL teks lengkap HTTP ok).",
             f"  prioritas 1 (artikel/prosiding) : {c5.get('1', 0)}",
             f"  prioritas 2 (preprint relevan)    : {c5.get('2', 0)}",
             f"  prioritas 3 (preprint lain)       : {c5.get('3', 0)}",
             "Berkas: paket_ekstraksi_145.csv (isian), paket_ekstraksi_145.md (baca), urutan_ekstraksi.txt ini."]
    open(os.path.join(EXTR, "urutan_ekstraksi.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
