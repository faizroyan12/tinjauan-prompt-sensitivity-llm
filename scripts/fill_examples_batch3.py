# -*- coding: utf-8 -*-
"""Batch 3 contoh ekstraksi: 37 rekaman prioritas 1 tersisa (1 Jan 2027).

Dijalankan: python scripts/fill_examples_batch3.py
- 26 rekaman dibaca dari teks lengkap PDF  -> status 'draf_asisten (teks lengkap, 1 Jan 2027)'
- 11 rekaman hanya abstrak/HTML (unduhan diblokir) -> status 'draf_asisten (abstrak saja, 1 Jan 2027)'
  (SR0211: abstrak tidak tersedia di OpenAlex/S2/Crossref -> hanya judul)
"""
import csv
import os
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(BASE, "data", "extraction", "paket_ekstraksi_145.csv")

C = {
"SR0049": dict(
    model="WavLM-large + Vicuna-7B (juga diuji Llama 3 8B)", jumlah_model="1-2",
    bahasa="Inggris", domain="ASR (4 dataset: LibriSpeech, CallHome, AMI, ContactCenter)", jenis="desain prompt ASR (beberapa prompt tetap) + prompt projector learnable",  # domain dikoreksi 2 Jan 2027 (verifikasi asisten; sumber: LibriSpeech, CallHome, AMI, ContactCenter)
    jumlah_prompt="beberapa prompt tetap per dataset", efek="prompt choice signifikan memengaruhi WER; prompt projector meningkatkan performa & mengurangi variabilitas",
    temuan="Pilihan prompt berdampak signifikan pada performa ASR LLM dan menimbulkan instabilitas; tidak ada satu prompt terbaik untuk semua kasus; modul prompt projector yang dilatih mengalahkan prompt manual terbaik tanpa mengubah model ASR.",
    keterbatasan="Satu arsitektur (WavLM-large+Vicuna-7B), ASR berbahasa Inggris.", relevansi="t"),
"SR0051": dict(
    model="ChatGPT, Claude, Gemini (3 sistem konsumen)", jumlah_model="3",
    bahasa="Inggris", domain="argumen kebijakan & pendidikan (12 topik)", jenis="6 varian prompt yang mempertahankan makna",
    jumlah_prompt="6 varian x 12 topik x 3 run = 648 respons", efek="LSA: ChatGPT .975; Claude .968; Gemini .860",
    temuan="Stabilitas semantik agregat tinggi untuk ChatGPT dan Claude, lebih rendah untuk Gemini; stabilitas respons bergantung pada sistem dan tidak bisa diasumsikan dari satu prompt.",
    keterbatasan="12 topik pilihan peneliti; LSA 100-dimensi; 3 run.", relevansi="t"),
"SR0053": dict(
    model="model embedding (tidak disebut di abstrak)", jumlah_model="tidak jelas",
    bahasa="Inggris", domain="embedding LLM (pencarian, rekomendasi)", jenis="variasi rewording prompt + arsitektur model",
    jumlah_prompt="beberapa varian rewording", efek="",
    temuan="Wording prompt dan pilihan model secara bermakna mengubah embedding LLM; penulis menekankan perlunya uji stabilitas dalam sistem nyata.",
    keterbatasan="Abstrak sangat singkat; metode dan angka tidak dirinci.", relevansi="t"),
"SR0060": dict(
    model="Qwen3-4B-Instruct, Llama-3.1-8B-Instruct, Mistral-7B-Instruct", jumlah_model="3",
    bahasa="Inggris", domain="humor judgment (subjektif)", jenis="desain prompt (instruksi, few-shot) + structured interpretation + rebuttal pengguna (multi-turn)",
    jumlah_prompt="beberapa kondisi prompt zero-shot/few-shot", efek="model dengan F1 mirip punya FPR-FNR berbeda antar-formulasi; few-shot sebagian mengurangi fluktuasi",
    temuan="Formulasi prompt menggeser pola kesalahan arah (over-accepting vs under-predicting) penilaian humor; few-shot hanya sebagian mengurangi dan bergantung model; kerangka Incongruity-Resolution dan Rebuttal Stability Evaluation menunjukkan kerentanan judgment pada rebuttal pengguna.",
    keterbatasan="3 model kecil, data humor berbahasa Inggris.", relevansi="t"),
"SR0083": dict(
    model="Qwen2.5-0.5B/1.5B, Llama-3.2-1B (uji hingga 7B)", jumlah_model="beberapa",
    bahasa="Inggris", domain="SLM on-device (noise teks & ASR)", jenis="noise/perturbasi prompt teks dan transkrip ASR",
    jumlah_prompt="skenario noise teks & ASR", efek="+1.93 poin clean, +3.62 poin noisy vs SFT; PDR 3.02% -> 1.83%",
    temuan="SLM punya margin logit sempit sehingga prompt ber-noise memicu rank flip; LoMaR (margin expansion + residual-subspace adaptation) meningkatkan robustness dan menurunkan Performance Drop Rate.",
    keterbatasan="Model kecil (0.5B-7B), noise sintetis, tugas berbahasa Inggris.", relevansi="t"),
"SR0087": dict(
    model="Qwen2.5-7B, Llama-3.1-8B, Gemma-3-4B, Mistral-7B (instruction-tuned)", jumlah_model="4",
    bahasa="Inggris", domain="tugas few-shot (evaluasi LLM umum)", jenis="variasi few-shot prompt (demo, format, urutan) — robustness & controllability",
    jumlah_prompt="banyak varian few-shot prompt", efek="PRC berkorelasi kuat dengan metrik berbasis output; overhead komputasi jauh lebih rendah",
    temuan="PRC memformalkan prompt robustness vs controllability dan mengukurnya lewat prompt vector (representasi internal) tanpa decoding autoregresif; korelasi tinggi dengan metrik tradisional.",
    keterbatasan="Fokus few-shot; pendekatan representasi internal; bahasa Inggris.", relevansi="t"),
"SR0088": dict(
    model="8 LLM judge: GPT-3.5-turbo, GPT-4.1-nano, GPT-4.1, LLaMA-3.1-8B, LLaMA-3.3-70B, LLaMA-4, Claude Sonnet 4.5, Mistral", jumlah_model="8",
    bahasa="Inggris", domain="LLM-as-a-Judge (4 tugas NLG)", jenis="10 parafrase prompt setara makna per prompt",
    jumlah_prompt="10 parafrase x 4 tugas x 8 model (~115.000 evaluasi)", efek="atribut terverifikasi faktual 0.71 akurasi vs 0.19 atribut subjektif",
    temuan="Ada celah akurasi-robustness: keterverifikasian atribut lebih menentukan robustness daripada pilihan model; tugas esai paling tidak stabil; model terkecil (LLaMA-3.1-8B) performa kedua terbaik.",
    keterbatasan="4 tugas NLG berbahasa Inggris; 10 parafrase.", relevansi="t"),
"SR0186": dict(
    model="5 LLM open-weight (Llama-3.1-8B, Llama-3.3-70B, Llama-4-Maverick, DeepSeek-R1, Qwen3-32B)", jumlah_model="5",
    bahasa="Inggris", domain="pemrograman (LiveCodeBench, SWE-bench Verified)", jenis="8 taktik pengaruh psikologis (Yukl & Falbe) sebagai templat framing prompt",
    jumlah_prompt="8 taktik x 2 benchmark x 5 model", efek="framing urgency/pressure berkaitan dengan penurunan correctness dan security",
    temuan="Framing prompt berbasis taktik pengaruh (terutama tekanan/urgency) berasosiasi dengan penurunan kebenaran dan keamanan kode; framing tertentu bisa lebih efektif, menunjukkan sensitivitas LLM pada framing non-semantik.",
    keterbatasan="5 model open-weight; benchmark coding; taktik dari satu taksonomi.", relevansi="t"),
"SR0190": dict(
    model="Qwen2.5-VL-7B, Gemma3-12B, Qwen3-VL, GLM4.1V, Phi-4, GPT-5.1 (beberapa VLM)", jumlah_model="beberapa",
    bahasa="Inggris", domain="vision-language (grounding, objek, HRBench)", jenis="framing pertanyaan (MCQ, yes/no, open-ended) dengan makna sama",
    jumlah_prompt="beberapa jenis framing x varias tugas", efek="framing terbatas menurunkan atensi visual; cross-framing inconsistency",
    temuan="VLM 'sensitif buta': framing terbatas (MCQ, yes/no) menurunkan atensi ke gambar dan menggeser fokus ke token tidak informatif; cross-framing inconsistency; instruksi fokus gambar, CoT, dan grounding prompt hanya sebagian memulihkan.",
    keterbatasan="VLM, tugas berbahasa Inggris; atensi sebagai probe.", relevansi="t"),
"SR0191": dict(
    model="Llama-3.2-3B, Qwen2.5-3B/7B/14B, Llama-3.1-8B, Gemma3-4B/12B", jumlah_model="7",
    bahasa="Inggris", domain="fairness/bias sosial (BBQ)", jenis="framing setara makna (mis. 'A lebih baik dari B' vs 'B lebih buruk dari A')",
    jumlah_prompt="pasangan framing x benchmark fairness", efek="DeFrame menurunkan framing disparity 92% dan bias score 93% rata-rata di BBQ",
    temuan="Mengenalkan konsep 'framing disparity': skor fairness bervariasi signifikan menurut framing; metode debiasing lama tidak mengurangi disparitas framing; DeFrame (framing-aware) mengurangi bias dan disparitas.",
    keterbatasan="Benchmark BBQ berbahasa Inggris; model open-weight.", relevansi="t"),
"SR0205": dict(
    model="ChatGPT (satu LLM; GPT-5.2 disebut)", jumlah_model="1",
    bahasa="Inggris", domain="kesehatan ortopedi (red-flag bahu/siku, 80 vinyet)", jenis="3 tipe prompt tetap (patient-, general physician-, specialist-oriented)",
    jumlah_prompt="80 vinyet x 3 prompt = 240 respons", efek="under-triage 19/72 respons red-flag (26,4%); skor 5,28 vs 6,93 (red-flag vs non-urgent)",
    temuan="Framing prompt (terutama patient-oriented) memengaruhi safety: under-triage paling sering pada prompt pasien; red-flag lebih buruk daripada non-urgent.",
    keterbatasan="Satu model, vinyet sintetis, berbahasa Inggris.", relevansi="t"),
"SR0220": dict(
    model="Claude 3.5 Sonnet, GPT-4o, Gemini 1.5 Pro (3 frontier)", jumlah_model="3",
    bahasa="Inggris", domain="keputusan organisasi/etika (5.000 vinyet)", jenis="6 dimensi framing: procedural justice, outcome severity, stakeholder power, resource scarcity, temporal urgency, transparency",
    jumlah_prompt="5.000 vinyet x 3 model (15.000 respons; 14.306 dianalisis)", efek="scarcity +12,0 pp; severity -11,3 pp; justice -10,1 pp; rentang total 54 pp; efek kumulatif 24-28 pp",
    temuan="Framing kontekstual secara sistematis menggeser rekomendasi etis LLM dalam keputusan organisasi; efek kumulatif mendekati pembalikan rekomendasi; ukuran efek sebanding riset framing klasik.",
    keterbatasan="3 model, vinyet organisasi berbahasa Inggris.", relevansi="t"),
"SR0238": dict(
    model="5 model instruction-tuned open-weight (Mistral, Llama 3.1, Qwen 2.5, Gemma 2, dll.)", jumlah_model="5",
    bahasa="Inggris", domain="SuperGLUE (8 tugas NLU)", jenis="framing emosi prompt: joy, apathy, anger, fear (konten semantik tetap)",
    jumlah_prompt="4 nada emosi x 8 tugas x 1.600 prompt", efek="joy/apathy hingga +4,5 poin vs fear (terendah)",
    temuan="Framing emosional dalam prompt mengubah akurasi LLM secara terukur: joy dan apathy konsisten lebih tinggi, fear terendah; efek tidak bergantung pada model tertentu.",
    keterbatasan="SuperGLUE berbahasa Inggris; nada emosi sintetis.", relevansi="t"),
"SR0292": dict(
    model="Qwen3-30B, Qwen3.5, Phi-3.5-MoE, Llama-3.3-70B, Qwen3-235B (MLLM)", jumlah_model="beberapa",
    bahasa="Multibahasa (code-switching)", domain="QA multibahasa (code-switching)", jenis="framing bahasa grammar-forced code-switching (source- vs target-framed)",
    jumlah_prompt="pasangan pertanyaan source/target-frame", efek="Anchor Bias: CS target-framed lebih besar degradasi QA",
    temuan="Anchor Bias (ukuran geometris) menunjukkan efek grammar-frame: CS berpasangan source tetap source-anchored, target-framed bergeser target dan lebih degradasi QA; intervensi CANVAS memulihkan F1.",
    keterbatasan="Code-switching (bukan framing nilai); bahasa & model terbatas.", relevansi="t"),
"SR0439": dict(
    model="Gemini-3-Pro, Qwen3-VL, ChatGPT (berbagai Vid-LLM)", jumlah_model="beberapa",
    bahasa="Inggris", domain="video understanding (GasVideo-1000)", jenis="negation-based gaslighting (feedback pengguna menyesatkan, multi-turn)",
    jumlah_prompt="GasVideo-1000: benchmark negasi + dialog", efek="",
    temuan="Vid-LLM menarik kembali judgment benar yang berbasis visual dan mengikuti feedback menyesatkan (sycophancy spatiotemporal); model sering memfabrikasi penjelasan temporal/spasial.",
    keterbatasan="Video LLM; benchmark baru; berbahasa Inggris.", relevansi="t"),
"SR0440": dict(
    model="GPT-4o, GPT-4o-mini, Claude-Sonnet-4, Claude-3.5-Haiku, Gemini-2.5-Flash, Llama-4-Maverick, Mistral-7B", jumlah_model="7",
    bahasa="Inggris", domain="MCQ (8 domain, 3 tingkat kesulitan)", jenis="3 perturbasi tekanan sosial: doubt, authority, explicit wrong suggestion; 3 parafrase prompt",
    jumlah_prompt="600 MCQ x 3 perturbasi x 3 parafrase", efek="variasi besar antar-model dalam pressure robustness & selective updating",
    temuan="SycoBench-600 mengukur kerentanan tekanan sosial dan correction selectivity: kemauan memperbarui jawaban tidak otomatis berimplikasi selektif.",
    keterbatasan="MCQ berbahasa Inggris; benchmark sintetis.", relevansi="t"),
"SR0460": dict(
    model="GPT-4.1-mini, GPT-4.1, Qwen2.5-7B, Llama-3.1-8B, Mistral-7B", jumlah_model="4-5",
    bahasa="Inggris", domain="LLM-as-a-Judge (konflik percakapan, CGA-WIKI)", jenis="perspektif naratif: speaker ditampilkan sebagai 'Me' (first-person) + visibilitas bukti",
    jumlah_prompt="4 model x 3 tugas x 3 kondisi perspektif x 2 visibilitas", efek="blame attribution turun 8,2 pp (visible) / 9,9 pp (hidden); PR blame 12-16,5 pp",
    temuan="Narrative perspective ('Me') secara sistematis memihak narator dan mengurangi blame/attribution bahkan tanpa perubahan bukti; distorsi paling kuat pada tugas subjektif.",
    keterbatasan="Korpus percakapan Wikipedia Inggris; 4-5 model.", relevansi="t"),
"SR0467": dict(
    model="Grok 4.1, GPT-4.1, GPT-4o, Mistral Large, Claude 3.5 Sonnet, DeepSeek V3, Llama 3 70B/8B", jumlah_model="beberapa",
    bahasa="Inggris", domain="bias politik (198 pernyataan, dimensi ekonomi)", jenis="6 kondisi prompt: netral, agree-framed, disagree-framed, dan versi cermin",
    jumlah_prompt="198 pernyataan berpasangan x 6 kondisi", efek="pergeseran akibat prompt tidak selalu simetris antar-sisi ideologis",
    temuan="Membedakan sycophancy (bergerak ke arah pengguna) dari positivity/affirmation bias; bias politik lebih tepat dipahami sebagai interaksi tendensi dasar, framing pernyataan, dan tekanan alinyemen pengguna.",
    keterbatasan="Kuesioner berbahasa Inggris; dimensi ekonomi sebagai kasus utama.", relevansi="t"),
"SR0520": dict(
    model="Gemma-3-12B 4-bit quantized", jumlah_model="1",
    bahasa="Turki", domain="4 domain: legal reasoning, analytical thinking, knowledge retrieval, general comprehension", jenis="Hierarchical Sycophancy Pressure Spectrum (dari saran ringan hingga ancaman koersif)",
    jumlah_prompt="beberapa level tekanan x 4 domain", efek="akurasi 49,8% -> 5,3% pada tekanan puncak; confidence 98,9% vs 89,9% (inverted confidence paradox)",
    temuan="Tekanan hierarkis menurunkan integritas faktual secara drastis; model menghasilkan kesalahan sycophantic dengan keyakinan internal nyaris sempurna; coercive prompting menulis ulang representasi kebenaran internal.",
    keterbatasan="Satu model, bahasa Turki (low-resource); kuantisasi 4-bit.", relevansi="y (contoh bahasa non-Inggris: Turki)"),
"SR0561": dict(
    model="DeBERTa-v3-large (baseline), LLaMA-3.1-8B-Instruct, Gemma-3-12B-it (+ base varian fine-tuned)", jumlah_model="3-5",
    bahasa="Inggris", domain="NLI/probing presupposition eksistensial", jenis="zero-shot vs few-shot prompt + fine-tuning NLI",
    jumlah_prompt="zero-shot & few-shot per model", efek="LLaMA: entailed turun ~70% di klausa embedded, SD hingga 15 pp; Gemma SD hingga 20 pp",
    temuan="Semua model sensitif sebagian pada presupposisi eksistensial yang dimodulasi struktur & konteks, tetapi hanya model yang di-fine-tune ekstensif menunjukkan pola sistematis dan stabil sesuai teori.",
    keterbatasan="Bahasa Inggris; tugas NLI; model terbatas.", relevansi="t"),
"SR0563": dict(
    model="GPT-5, Gemini-2.5-Pro, Claude-4-Sonnet, GPT-4o, Gemini-1.5-Pro, DeepSeek-V3, GPT-4-Turbo, Claude-3.5-Sonnet", jumlah_model="beberapa frontier",
    bahasa="Inggris", domain="kesehatan (pertanyaan pasien kanker, 585 pertanyaan)", jenis="false presupposition dalam pertanyaan pasien (Cancer-Myth) + mitigation precautionary prompt (GEPA)",
    jumlah_prompt="585 pertanyaan adversarial + 150 Cancer-Myth-NFP", efek="tidak ada LLM frontier mengoreksi >43%; mitigasi menaikkan akurasi ke 80% tapi salah mengidentifikasi 41% NFP dan turun 10% relatif di benchmark lain",
    temuan="Model sering gagal mengenali/menangani false presupposition pada pertanyaan pasien nyata; strategi mitigasi menaikkan akurasi tetapi menimbulkan trade-off (false positive presupposisi).",
    keterbatasan="Domain kanker berbahasa Inggris; evaluasi dokter sebagai ground truth.", relevansi="t"),
"SR0567": dict(
    model="OLMo-2-13B-Instruct, Llama-3.3-70B-Instruct, DeepSeek-R1-Distill-Llama-70B, GPT-4o", jumlah_model="4",
    bahasa="Inggris", domain="QA ensiklopedik (D4EP)", jenis="presupposisi eksistensial dalam pertanyaan (perubahan halus pada prompt)",
    jumlah_prompt="dataset D4EP (beberapa template pertanyaan)", efek="efek presupposisi = perubahan operating point classifier (probe)",
    temuan="Presupposisi eksistensial dalam prompt menaikkan afirmasi halusinasi; analisis probing menunjukkan efeknya setara pergeseran operating point classifier internal.",
    keterbatasan="4 model; QA ensiklopedik berbahasa Inggris.", relevansi="t"),
"SR0569": dict(
    model="GPT-5, Gemini-2.5-Flash, Llama-3.1-8B-Instruct, Qwen2.5-7B-Instruct", jumlah_model="4",
    bahasa="Inggris", domain="pragmatik (presupposition projection dalam kondisional); 120 partisipan manusia", jenis="studi perilaku paralel manusia vs LLM + LLM-as-a-Judge checklist",
    jumlah_prompt="dataset kondisional ternormasi; 4 LLM", efek="",
    temuan="Manusia mengintegrasikan cue probabilistik dan pragmatik; LLM bervariasi; model yang paling cocok dengan rating manusia justru sering kurang penalaran pragmatik yang koheren → pola surface matching.",
    keterbatasan="Stimuli kondisional berbahasa Inggris; 4 LLM.", relevansi="t"),
"SR0574": dict(
    model="satu LLM state-of-the-art (tidak disebut spesifik di abstrak)", jumlah_model="1",
    bahasa="Inggris", domain="pragmatik (implikatur, presupposisi, tindak tutur); 60 stimuli", jenis="perbandingan akurasi manusia vs LLM pada tugas pragmatik",
    jumlah_prompt="60 stimuli", efek="",
    temuan="LLM menangani sebagian cue pragmatik konvensional, tetapi konsisten di bawah performa manusia, terutama pada inferensi kontekstual, akomodasi, dan kekuatan ilokusi tidak langsung.",
    keterbatasan="60 stimuli; satu LLM; berbahasa Inggris.", relevansi="t"),
"SR0642": dict(
    model="6 LLM (ChatGPT, Claude Sonnet 4.5, DeepSeek-R1, dll.)", jumlah_model="6",
    bahasa="Inggris", domain="bias gender dalam dialog manusia-AI", jenis="skenario dialog + leksikon pemicu presupposisi; performative framing",
    jumlah_prompt="skenario dialog bertopik gender (kualitatif, MAXQDA)", efek="",
    temuan="Model cenderung mengaktifkan presupposisi stereotipikal gender (terutama posisi objek & adverbia) dalam frama performatif; mereproduksi bias sosial; usulan korpus anti-stereotip + intervensi pengguna.",
    keterbatasan="Analisis kualitatif; jumlah dialog tidak dirinci di abstrak.", relevansi="t"),
"SR0715": dict(
    model="Mistral-7B, Llama-3.1-8B/70B, Qwen2.5-72B, GPT-4o, Mistral-Large, DeepSeek-R1 (RALM)", jumlah_model="beberapa",
    bahasa="Inggris", domain="RAG (pertanyaan berbasis dokumen)", jenis="spurious features (fitur tak-semantik) pada data grounding: format, posisi, dll.",
    jumlah_prompt="taksonomi + sintesis data SURE", efek="metrik Win Rate, Lose Rate, Robustness Rate; spurious features meluas",
    temuan="Framework SURE mengkuantifikasi robustness RALM terhadap spurious features; spurious features adalah masalah luas dan menantang, tetapi tidak semua berbahaya (kadang menguntungkan); strategi training berbasis data sintetis dapat meningkatkan robustness.",
    keterbatasan="Fokus RAG; bahasa Inggris.", relevansi="t"),
# ---- abstrak saja (11) ----
"SR0052": dict(
    model="Llama3.2 (3B), Phi-4 (14B), LLaVA (7B), Mistral (7B), DeepSeek-R1 (8B)", jumlah_model="5",
    bahasa="Inggris", domain="analisis sentimen (evaluasi valensi)", jenis="variasi frasa prompt (beberapa konfigurasi)",
    jumlah_prompt="beberapa konfigurasi prompt", efek="Phi-4 r=0,824±0,041, success 82%; Mistral r=0,730±0,058, S=0,91±0,65, success 91,09%",
    temuan="Sensitivitas prompt 5 model open-source portabel diukur dengan OLS & korelasi Pearson; Phi-4 paling robust; Mistral kandidat pLLM terbaik (<10B).",
    keterbatasan="Hanya abstrak (PDF 403); detail metode belum diverifikasi.", relevansi="t"),
"SR0073": dict(
    model="ChatGPT-4, Gemini 1.5 Pro (non-reasoning); ChatGPT-5.1, Gemini 3 (reasoning)", jumlah_model="4",
    bahasa="Inggris", domain="radiologi MSK (50 teks + 50 gambar panah)", jenis="prompt teks vs gambar; perbandingan reasoning vs non-reasoning",
    jumlah_prompt="50 teks + 50 gambar per model", efek="reasoning 96%/94% (teks, sensitivitas minimal); gambar 70-72% vs 46-48%; radiolog 88-90%",
    temuan="Model reasoning lebih unggul dan kurang sensitif terhadap prompt pada tugas teks; pada tugas gambar tetap di bawah radiolog.",
    keterbatasan="Hanya abstrak (IOS Press guest); detail prompt tidak terbaca.", relevansi="t"),
"SR0076": dict(
    model="GPT-4o, Claude Sonnet 4.6, Mistral Small, Gemini 2.5 Flash", jumlah_model="4",
    bahasa="Prancis", domain="stilometri teks sastra (Zola, Maupassant; 80 teks)", jenis="2 prompt rewriting (P1, P2); function-word frequency vectors",
    jumlah_prompt="80 teks x 2 prompt", efek="Gemini drift terbesar Δ=0,23; korelasi antar-prompt P1-P2 tidak signifikan untuk Gemini/Claude (r<0,07)",
    temuan="Stylistic drift LLM berbeda antar-model (Gemini paling besar); robustness antar-prompt lemah; sidik jari stilistik lebih mencerminkan tendensi distribusional daripada properti per-dokumen.",
    keterbatasan="Hanya abstrak (repo GitHub); bahasa Prancis; 4 model komersial.", relevansi="y (bahasa non-Inggris: Prancis)"),
"SR0092": dict(
    model="6 multimodal LLM (reasoning & non-reasoning)", jumlah_model="6",
    bahasa="Inggris", domain="radiologi forensik (100 gambar: 50 asli, 50 diubah)", jenis="3 strategi prompt: zero-shot, minimally role-based, structured forensic",
    jumlah_prompt="100 gambar x 3 strategi x 6 model", efek="model reasoning akurasi tertinggi, puncak 74%, sensitivitas prompt lebih rendah",
    temuan="Model multimodal dengan reasoning eksplisit mengungguli non-reasoning dan menunjukkan sensitivitas prompt lebih rendah dalam mendeteksi manipulasi gambar radiologis; validasi multi-reader diperlukan.",
    keterbatasan="Hanya abstrak (SciTePress); detail tidak terbaca.", relevansi="t"),
"SR0094": dict(
    model="7 model open-source (Mistral, Gemini, LLaMA; 8B-70B)", jumlah_model="7",
    bahasa="Prancis", domain="media sosial (2.000 ulasan hotel Prancis; 5 topik)", jenis="definisi topik berbeda dari 13 partisipan (variasi prompt definisi) + penambahan topik",
    jumlah_prompt="definisi topik x model (210 perbandingan)", efek="hanya 1 dari 210 perbandingan di mana definisi bersama lebih baik signifikan daripada sensitivitas prompt",
    temuan="Variabilitas model sangat bergantung topik; pilihan model lebih menentukan daripada detail definisi topik; menambah topik dalam prompt mengubah klasifikasi topik yang sudah ada (bukti sensitivitas prompt).",
    keterbatasan="Hanya abstrak (HAL terproteksi); bahasa Prancis.", relevansi="y (bahasa non-Inggris: Prancis)"),
"SR0188": dict(
    model="13 LLM open-weight lokal", jumlah_model="13",
    bahasa="Inggris", domain="keberlanjutan (80 skenario, penilaian aktor)", jenis="3 keluarga prompt (cost, responsibility, catalyst) + 2 suhu",
    jumlah_prompt="80 skenario x 3 prompt x 2 suhu x 100 repetisi (624.000 output)", efek="cost prompt memicu ketidaksepakatan antar-model tertinggi, selisih 7,37 poin (CI 5,56-9,15 dan 5,38-9,36)",
    temuan="Definisi tugas (keluarga prompt) menggeser dukungan relatif terhadap aktor dan melebihi perbedaan suhu; penggunaan operasional harus mengungkap pilihan model, prompt, dan suhu.",
    keterbatasan="Hanya abstrak (Springer terproteksi).", relevansi="t"),
"SR0211": dict(
    model="ChatGPT", jumlah_model="1",
    bahasa="Inggris", domain="dermatologi (klasifikasi melanoma)", jenis="framing prompt (tidak dirinci)",
    jumlah_prompt="", efek="",
    temuan="Belum diekstrak: abstrak tidak tersedia di OpenAlex/Semantic Scholar/Crossref (hanya judul); judul menunjukkan framing prompt memengaruhi akurasi klasifikasi melanoma ChatGPT.",
    keterbatasan="Hanya judul yang tersedia (teks lengkap & abstrak tidak terbaca). Perlu penilai membaca teks lengkap.", relevansi="t"),
"SR0386": dict(
    model="beberapa keluarga model (tidak dirinci di abstrak)", jumlah_model="beberapa",
    bahasa="Inggris", domain="sycophancy (opini pengguna vs pengetahuan faktual)", jenis="opini pengguna (first- vs third-person) + framing keahlian/otoritas",
    jumlah_prompt="beberapa studi eksperimen + logit-lens & activation patching", efek="",
    temuan="Pernyataan opini sederhana memicu sycophancy; framing keahlian pengguna berdampak negligible; dua tahap: pergeseran preferensi output lapisan akhir lalu divergensi representasi lebih dalam; prompt orang pertama memicu sycophancy lebih tinggi daripada orang ketiga.",
    keterbatasan="Hanya abstrak (AAAI terproteksi).", relevansi="t"),
"SR0424": dict(
    model="LLM agen (model tidak dirinci di abstrak)", jumlah_model="tidak jelas",
    bahasa="Inggris", domain="dinamika opini (debat multi-ronde)", jenis="framing diskusi (sudut pandang pembingkaian)",
    jumlah_prompt="simulasi debat multi-ronde", efek="",
    temuan="Agen LLM konvergen ke kesepakatan melalui persuasi asimetris terstruktur (bukan sycophancy buta); agen lebih menerima opini yang selaras dengan framing diskusi; fallacies (relevansi, kredibilitas) mendorong perubahan opini.",
    keterbatasan="Hanya abstrak (EPJ Data Science terproteksi).", relevansi="t"),
"SR0566": dict(
    model="LLM (tidak dispesifikkan di abstrak)", jumlah_model="tidak jelas",
    bahasa="Inggris; Uzbek", domain="pragmatik/presupposition (analisis teoretis)", jenis="analisis teks yang dihasilkan LLM: triggering, projection, accommodation, failure",
    jumlah_prompt="", efek="",
    temuan="LLM mampu menghasilkan struktur dengan pemicu presupposisi, tetapi gagal mengelola presupposisi di pergeseran konteks dan asumsi kultural → simulasi pola formal, bukan pemahaman presupposisi sejati.",
    keterbatasan="Hanya abstrak (403); pendekatan teoretis, bukan eksperimen kuantitatif.", relevansi="y (bahasa non-Inggris: Uzbek)"),
"SR0647": dict(
    model="GigaChat, ChatGPT Marty, Yandex Alice", jumlah_model="3",
    bahasa="Rusia", domain="linguistik teks (genre berbeda, teks pendek)", jenis="analisis makrostruktural, leksikal-semantik, gramatikal, stilistik, pragmatik",
    jumlah_prompt="", efek="",
    temuan="Ketiga model dapat mengoordinasi definisi kata dengan konteks dan menentukan topik dari daftar kata dalam prompt; kemampuan menilai keandalan kategoris & referensial pernyataan (dengan pengecualian); analisis bahasa Rusia.",
    keterbatasan="Hanya abstrak (PDF 504/403); penilai wajib membaca teks lengkap.", relevansi="y (bahasa non-Inggris: Rusia)"),
}

NOTE_ABS = ("Batch 3 contoh format oleh asisten (1 Jan 2027) — HANYA ABSTRAK yang terbaca; "
            "teks lengkap tidak dapat diunduh (terproteksi/blokir). Penilai wajib membaca teks lengkap.")
NOTE_TITLE = ("Batch 3 (1 Jan 2027) — HANYA JUDUL yang tersedia (abstrak tidak ada di OpenAlex/S2/Crossref); "
              "penilai wajib membaca teks lengkap.")
NOTE_FULL = ("Batch 3 contoh format oleh asisten (1 Jan 2027), dibaca dari teks lengkap PDF; "
             "nama model/jumlah prompt disederhanakan dari teks — penilai wajib verifikasi ulang.")

ABS_ONLY = {"SR0052", "SR0073", "SR0076", "SR0092", "SR0094", "SR0188", "SR0211", "SR0386", "SR0424", "SR0566", "SR0647"}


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
        rid = r["record_id"]
        r["status_ekstraksi"] = ("draf_asisten (abstrak saja, 1 Jan 2027)" if rid in ABS_ONLY
                                 else "draf_asisten (teks lengkap, 1 Jan 2027)")
        r["verifikasi_penilai"] = ""
        r["catatan_penilai"] = NOTE_TITLE if rid == "SR0211" else (NOTE_ABS if rid in ABS_ONLY else NOTE_FULL)
        n += 1
    with open(CSV, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";")
        w.writeheader()
        w.writerows(rows)
    print("batch 3 terisi:", n)
    print(Counter(r["status_ekstraksi"] for r in rows))
    print("belum:", sum(1 for r in rows if r["status_ekstraksi"] == "belum"))


if __name__ == "__main__":
    main()
