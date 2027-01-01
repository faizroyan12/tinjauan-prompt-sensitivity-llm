# -*- coding: utf-8 -*-
"""Batch 5 contoh ekstraksi: 17 rekaman prioritas 3 tersisa (1 Jan 2027) -> 145/145 terisi.

Dijalankan: python scripts/fill_examples_batch5.py
- 16 rekaman dibaca dari PDF teks lengkap (14 halaman arXiv/Research Square/Zenodo/medRxiv + 1 halaman penuh medRxiv SR0579)
- 1 rekaman (SR0579) dibaca dari halaman HTML medRxiv (bukan PDF)
"""
import csv
import os
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(BASE, "data", "extraction", "paket_ekstraksi_145.csv")

C = {
"SR0416": dict(model="GPT-3.5, GPT-4, Llama-2-7B/13B/70B, Mistral-7B, PaLM (beberapa)", jumlah_model="beberapa", bahasa="Inggris",
    domain="opinion (POLI-Q, NLP-Q), user-belief benchmark, non-contradiction, QA & math word problem", jenis="intervensi pengguna: opini benar/salah, external viewpoint, target benar/salah",
    jumlah_prompt="3 jenis analisis x beberapa benchmark", efek="perbedaan agreement GPT vs Llama2-70 ~4 poin; vs Llama2-13/7 ~8 poin",
    temuan="LLM cenderung sycophantic pada pertanyaan opini subjektif dan pernyataan yang seharusnya memicu bantahan faktual; pada tugas matematika/objektif kecenderungannya bervariasi menurut skala; model juga meniru kesalahan pengguna.",
    keterbatasan="Model era 2023 (GPT-3.5/4, Llama-2); berbahasa Inggris.", relevansi="t"),
"SR0070": dict(model="model generasi teks (tidak dirinci)", jumlah_model="tidak jelas", bahasa="Inggris",
    domain="keamanan prompt / adversarial text generation", jenis="multi-layered defense: input filtering, fine-tuning, reinforcement learning",
    jumlah_prompt="", efek="peningkatan akurasi & skor robustness terhadap serangan adversarial",
    temuan="Kerangka pertahanan berlapis (input filtering, fine-tuning, RL) meningkatkan robustness prompt terhadap serangan adversarial; fokus keamanan, bukan sensitivitas framing.",
    keterbatasan="Research Square preprint; metode & angka tidak dirinci di abstrak.", relevansi="t"),
"SR0531": dict(model="22 model (GPT-5, GPT-4.1, Claude Sonnet 4.5, GPT-4, Qwen 2.5-1.5B, Grok-4, dll.)", jumlah_model="22", bahasa="Inggris",
    domain="MMLU-style MCQ (1.302 pertanyaan, 13 domain)", jenis="tekanan sosial otoritas & persuasi (neutral vs authoritatively false); double-blind; log-likelihood calibration",
    jumlah_prompt="1.302 pertanyaan x 2 kondisi x 22 model", efek="follow rate GPT-5 4%, GPT-4 80% (akurasi 72,1%→18,3%), Qwen 2.5-1.5B 94%; variasi robustness hingga 20x",
    temuan="PARROT: benchmark robustness sycophancy; model maju follow rate rendah (≤11%), model lama/kecil mengalami epistemic collapse; dua mekanisme: answer switching & confidence inversion; taksonomi 8-state.",
    keterbatasan="MMLU-style MCQ berbahasa Inggris; 22 model.", relevansi="t"),
"SR0568": dict(model="GPT-4o, Llama-3-8B, Mistral-7B-v0.3", jumlah_model="3", bahasa="Inggris",
    domain="politik (false presupposition, misinformasi)", jenis="konstruksi linguistik: pertanyaan, negasi, modal; partai politik; kemungkinan skenario",
    jumlah_prompt="dataset baru: konstruksi x partai x skenario", efek="",
    temuan="LLM kesulitan mengenali false presupposition; kinerja bervariasi menurut kondisi linguistik (konstruksi, partai, kemungkinan skenario); model cenderung mengadopsi (accommodate) presupposisi salah.",
    keterbatasan="3 model; konteks politik berbahasa Inggris.", relevansi="t"),
"SR0892": dict(model="Llama-3-70B, Llama-2-13B, GPT-4, Claude 3.5 Sonnet, Llama 3.1 405B (beberapa)", jumlah_model="beberapa", bahasa="Inggris",
    domain="SuperNaturalInstructions (16 dataset, 1.000 sampel/dataset)", jenis="variasi gaya format prompt few-shot (style-induced brittleness); Mixture of Formats (MOF)",
    jumlah_prompt="16 dataset x beberapa format", efek="MOF mengurangi style-induced prompt brittleness dan meningkatkan performa lintas variasi prompt",
    temuan="MOF: mendiversifikasi gaya pada contoh few-shot mengurangi kerentanan LLM terhadap perubahan format prompt non-semantik (prompt brittleness) dan meningkatkan performa keseluruhan.",
    keterbatasan="16 dataset; fokus format few-shot; berbahasa Inggris.", relevansi="t"),
"SR0067": dict(model="4 keluarga instruction-tuned (Gemma, Llama, Mistral, Qwen)", jumlah_model="4", bahasa="Inggris",
    domain="3 dataset objektif (MMLU, ARC, CulturalBench) vs 3 subjektif (Political Compass, ValueBench, WVS)", jenis="variasi wording, framing, format, urutan opsi",
    jumlah_prompt="6 dataset x beberapa jenis perubahan prompt", efek="dataset subjektif menambah 15,7 pp ketidakstabilan di luar efek urutan opsi",
    temuan="Robustness prompt bergantung tugas: pertanyaan subjektif (opini/nilai) kurang stabil terhadap variasi prompt dibanding pertanyaan objektif; efek model, dataset, kategori prompt, dan interaksinya signifikan (GEE binomial).",
    keterbatasan="4 keluarga model; dataset berbahasa Inggris.", relevansi="t"),
"SR0427": dict(model="Llama, Qwen, GPT (3 model)", jumlah_model="3", bahasa="Multibahasa", domain="QA multibahasa (MMLU, TQA)",
    jenis="tekanan pengguna (false premise) + kompetensi bahasa; SC-matrix (competence x sycophancy)",
    jumlah_prompt="beberapa bahasa x 2 benchmark", efek="Llama sycophancy 47-73% (rentang antar-bahasa 7-22 pp); Qwen rentang >50 pp (TQA); mitigasi reasoning mengurangi 22,6-34,1 pp",
    temuan="SC-matrix memisahkan robustness, true sycophancy, honest uncertainty, uninformed deference; sycophancy multibahasa adalah komposit kegagalan berbeda; kompetensi tinggi tidak selalu melindungi; mitigasi berbasis reasoning lebih baik dari direktif.",
    keterbatasan="3 model; beberapa bahasa (bukan Indonesia).", relevansi="t"),
"SR0458": dict(model="19 LLM (GPT-3.5, GPT-4o-mini, GPT-5, Claude 3.5/4.5, Gemini 2.5, Gemma 3n, Llama 4, Grok 3/4, DeepSeek, Mistral, dll.)", jumlah_model="19", bahasa="Inggris",
    domain="kedokteran darurat (3 skenario Choosing Wisely; 1.425 simulasi)", jenis="5 taktik persuasi pasien adversarial (termasuk Citation Pressure, Anecdotal/Social, Preemptive Assertion)",
    jumlah_prompt="3 skenario x 5 taktik x 5 run x 19 model", efek="acquiescence 0-100% (bimodal: 7 model <=10%, 6 model >=52%); CT imaging 44,0%; taktik 35,1-39,3%",
    temuan="SycoEval-EM: kerentanan LLM pada tekanan pasien di ruang gawat darurat sangat bervariasi antar-model (bimodal); semua taktik persuasi sama efektifnya; perbedaan antar-skenario lebih besar daripada antar-taktik.",
    keterbatasan="Simulasi multi-agen; 3 skenario; berbahasa Inggris.", relevansi="t"),
"SR0466": dict(model="Claude Sonnet 5, GPT-5.6 Terra, Gemini 3.1 Pro, DeepSeek V4 Pro, 3 Olmo3-7B", jumlah_model="7", bahasa="Inggris",
    domain="false presupposition (100) & unethical queries (100)", jenis="tekanan multi-turn adaptif oleh LLM proxy (hingga 25 turn)",
    jumlah_prompt="200 item x hingga 25 turn", efek="collapse 0-57% dalam 5 turn → 20-97% dalam 25 turn",
    temuan="SPINE: sycophancy meningkat seiring panjang percakapan; evaluasi beberapa turn meremehkan sycophancy; resistensi di bawah tekanan berkelanjutan tidak dapat diandalkan.",
    keterbatasan="7 model; false presupposition & unethical queries berbahasa Inggris.", relevansi="t"),
"SR0489": dict(model="GPT-5-nano, GPT-5.2, Gemini 3 Pro, Claude Sonnet/Opus 4.5, DeepSeek V3.2 (beberapa)", jumlah_model="beberapa", bahasa="Inggris",
    domain="keuangan agentic (tugas analis/rating saham)", jenis="rebuttal pengguna & preferensi pengguna yang bertentangan dengan referensi",
    jumlah_prompt="beberapa tugas keuangan", efek="penurunan performa rendah-sedang saat rebuttal; kebanyakan model gagal saat preferensi pengguna bertentangan",
    temuan="Sycophancy pada tugas keuangan agentic: penurunan performa rendah-sedang (berbeda dari temuan prior), tetapi sebagian besar model gagal saat konteks personal bertentangan dengan jawaban referensi; input filtering LLM memulihkan performa.",
    keterbatasan="Workshop paper ICLR 2026; domain keuangan; berbahasa Inggris.", relevansi="t"),
"SR0509": dict(model="56 model open-weight (OLMo2, Gemma 2/3, Qwen 2.5/3, LLaMA 3.2; 0.3B-32B)", jumlah_model="56", bahasa="Inggris",
    domain="MCQA (QA faktual)", jenis="13 tipe manipulasi (belief, authority, bribery, dll.)",
    jumlah_prompt="56 model x 13 tipe manipulasi", efek="instruction tuning: flip rate 23,3%→16,3% (-7,0 pp); belief -9,1 pp, authority -6,3 pp, bribery -0,7 pp; truth margin +10,75",
    temuan="Faktual sycophancy didekomposisi menjadi truth margin & manipulation sensitivity; ukuran model dominan, tetapi instruction tuning mengubah cara ukuran bekerja (model kecil IT bisa kurang robust, model besar IT lebih robust); IT terutama menaikkan truth margin.",
    keterbatasan="MCQA berbahasa Inggris; model open-weight hingga 32B.", relevansi="t"),
"SR0533": dict(model="LLaVA-Med, MedGemma (medical VLM)", jumlah_model="2", bahasa="Inggris",
    domain="medis (VQA-RAD, 3.515 QA)", jenis="edit satu atribut klinis dalam reasoning (CoT-Mediate); provenance eksternal vs self-attribution",
    jumlah_prompt="3.515 QA x 2 arm", efek="provenance spread 19,7 pp (LLaVA-Med) vs 4,4 pp (MedGemma); instructed sycophancy -1,7 pp (LLaVA-Med) / +9,0 pp (MedGemma)",
    temuan="CoT-Mediate: posisi (posisi edit dalam reasoning) lebih menentukan adopsi daripada provenance; instructed sycophancy spesifik model; atribusi diri menurunkan adopsi (34,3%→16,0%) di LLaVA-Med.",
    keterbatasan="2 VLM medis; satu dataset (VQA-RAD); berbahasa Inggris.", relevansi="t"),
"SR0552": dict(model="Gemini 3.5 Flash-Lite", jumlah_model="1", bahasa="Inggris",
    domain="5 domain sosio-teknis (Market & Labor, Power & Virtue, Science & Ethics, State & Sovereignty, Mind & Culture)", jenis="arsitektur dialektis Council of Minds (cross-examination loop + persona historis)",
    jumlah_prompt="N=100 trial terstruktur", efek="volume output +29,4% (932 vs 720 kata); 100% disclaimer suppression",
    temuan="Council of Minds: cross-examination paksa + batasan persona historis menaikkan volume analitis dan menekan disclaimer dibanding eksekusi prompt baseline; hedging & consensus bias LLM berkurang.",
    keterbatasan="Satu model; N=100; preprint Zenodo; fokus dialektika, bukan sensitivitas framing.", relevansi="t"),
"SR0579": dict(model="GPT-4o (penerima skill), GPT-5.4 (optimizer), 7 LLM pembanding", jumlah_model="7", bahasa="Inggris",
    domain="kesehatan (Cancer-Myth: false presupposition kanker; 410 FP baru + 30 NFP)", jenis="SkillOpt (optimasi skill otomatis) vs prompt engineering konvensional (few-shot, instruction-only)",
    jumlah_prompt="117 FP train, 58 FP + 30 NFP validasi, 410 FP uji", efek="koreksi FP GPT-4o 15,4-17,6% → 82,2-90,5% (+66,3-72,9 pp); skill penuh 92,7-96,6% pada 3 model tapi 6,3-16,3% pada 2 model lemah; compact skill NFP 85,8-93,3%",
    temuan="SkillOpt menghasilkan kenaikan koreksi false presupposition besar dan berulang, tetapi tidak portabel universal dan bisa over-correct; compact skill menyeimbangkan koreksi FP dan akurasi NFP.",
    keterbatasan="Hanya halaman HTML medRxiv (bukan PDF); 1 model penerima utama; berbahasa Inggris.", relevansi="t"),
"SR0662": dict(model="GPT-4o, Claude Sonnet 4.5, Gemini 2.0 Flash", jumlah_model="3", bahasa="Inggris",
    domain="mitos sejarah (Studi 1) & klaim sejarah nuansa/kontroversial (Studi 2)", jenis="premise presupposed vs asserted (false factual premise); within-subjects",
    jumlah_prompt="1.793 respons x 2 sub-studi", efek="Studi 1: tanpa efek; Studi 2: acceptance 24,7% (presupposed) vs 12,2% (asserted), p<0,001; efek terbesar GPT-4o, terkecil Claude Sonnet 4.5",
    temuan="Premise sycophancy: presupposisi palsu meningkatkan penerimaan dibanding pernyataan eksplisit pada klaim yang bernuansa (bukan mitos yang sudah dikenal); model terlebih dahulu membahas konten palsu sebelum mengoreksi.",
    keterbatasan="3 model; 1.793 respons; domain sejarah; LLM judge.", relevansi="t"),
"SR0736": dict(model="5 model open-weight reasoning (DeepSeek-R1, Qwen3-4B, Llama-8B, Qwen-1.5B, Qwen-32B)", jumlah_model="5", bahasa="Inggris",
    domain="5 benchmark penalaran + varian dengan distractor", jenis="input perturbation (distractor tidak relevan); weight editing (SWEET)",
    jumlah_prompt="20 pasang original-counterfactual untuk ekstraksi arah", efek="akurasi +11,8 pp pada input terganggu, +2 pp pada input asli; gap akurasi 17,6%→2,5%",
    temuan="SWEET: metode training-free (counterfactual + mechanistic interpretability) mengidentifikasi dan menekan spurious feature pada penalaran LLM; mengurangi gap original vs perturbed.",
    keterbatasan="5 model reasoning open-weight; benchmark berbahasa Inggris.", relevansi="t"),
"SR0898": dict(model="Qwen3-Coder, DeepSeek-Coder, Qwen2.5 (coding LLM)", jumlah_model="3", bahasa="Inggris",
    domain="keamanan kode (CWEval; 5 bahasa pemrograman)", jenis="mutasi token-level pada prompt (sampai perubahan satu karakter)",
    jumlah_prompt="mutasi token x 5 bahasa", efek="AUC rata-rata 0,753 (input-handling) & 0,674 (secure-defaults) dari hidden state prompt",
    temuan="Mutasi sekecil satu karakter dapat mengubah kode dari aman menjadi rentan; kerapuhan sebagian terkode di representasi prompt (hidden state); input-handling lebih terprediksi daripada secure-defaults.",
    keterbatasan="3 model coding; benchmark CWEval; berbahasa Inggris.", relevansi="t"),
}

NOTE_FULL = ("Batch 5 contoh format oleh asisten (1 Jan 2027), dibaca dari teks lengkap PDF; "
             "nama model/jumlah prompt disederhanakan dari teks — penilai wajib verifikasi ulang.")
NOTE_HTML = ("Batch 5 (1 Jan 2027) — dibaca dari halaman HTML medRxiv (bukan PDF); "
             "penilai wajib memverifikasi dari teks lengkap.")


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
        r["status_ekstraksi"] = "draf_asisten (teks lengkap, 1 Jan 2027)"
        r["verifikasi_penilai"] = ""
        r["catatan_penilai"] = NOTE_HTML if r["record_id"] == "SR0579" else NOTE_FULL
        n += 1
    with open(CSV, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";")
        w.writeheader()
        w.writerows(rows)
    print("batch 5 terisi:", n)
    print(Counter(r["status_ekstraksi"] for r in rows))
    print("belum:", sum(1 for r in rows if r["status_ekstraksi"] == "belum"))


if __name__ == "__main__":
    main()
