# -*- coding: utf-8 -*-
"""Batch 2 contoh ekstraksi: 13 rekaman prioritas 1 berikutnya (31 Des 2026).

Dijalankan: python scripts/fill_examples_batch2.py
Memperbarui data/extraction/paket_ekstraksi_145.csv:
  status_ekstraksi = 'draf_asisten (teks lengkap, 31 Des 2026)'  -> 12 rekaman (PDF dibaca)
  status_ekstraksi = 'draf_asisten (abstrak saja, 31 Des 2026)'    -> 1 rekaman (SR0035) + SR0640 dari batch 1 tidak diubah
SR0647 tidak diisi (teks lengkap gagal diunduh: 504/403).
"""
import csv
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(BASE, "data", "extraction", "paket_ekstraksi_145.csv")

C = {
"SR0459": dict(
    model="GPT-4o, GPT-4o mini, Llama-3 (8B/70B Instruct) (3 model)", jumlah_model="3",
    bahasa="Inggris", domain="reasoning (6 benchmark: HotpotQA, Kitab, dll.)", jenis="prompt debate multi-agen + trigger prompt refinement untuk mitigasi sycophancy",
    jumlah_prompt="prompt debate per benchmark x 3 model x beberapa suhu", efek="akurasi naik (mis. +7% di HotpotQA vs baseline terkuat); putaran debat lebih sedikit",
    temuan="Sycophancy antar-agen memperpanjang debat dan menurunkan reliabilitas; CONSENSAGENT memperbaiki prompt secara dinamis berbasis interaksi agen sehingga akurasi naik dan putaran debat berkurang.",
    keterbatasan="Fokus multi-agen (bukan LLM tunggal); benchmark berbahasa Inggris.", relevansi="t"),
"SR0562": dict(
    model="6 baseline (termasuk GPT-3 text-davinci-003, Llama 3.1/3.2/3.3, Mistral)", jumlah_model="6",
    bahasa="Inggris", domain="pragmatik/presupposition (3 dataset beranotasi manusia)", jenis="variasi prompt (base, few-shot, with context) + atribut linguistik (domain, faktisitas, gender, ideologi)",
    jumlah_prompt="3 varian prompt x 6 model x 3 dataset", efek="penambahan konteks memperbaiki 4/6 baseline; persetujuan manusia-model lebih rendah saat subjek perempuan",
    temuan="Penilaian presupposition oleh LLM dipengaruhi domain, faktisitas, gender, dan ideologi politik; bukti bias gender pada penilaian proyeksi klausa.",
    keterbatasan="Dataset berbahasa Inggris; anotasi manusia terbatas.", relevansi="t"),
"SR0013": dict(
    model="9 LLM open-weight (Gemma-2-9B, Llama-3.1/3.2/3.3, Mistral-7B, Qwen2.5/3, dll.) + GPT-4 sebagai judge", jumlah_model="9",
    bahasa="Inggris", domain="sycophancy sosial (skenario sosial)", jenis="varian prompt sycophancy (keyakinan pengguna, framing emosional, konsensus sosial, validasi)",
    jumlah_prompt="pasangan varian prompt per instance", efek="SPSS: skor sensitivitas sycophancy per instance; cue validasi & tekanan emosional naik, counter-framing & prompt anti-sycophancy turun",
    temuan="Sensitivitas prompt sycophancy terstruktur secara sosial: perilaku sycophantic tidak stabil antar varian situasi yang sama; SPSS memisahkan sycophancy dasar dari pergeseran akibat prompt.",
    keterbatasan="Skenario sosial berbahasa Inggris; judge GPT-4.", relevansi="t"),
"SR0021": dict(
    model="50 LLM open-source (Llama-2, Mistral-7B, Qwen1.5/2/2.5/3, dll.)", jumlah_model="50",
    bahasa="Inggris", domain="evaluasi/prompt sensitivity umum", jenis="perubahan halus & tidak relevan secara semantik pada prompt (interaksi input)",
    jumlah_prompt="banyak varian prompt halus per model", efek="metrik IPS: perubahan interaksi meski output sama; SFT, skala besar, arsitektur dense, dan few-shot menurunkan sensitivitas",
    temuan="Perubahan kecil prompt memicu ketidakstabilan interaksi internal bahkan saat output LLM tetap sama; empat faktor (SFT, skala, dense, few-shot) menurunkan sensitivitas lewat interaksi orde-rendah.",
    keterbatasan="Model open-source; metrik berbasis interaksi internal (bukan teks lengkap).", relevansi="t"),
"SR0022": dict(
    model="tidak jelas (catatan teknis; observasi multi-sesi)", jumlah_model="tidak jelas",
    bahasa="Inggris", domain="catatan teknis (long-horizon reasoning, alignment)", jenis="observasi log interaksi & lintas sesi (bukan eksperimen terkontrol)",
    jumlah_prompt="", efek="",
    temuan="Catatan teknis 'white-hat': mengklaim pola kolaps struktural/path-dependent pada LLM ter-alignment melalui observasi log interaksi (attention collision, abstraction collapse). Bukan studi terkontrol; klaim belum diverifikasi.",
    keterbatasan="Kemungkinan TIDAK ELIGIBLE saat ekstraksi: catatan teknis non-standar, tanpa metode terkontrol, tanpa data kuantitatif; perlu tinjauan penilai.",
    relevansi="t"),
"SR0032": dict(
    model="GPT-5.4, Claude Opus 4.6, Gemini 3 Flash (3 frontier)", jumlah_model="3",
    bahasa="Inggris", domain="pendidikan (automated essay scoring, 153 esai sarjana)", jenis="desain faktorial 3x3x3: spesifisitas kriteria, intervensi kalibrasi, strategi penilaian",
    jumlah_prompt="27 kondisi per model (3x3x3)", efek="gap dalam-sampel 3,8-5,1 poin RMSE dan hingga 26 poin akurasi band; sensitivitas model-spesifik",
    temuan="Sensitivitas prompt dalam penilaian esai oleh LLM substansial tetapi model-spesifik; tidak ada resep prompt universal; kalibrasi prompt empiris diperlukan sebelum deployment.",
    keterbatasan="Satu sampel esai Inggris (3 universitas); model frontier terbaru.", relevansi="t"),
"SR0038": dict(
    model="LLM generatif (disebut GPT, PaLM, LLaMA; eksperimen pada satu/beberapa model)", jumlah_model="tidak disebut eksplisit",
    bahasa="Inggris", domain="analisis respons LLM (embedding, persistent homology)", jenis="variasi semantik & struktural dari formulasi query",
    jumlah_prompt="beberapa jenis variasi query", efek="indikator stabilitas topologis; mode deterministik -> struktur kompak, stokastik -> terdisorganisasi",
    temuan="Pendekatan geometris-topologis (persistent homology) memformalkan stabilitas respons LLM; variasi semantik mengubah geometri ruang respons, sedangkan perubahan struktural menyebabkan fragmentasi dan penurunan stabilitas topologis.",
    keterbatasan="Analisis embedding/TDA; jumlah model dan tugas tidak dirinci.", relevansi="t"),
"SR0044": dict(
    model="GPT-4o, Qwen (2.5-7B), Llama (3)", jumlah_model="3",
    bahasa="Inggris", domain="audit bias (10 vinyet manajerial matched-pair)", jenis="4 prompt (baseline, fairness, expert, critical stress-test) x manipulasi gender/nama-etnis",
    jumlah_prompt="4 prompt x 10 vinyet x manipulasi identitas (48.000 panggilan)", efek="efek prompt pada level rating sering lebih besar daripada efek identitas; sign reversal jarang",
    temuan="Audit bias LLM bergantung pada pilihan prompt: prompt menggeser level rating dan pada beberapa sel estimasi celah identitas; stabilitas hasil audit bergantung pada konstruk prompt.",
    keterbatasan="Vinyet manajerial berbahasa Inggris; tiga model.", relevansi="t"),
"SR0047": dict(
    model="Qwen-2.5 (0.5B/1.5B), Gemma-2-2B, Llama-3.2-1B (on-device) + Gemini-2.5-Pro API", jumlah_model="beberapa",
    bahasa="Inggris", domain="efisiensi energi inferensi on-device (beban kognitif, pola frasa)", jenis="dua properti prompt: cognitive load dan phrasing pattern",
    jumlah_prompt="ruang varian prompt x dataset x model x perangkat", efek="beban kognitif terutama memengaruhi energi per token; pola frasa melalui panjang token",
    temuan="Desain prompt mengubah frontier energi-kualitas secara berbeda antar model; kognitif beban dan pola frasa memengaruhi konsumsi energi on-device LLM.",
    keterbatasan="Fokus energi (bukan akurasi/framing); model kecil on-device.", relevansi="t"),
"SR0024": dict(
    model="tidak jelas (catatan teknis)", jumlah_model="tidak jelas",
    bahasa="Inggris", domain="long-horizon reasoning / alignment (observasi log)", jenis="observasi lintas sesi (bukan eksperimen terkontrol)",
    jumlah_prompt="", efek="",
    temuan="Catatan teknis: mengklaim 'structural collapse' dan path-dependence pada LLM ter-alignment; bukan studi terkontrol dan tidak ada data kuantitatif yang dapat diverifikasi.",
    keterbatasan="Kemungkinan TIDAK ELIGIBLE saat ekstraksi: catatan teknis non-standar, tanpa metode terkontrol; perlu tinjauan penilai.",
    relevansi="t"),
"SR0649": dict(
    model="GPT-4", jumlah_model="1",
    bahasa="Prancis; Italia", domain="komunikasi politik (pidato politik vs teks GPT)", jenis="analisis korpus pragmatik: distribusi presupposition triggers",
    jumlah_prompt="prompt generasi teks (bahasa Prancis & Italia)", efek="",
    temuan="GPT-4 mereplikasi beberapa strategi persuasif (presupposition) tetapi berbeda dalam distribusi dan fungsi: lebih sering memakai change-of-state verbs dan definite descriptions dalam frasa tetap, sedangkan politisi lebih beragam; perbedaan sulit dilihat 'telanjang mata'.",
    keterbatasan="Analisis korpus, bukan eksperimen sensitivitas prompt; satu model (GPT-4).", relevansi="y (contoh bahasa non-Inggris: Prancis/Italia)"),
"SR0640": dict(
    model="ChatGPT 3.5", jumlah_model="1",
    bahasa="Prancis; Italia", domain="komunikasi politik (isu polarisasi: imigrasi, Uni Eropa)", jenis="analisis pragmatik presupposition (manipulasi implisit)",
    jumlah_prompt="prompt generasi teks politik (Prancis & Italia)", efek="",
    temuan="Perbandingan teks politisi Prancis/Italia dengan ChatGPT 3.5: rata-rata teks ChatGPT memakai presupposisi dengan pola berbeda dari politisi (abstrak tidak lengkap).",
    keterbatasan="Hanya abstrak yang dibaca (halaman artikel HTML); analisis korpus, bukan eksperimen.", relevansi="y (contoh bahasa non-Inggris: Prancis/Italia)"),
"SR0035": dict(  # diperluas 2 Jan 2027 dari abstrak penuh OpenAlex (2358 char), bukan abstrak 600 char
    model="ChatGPT, Gemini, Copilot (Bing), Claude", jumlah_model="4",
    bahasa="Inggris", domain="kesehatan (konseling pasien ortodonti; 24 skenario klinis)", jenis="variasi formulasi prompt pasien (4: brief layperson, detailed patient, professional clinical, anxiety-driven)",
    jumlah_prompt="24 skenario x 4 formulasi = 96 prompt; 4 model -> 384 respons",
    efek="safety antar-formulasi tidak berbeda signifikan (chi2(3)=3,40; p=0,334); 5/384 (1,3%) respons tidak aman; prompt robustness index rata-rata 0,15; panjang respons berbeda (p=0,0029); kejelasan: ChatGPT > Claude (p=0,020)",
    temuan="Sensitivitas prompt LLM untuk konseling pasien ortodonti minimal: skor keselamatan tidak berbeda signifikan antar-4 formulasi prompt maupun antar-model; 5/384 respons (1,3%) tidak aman; robustness index 0,15; panjang dan kejelasan respons berbeda (ChatGPT lebih jelas dari Claude, p=0,020).",
    keterbatasan="In silico; 24 skenario; 4 model; hanya abstrak (PDF terproteksi); dinilai 2 ahli ortodonti (konsensus).", relevansi="t"),
}

NOTE_FULL = ("Batch 2 contoh format oleh asisten (31 Des 2026), dibaca dari teks lengkap PDF; "
             "nama model/jumlah prompt disederhanakan dari teks — penilai wajib verifikasi ulang.")
NOTE_ABS = ("Batch 2 contoh format oleh asisten (31 Des 2026) — HANYA ABSTRAK yang terbaca "
            "(teks lengkap tidak dapat diunduh); penilai wajib membaca teks lengkap.")
NOTE_NE = ("Kandidat TIDAK ELIGIBLE (catatan teknis non-standar, tanpa metode terkontrol) — "
           "keputusan akhir di penilai saat ekstraksi.")


def main():
    rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig", newline=""), delimiter=";"))
    fields = list(rows[0].keys())
    n = 0
    for r in rows:
        d = C.get(r["record_id"])
        if not d:
            continue
        r["model_dipakai"] = d["model"]
        r["jumlah_model"] = d["jumlah_model"]
        r["bahasa_diuji"] = d["bahasa"]
        r["domain_tugas"] = d["domain"]
        r["jenis_manipulasi_prompt"] = d["jenis"]
        r["jumlah_prompt"] = d["jumlah_prompt"]
        r["ukuran_efek_statistik"] = d["efek"]
        r["temuan_utama"] = d["temuan"]
        r["keterbatasan"] = d["keterbatasan"]
        r["relevansi_indonesia"] = d["relevansi"]
        r["status_ekstraksi"] = "draf_asisten (abstrak saja, 31 Des 2026)" if r["record_id"] in ("SR0035", "SR0640") \
            else "draf_asisten (teks lengkap, 31 Des 2026)"
        r["verifikasi_penilai"] = ""
        if r["record_id"] in ("SR0022", "SR0024"):
            r["catatan_penilai"] = NOTE_NE
        elif r["record_id"] in ("SR0035", "SR0640"):
            r["catatan_penilai"] = NOTE_ABS
        else:
            r["catatan_penilai"] = NOTE_FULL
        n += 1
    with open(CSV, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";")
        w.writeheader()
        w.writerows(rows)
    from collections import Counter
    print("batch 2 terisi:", n)
    print(Counter(r["status_ekstraksi"] for r in rows))


if __name__ == "__main__":
    main()
