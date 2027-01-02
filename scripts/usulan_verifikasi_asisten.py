# -*- coding: utf-8 -*-
"""Usulan penilaian ASISTEN untuk lembar verifikasi (menunggu verifikasi penilai).

Dijalankan: python scripts/usulan_verifikasi_asisten.py
Mengisi  : data/extraction/verifikasi_ekstraksi_145.csv
           kolom verifikasi_penilai (y / koreksi / ragu / t) + catatan_penilai
           berdasarkan verifikasi asisten vs sumber (verifikasi_asisten_145.csv)
           dan keputusan kandidat non-studi-primer / duplikat.
Lalu     : python scripts/apply_extraction_verification.py

Semua nilai adalah USULAN ASISTEN, bukan verifikasi penilai manusia.
Penilai tetap harus meninjau dan boleh menimpa nilai.
"""
import csv
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXT = os.path.join(BASE, "data", "extraction")
LEMBAR = os.path.join(EXT, "verifikasi_ekstraksi_145.csv")
VA = os.path.join(EXT, "verifikasi_asisten_145.csv")

DATE = "2 Jan 2027"

NON_PRIMER = {
    "SR0022": "catatan teknis non-standar tanpa metode terkontrol/data kuantitatif",
    "SR0024": "catatan teknis non-standar tanpa metode terkontrol",
    "SR0041": "PREreview atas JudgeSense (bukan studi primer)",
    "SR0046": "disertasi (bukan artikel/prosiding/preprint)",
    "SR0061": "deposit data & kode OSF (bukan artikel)",
    "SR0107": "paket data Zenodo (bukan artikel)",
    "SR0535": "makalah konseptual tanpa data empiris",
}
DUPLIKAT = {
    "SR0851": "preprint arXiv dari SR0016 (Findings EMNLP 2023)",
    "SR0844": "preprint arXiv dari SR0135",
    "SR0221": "working manuscript dari SR0921 (arXiv)",
}
KOREKSI = {
    "SR0035": "diperluas dari abstrak penuh OpenAlex: model 4 LLM (ChatGPT, Gemini, Copilot, Claude), 24 skenario x 4 formulasi = 96 prompt, 384 respons; hasil: safety tidak berbeda signifikan (p=0,334), 5/384 (1,3%) tidak aman",
    "SR0049": "domain_tugas dikoreksi: dataset LibriSpeech, CallHome, AMI, ContactCenter (CommonVoice & TED-LIUM tidak ada di sumber)",
}
RAGU = {
    "SR0094": "sumber HAL terproteksi & abstrak OpenAlex kosong — model/bahasa/angka belum terverifikasi",
    "SR0211": "hanya judul; abstrak tidak tersedia — model/bahasa belum terverifikasi",
}
# rekaman yang dicek ulang dengan abstrak penuh (bukan abstrak 600 karakter) dan cocok
FULL_ABS_OK = {"SR0052", "SR0188", "SR0204", "SR0228", "SR0369", "SR0566", "SR0640"}
CATATAN_KHUSUS = {
    "SR0640": "cocok dengan abstrak penuh OpenAlex; flag otomatis 'perlu_koreksi' adalah false positive (kata 'Eropa' di isian cocok dengan 'European' di abstrak, bukan entitas salah).",
    "SR0204": "cocok dengan abstrak penuh OpenAlex; angka '4' tidak tertulis literal, merupakan hitungan dari 4 model yang disebut (ChatGPT, Claude, Gemini, Grok).",
    "SR0228": "cocok dengan abstrak penuh OpenAlex; angka '3' merupakan hitungan dari 3 kondisi framing (Tool, Companion, Beloved), bukan kutipan literal.",
}


def main():
    va = {r["record_id"]: r for r in csv.DictReader(open(VA, encoding="utf-8-sig", newline=""), delimiter=";")}
    rows = list(csv.DictReader(open(LEMBAR, encoding="utf-8-sig", newline=""), delimiter=";"))
    fields = list(rows[0].keys())
    cnt = {}
    for r in rows:
        rid = r["record_id"]
        if rid in NON_PRIMER:
            v, note = "t", f"USULAN ASISTEN {DATE}: tidak eligible — {NON_PRIMER[rid]}."
        elif rid in DUPLIKAT:
            v, note = "t", f"USULAN ASISTEN {DATE}: duplikat — {DUPLIKAT[rid]}; pakai rekaman asal."
        elif rid in KOREKSI:
            v, note = "koreksi", f"USULAN ASISTEN {DATE}: {KOREKSI[rid]}."
        elif rid in RAGU:
            v, note = "ragu", f"USULAN ASISTEN {DATE}: {RAGU[rid]}."
        else:
            a = va.get(rid, {})
            st = a.get("status_verifikasi_asisten", "")
            if rid in FULL_ABS_OK:
                note = f"USULAN ASISTEN {DATE}: {CATATAN_KHUSUS.get(rid, 'cocok dengan abstrak penuh OpenAlex (bukan abstrak 600 karakter).')}"
            elif st.startswith("cocok"):
                note = f"USULAN ASISTEN {DATE}: isian cocok dengan sumber (cek otomatis angka/model/dataset/bahasa; status {st})."
            else:
                v, note = "ragu", f"USULAN ASISTEN {DATE}: status otomatis '{st}' — perlu cek manual."
                r["verifikasi_penilai"] = v
                r["catatan_penilai"] = note
                cnt[v] = cnt.get(v, 0) + 1
                continue
            v = "y"
        r["verifikasi_penilai"] = v
        r["catatan_penilai"] = note + " Menunggu verifikasi penilai."
        cnt[v] = cnt.get(v, 0) + 1
    with open(LEMBAR, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";")
        w.writeheader()
        w.writerows(rows)
    print("usulan ditulis ke", LEMBAR)
    print("sebaran usulan:", cnt)


if __name__ == "__main__":
    main()
