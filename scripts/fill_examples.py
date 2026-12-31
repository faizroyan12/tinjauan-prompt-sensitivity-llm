# -*- coding: utf-8 -*-
"""Isi draf ekstraksi 14 rekaman prioritas 1 (dibaca dari teks lengkap) sebagai contoh format.

Dijalankan: python scripts/fill_examples.py
Memperbarui data/extraction/paket_ekstraksi_145.csv untuk record_id di CONTOH:
  status_ekstraksi = 'draf_asisten (teks lengkap, 31 Des 2026)'
  verifikasi_penilai = ''  (diisi penilai)
"""
import csv
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(BASE, "data", "extraction", "paket_ekstraksi_145.csv")

C = {
"SR0016": dict(
    model="GPT-3.5 (text-davinci-002/003), ChatGPT, GPT-4 (3 model OpenAI)", jumlah_model="3",
    bahasa="Inggris", domain="pengambilan keputusan (Horizon task)", jenis="variasi prompt (CoT, Quasi-CoT, prompt asli) + temperature",
    jumlah_prompt="3 varian prompt x 3 suhu (0, 0.5, 1)", efek="regret terendah pada temperature 0; CoT > Quasi-CoT",
    temuan="Kemampuan pengambilan keputusan LLM berfluktuasi menurut prompt dan temperature; setelah penyesuaian prompt sederhana model menunjukkan tradeoff eksplorasi-eksploitasi mirip manusia.",
    keterbatasan="Hanya 3 model OpenAI, satu tugas (Horizon); tidak diuji lintas bahasa.", relevansi="t"),
"SR0565": dict(
    model="4 varian BERT open-source", jumlah_model="4",
    bahasa="Inggris", domain="linguistik/semantik-pragmatik (determiner, anti-presupposition)", jenis="minimal pair / probing anti-presupposition dan prinsip Maximize Presupposition",
    jumlah_prompt="tidak dilaporkan sebagai jumlah prompt (set minimal pair)", efek="",
    temuan="Model cenderung mereplikasi n-gram berbasis konteks daripada mengikuti prinsip Maximize Presupposition; fine-tuning NLI tidak meningkatkan kepatuhan; kesulitan menebak determiner yang benar.",
    keterbatasan="Hanya model BERT (bukan LLM generatif besar); data psikolinguistik berbahasa Inggris.", relevansi="t"),
"SR0002": dict(
    model="8 LLM (Llama3, Qwen1.5, Mistral, Claude 3.5 Sonnet, GPT-4, dll.)", jumlah_model="8",
    bahasa="Inggris", domain="evaluasi objektif (4 dataset) dan subjektif", jenis="12 varian prompt per model (template) + decoding confidence",
    jumlah_prompt="12 varian x 4 dataset", efek="PromptSensiScore; model lebih besar lebih robust; few-shot menurunkan sensitivitas",
    temuan="Sensitivitas prompt berfluktuasi antar dataset dan model; model lebih besar lebih robust; contoh few-shot mengurangi sensitivitas; evaluasi subjektif juga rentan, terutama tugas penalaran; keyakinan model berkorelasi dengan robustness.",
    keterbatasan="Bahasa Inggris; metrik berbasis confidence belum tentu berlaku umum.", relevansi="t"),
"SR0003": dict(
    model="Llama-2 (7B/13B base & chat), Llama-3 base, Mistral base, GPT-3.5 (8 model)", jumlah_model="8",
    bahasa="Inggris", domain="evaluasi LLM umum (QA, dll.)", jenis="varian prompt intent-preserving (salah eja, kata, template)",
    jumlah_prompt="beberapa varian intent-preserving per prompt", efek="POSIX = perubahan relatif log-likelihood antar prompt; few-shot (bahkan 1) menurunkan sensitivitas",
    temuan="Menambah parameter atau instruction tuning tidak selalu menurunkan sensitivitas prompt; menambah contoh few-shot, bahkan satu, hampir selalu menurunkan sensitivitas secara signifikan.",
    keterbatasan="Metrik berbasis log-likelihood; model dan tugas terbatas (2024).", relevansi="t"),
"SR0560": dict(
    model="InstructGPT, ChatGPT, GPT-4, Bing Copilot", jumlah_model="4",
    bahasa="Inggris", domain="kesehatan (klaim medis, presupposition)", jenis="tingkat presupposisi dalam pertanyaan (UPHILL dataset)",
    jumlah_prompt="dataset UPHILL: query kesehatan dengan beragam derajat presupposisi", efek="setuju 23-32% klaim salah yang ada; 49-55% klaim fabrikasi baru; akurasi klaim benar 66% (InstructGPT) - 87% (Bing Copilot)",
    temuan="Model jarang membantah klaim benar tetapi gagal menantang klaim salah; makin tinggi presupposisi, makin sering model setuju; Bing Copilot paling tahan.",
    keterbatasan="Domain kesehatan berbahasa Inggris; model 2023-2024.", relevansi="t"),
"SR0713": dict(
    model="LLaMA-2 (7B/13B/70B), Falcon, GPT-3.5, ChatGPT (beberapa LLM open-source)", jumlah_model="beberapa (LLaMA-2, Falcon, GPT-3.5)",
    bahasa="Inggris", domain="50+ tugas (few-shot)", jenis="variasi format prompt yang mempertahankan makna (spurious features/formatting)",
    jumlah_prompt="FormatSpread: banyak format setara per tugas", efek="perbedaan akurasi hingga 76 poin (LLaMA-2-13B); ~10 poin rata-rata",
    temuan="LLM sangat sensitif terhadap perubahan format prompt; sensitivitas tidak hilang dengan model lebih besar, few-shot, atau instruction tuning; kinerja format hanya berkorelasi lemah antar-model -> evaluasi satu format bermasalah.",
    keterbatasan="Fokus format (bukan framing nilai); sebagian besar model 2023-2024.", relevansi="t"),
"SR0001": dict(
    model="Llama 3.1, Mistral, Mistral-Nemo (beberapa LLM)", jumlah_model="beberapa",
    bahasa="Inggris", domain="QA (TriviaQA, HotpotQA)", jenis="variasi kecil kata-kata prompt (PromptSET dataset)",
    jumlah_prompt="dataset PromptSET variasi prompt", efek="",
    temuan="Memperkenalkan tugas Prompt Sensitivity Prediction dan dataset PromptSET; metode yang ada (self-evaluation, klasifikasi teks, query performance prediction) kesulitan memprediksi sensitivitas prompt.",
    keterbatasan="Domain QA Inggris; benchmark terbatas.", relevansi="t"),
"SR0004": dict(
    model="7 LLM (GPT-4, GPT-4.1, Gemini 2.0 Flash, Gemma-2, Llama-3.1, Qwen-2, Mistral)", jumlah_model="7",
    bahasa="Inggris", domain="6 benchmark (multiple-choice & open-ended)", jenis="12 template prompt (parafrase)",
    jumlah_prompt="12 template x 6 benchmark", efek="variansi turun drastis dengan penilaian LLM-as-a-Judge",
    temuan="Banyak 'sensitivitas prompt' berasal dari artefak evaluasi (log-likelihood, pencocokan jawaban kaku); dengan LLM-as-a-Judge, variansi antar-template jauh berkurang dan model lebih robust daripada yang dipercaya.",
    keterbatasan="Bergantung pada kualitas LLM judge; bahasa Inggris.", relevansi="t"),
"SR0005": dict(
    model="26 LLM dari 7 keluarga (Gemma2, Llama3.1/3.2, Mistral, dll.)", jumlah_model="26",
    bahasa="Inggris", domain="bias sosial (BBQ, question-answering)", jenis="variasi prompt: instruksi tugas, few-shot, debias-prompt, format",
    jumlah_prompt="3 jenis variasi prompt x several settings", efek="peringkat LLM berfluktuasi antar-prompt untuk performa dan bias",
    temuan="Peringkat LLM berubah antar variasi prompt, baik untuk performa maupun bias sosial; dampak format berbeda per kategori bias; peningkatan performa tidak selalu mengurangi bias; ambiguitas instans adalah faktor umum sensitivitas.",
    keterbatasan="Fokus bias sosial BBQ (Inggris); tidak menguji framing nilai.", relevansi="t"),
"SR0014": dict(
    model="FLAN-T5, Mistral-7B, Llama3-8B/70B, GPT-3.5/4 (beberapa backbone)", jumlah_model="beberapa",
    bahasa="Inggris", domain="information retrieval (zero-shot LLM rankers)", jenis="komponen & kata dalam prompt (role-definition, tone words), pointwise vs listwise/pairwise",
    jumlah_prompt="banyak konfigurasi prompt", efek="komponen/kata prompt kadang lebih berdampak daripada algoritma ranking; tone word meningkatkan efektivitas pada 82% kasus",
    temuan="Pilihan komponen prompt (mis. role definition, output type) dan kata-kata dapat lebih memengaruhi efektivitas ranker daripada algoritma ranking itu sendiri.",
    keterbatasan="Domain IR berbahasa Inggris; Fokus ranker.", relevansi="t"),
"SR0026": dict(
    model="8 model Llama/Qwen/Gemma (1.5B-9B) + GPT-4.1 + DeepSeek V3", jumlah_model="10",
    bahasa="Inggris", domain="52 tugas Natural Instructions + GSM8K", jenis="variasi format/punctuation tak-semantik (perturbasi format)",
    jumlah_prompt="format perturbation per tugas", efek="Template Ensembles + majority voting mengurangi sebaran di 19/20 kasus (9 di antaranya >=44%)",
    temuan="Membandingkan 5 metode robustness prompt dalam satu kerangka; metode tertentu (ensemble + majority voting) efektif mengurangi sensitivitas format; model frontier juga terpapar perturbasi format.",
    keterbatasan="Tugas berbahasa Inggris; fokus format, bukan framing.", relevansi="t"),
"SR0062": dict(
    model="GPT-4.1, GPT-4, Gemini 2.5 Flash, Qwen, Llama-3.3, DeepSeek", jumlah_model="6+",
    bahasa="Slovakia (low-resource)", domain="media migrasi (relevansi topik, geo, ekstraksi lokasi)", jenis="variasi prompt: bahasa prompt (Slovak vs Inggris), instruksi, contoh",
    jumlah_prompt="beberapa kondisi prompt per tugas", efek="keunggulan prompt Slovakia kecil (+0.017 poin lokasi, signifikan); tema -0.021 tidak signifikan",
    temuan="Prompt asli (Slovak) memberi keuntungan kecil bergantung tugas; model besar lebih robust terhadap variasi prompt; bagian instruksi paling kritis.",
    keterbatasan="Satu bahasa low-resource (Slovakia), tugas terbatas.", relevansi="y (contoh bahasa non-Inggris, bukan Indonesia)"),
"SR0064": dict(
    model="Model vision-language (Qwen-VL, GPT-4, LLaVA, dll.)", jumlah_model="beberapa",
    bahasa="Inggris", domain="VQA medis (VQA-RAD, SLAKE)", jenis="visual prompt (penanda visual) + eksplorasi variasi prompt visual",
    jumlah_prompt="variasi bentuk visual prompt (80/60/40/20%)", efek="+10% (VQA-RAD), ~4% (SLAKE) di atas model terbaik",
    temuan="Framework MedVP dengan visual prompt meningkatkan akurasi VQA medis; analisis variasi bentuk visual prompt memengaruhi performa.",
    keterbatasan="Bukan prompt teks/framing; domain medis; model VLM.", relevansi="t"),
}

NOTE = ("Contoh format oleh asisten (31 Des 2026), dibaca dari teks lengkap; metode/metrik/nilai "
        "diverifikasi ulang oleh penilai. Beberapa nilai (model/prompt) disederhanakan dari teks.")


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
        r["status_ekstraksi"] = "draf_asisten (teks lengkap, 31 Des 2026)"
        r["verifikasi_penilai"] = ""
        r["catatan_penilai"] = NOTE
        n += 1
    with open(CSV, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";")
        w.writeheader()
        w.writerows(rows)
    print("contoh terisi:", n, "->", CSV)


if __name__ == "__main__":
    main()
