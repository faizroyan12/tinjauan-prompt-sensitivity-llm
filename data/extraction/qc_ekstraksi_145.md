# QC otomatis draf ekstraksi — 145 rekaman

Dihasilkan `scripts/qc_ekstraksi.py`. **Hanya penanda prioritas verifikasi** — bukan penilaian kebenaran. Isian ekstraksi tetap `draf_asisten` sampai penilai mengisi `verifikasi_penilai`.

## Ringkasan flag

| Flag | Rekaman |
|---|---|
| abstrak_saja | 32 |
| efek_kosong | 28 |
| tanpa_doi | 18 |
| efek_tanpa_satuan_jelas | 12 |
| jumlah_prompt_kosong | 10 |
| jumlah_model_tidak_jelas | 8 |
| kandidat_non_studi_primer | 7 |
| kandidat_duplikat | 3 |
| bahasa_tidak_pasti | 1 |

Rekaman tanpa flag: **84** — SR0002, SR0003, SR0560, SR0713, SR0004, SR0005, SR0014, SR0026, SR0062, SR0064, SR0459, SR0013, SR0021, SR0032, SR0044, SR0047, SR0049, SR0083, SR0087, SR0186, SR0190, SR0191, SR0205, SR0220, SR0238, SR0292, SR0440, SR0460, SR0467, SR0520, SR0561, SR0563, SR0567, SR0715, SR0040, SR0009, SR0012, SR0025, SR0059, SR0181, SR0192, SR0007, SR0019, SR0027, SR0029, SR0030, SR0050, SR0066, SR0069, SR0077, SR0093, SR0135, SR0198, SR0200, SR0208, SR0210, SR0212, SR0226, SR0232, SR0233, SR0262, SR0263, SR0281, SR0313, SR0405, SR0471, SR0499, SR0527, SR0548, SR0557, SR0603, SR0416, SR0531, SR0067, SR0427, SR0458, SR0466, SR0489, SR0509, SR0533, SR0552, SR0579, SR0662, SR0736

## Daftar menurut prioritas verifikasi

| # | ID | Status | Flag | Model | Jumlah model | Bahasa | Tema |
|---|---|---|---|---|---|---|---|
| 1 | SR0035 | (abstrak saja, 31 Des 2026) | abstrak_saja, efek_kosong, jumlah_model_tidak_jelas, bahasa_tidak_pasti | tidak disebut di abstrak (LLM untuk konseling ortodonti) | tidak disebut | Inggris (kemungkinan Turk | PS |
| 2 | SR0107 | (abstrak saja, 1 Jan 2027) | abstrak_saja, kandidat_non_studi_primer, efek_kosong, jumlah_prompt_kosong | beberapa LLM lokal open (multi-model) | beberapa | Inggris | PS |
| 3 | SR0566 | (abstrak saja, 1 Jan 2027) | abstrak_saja, efek_kosong, jumlah_prompt_kosong, jumlah_model_tidak_jelas | LLM (tidak dispesifikkan di abstrak) | tidak jelas | Inggris; Uzbek | PRE |
| 4 | SR0851 | (abstrak saja, 1 Jan 2027) | abstrak_saja, kandidat_duplikat, efek_kosong, tanpa_doi | 3 model OpenAI (text-davinci-002/003, GPT-3.5, GPT-4) | 3 | Inggris | PS |
| 5 | SR0041 | (abstrak saja, 1 Jan 2027) | abstrak_saja, kandidat_non_studi_primer, efek_tanpa_satuan_jelas | 25 judge dari 8 vendor (tinjauan) | 25 | Inggris | PS |
| 6 | SR0046 | (abstrak saja, 1 Jan 2027) | abstrak_saja, kandidat_non_studi_primer, tanpa_doi | 21 konfigurasi LLM (OpenAI, Anthropic, Google) | 21 | Inggris | PS; OF |
| 7 | SR0061 | (abstrak saja, 1 Jan 2027) | abstrak_saja, kandidat_non_studi_primer, efek_kosong | 13 model (65 sel utama: 13 model x 5 varian prompt) | 13 | Inggris | PS |
| 8 | SR0211 | (abstrak saja, 1 Jan 2027) | abstrak_saja, efek_kosong, jumlah_prompt_kosong | ChatGPT | 1 | Inggris | FR |
| 9 | SR0424 | (abstrak saja, 1 Jan 2027) | abstrak_saja, efek_kosong, jumlah_model_tidak_jelas | LLM agen (model tidak dirinci di abstrak) | tidak jelas | Inggris | FR |
| 10 | SR0647 | (abstrak saja, 1 Jan 2027) | abstrak_saja, efek_kosong, jumlah_prompt_kosong | GigaChat, ChatGPT Marty, Yandex Alice | 3 | Rusia | PRE |
| 11 | SR0844 | (abstrak saja, 1 Jan 2027) | abstrak_saja, kandidat_duplikat, tanpa_doi | Gemma 2 2B, Phi-3 Mini 3.8B, Llama 3.2 3B, Mistral 7B, Meditron-7B | 5 | Inggris | PS |
| 12 | SR0909 | (abstrak saja, 1 Jan 2027) | abstrak_saja, tanpa_doi, efek_tanpa_satuan_jelas | 11 LLM (termasuk GPT) | 11 | Inggris | FR |
| 13 | SR0914 | (abstrak saja, 1 Jan 2027) | abstrak_saja, efek_kosong, tanpa_doi | LLM (beberapa; tidak dirinci di abstrak) | beberapa | Inggris | FR |
| 14 | SR0923 | (abstrak saja, 1 Jan 2027) | abstrak_saja, jumlah_prompt_kosong, tanpa_doi | berbagai model Transformer (model-agnostic) | beberapa | Inggris | FR |
| 15 | SR0076 | (abstrak saja, 1 Jan 2027) | abstrak_saja, efek_tanpa_satuan_jelas | GPT-4o, Claude Sonnet 4.6, Mistral Small, Gemini 2.5 Flash | 4 | Prancis | PS |
| 16 | SR0094 | (abstrak saja, 1 Jan 2027) | abstrak_saja, efek_tanpa_satuan_jelas | 7 model open-source (Mistral, Gemini, LLaMA; 8B-70B) | 7 | Prancis | PS |
| 17 | SR0204 | (abstrak saja, 1 Jan 2027) | abstrak_saja, tanpa_doi | ChatGPT, Claude, Gemini, Grok (4 LLM) | 4 | Inggris | FR |
| 18 | SR0228 | (abstrak saja, 1 Jan 2027) | abstrak_saja, efek_kosong | Claude Sonnet 4, Gemini 2.5 Flash | 2 | Inggris | FR |
| 19 | SR0386 | (abstrak saja, 1 Jan 2027) | abstrak_saja, efek_kosong | beberapa keluarga model (tidak dirinci di abstrak) | beberapa | Inggris | FR |
| 20 | SR0640 | (abstrak saja, 31 Des 2026) | abstrak_saja, efek_kosong | ChatGPT 3.5 | 1 | Prancis; Italia | PRE |
| 21 | SR0855 | (abstrak saja, 1 Jan 2027) | abstrak_saja, tanpa_doi | 7 LLM (tidak dirinci di abstrak) | 7 | Inggris | PS; PR |
| 22 | SR0866 | (abstrak saja, 1 Jan 2027) | abstrak_saja, tanpa_doi | LLM (beberapa, tidak dirinci di abstrak) | beberapa | Inggris | PS; PR |
| 23 | SR0881 | (abstrak saja, 1 Jan 2027) | abstrak_saja, tanpa_doi | Gemma3 27B (utama); pembanding ChatGPT 4o-mini, Llama4 Scout, Magistra | beberapa | Inggris | PS; OF; PR |
| 24 | SR0897 | (abstrak saja, 1 Jan 2027) | abstrak_saja, tanpa_doi | VLM medis (beberapa) | beberapa | Inggris | PS |
| 25 | SR0912 | (abstrak saja, 1 Jan 2027) | abstrak_saja, tanpa_doi | OpenAI o3-mini, DeepSeek Reasoner, xAI Grok 2, Mistral | 4 | Inggris | FR; PR |
| 26 | SR0916 | (abstrak saja, 1 Jan 2027) | abstrak_saja, tanpa_doi | LLM (beberapa) | beberapa | Inggris | FR |
| 27 | SR0921 | (abstrak saja, 1 Jan 2027) | abstrak_saja, tanpa_doi | Gemma 3 12B | 1 | Inggris | FR |
| 28 | SR0052 | (abstrak saja, 1 Jan 2027) | abstrak_saja | Llama3.2 (3B), Phi-4 (14B), LLaVA (7B), Mistral (7B), DeepSeek-R1 (8B) | 5 | Inggris | PS |
| 29 | SR0073 | (abstrak saja, 1 Jan 2027) | abstrak_saja | ChatGPT-4, Gemini 1.5 Pro (non-reasoning); ChatGPT-5.1, Gemini 3 (reas | 4 | Inggris | PS |
| 30 | SR0092 | (abstrak saja, 1 Jan 2027) | abstrak_saja | 6 multimodal LLM (reasoning & non-reasoning) | 6 | Inggris | OF; PR |
| 31 | SR0188 | (abstrak saja, 1 Jan 2027) | abstrak_saja | 13 LLM open-weight lokal | 13 | Inggris | FR |
| 32 | SR0369 | (abstrak saja, 1 Jan 2027) | abstrak_saja | 6 model pada 3 skala (0.5B-7B+) + Falcon3-Mamba-7B (SSM) | beberapa | Inggris | FR |
| 33 | SR0022 | (teks lengkap, 31 Des 2026) | kandidat_non_studi_primer, efek_kosong, jumlah_prompt_kosong, jumlah_model_tidak_jelas | tidak jelas (catatan teknis; observasi multi-sesi) | tidak jelas | Inggris | PS; PRE |
| 34 | SR0024 | (teks lengkap, 31 Des 2026) | kandidat_non_studi_primer, efek_kosong, jumlah_prompt_kosong, jumlah_model_tidak_jelas | tidak jelas (catatan teknis) | tidak jelas | Inggris | FR; PS |
| 35 | SR0535 | (teks lengkap, 1 Jan 2027) | kandidat_non_studi_primer, efek_kosong, jumlah_prompt_kosong | konseptual (tidak ada model tunggal) | tidak berlaku | Inggris | FR |
| 36 | SR0038 | (teks lengkap, 31 Des 2026) | jumlah_model_tidak_jelas, tanpa_doi | LLM generatif (disebut GPT, PaLM, LLaMA; eksperimen pada satu/beberapa | tidak disebut eksplisit | Inggris | PS |
| 37 | SR0053 | (teks lengkap, 1 Jan 2027) | efek_kosong, jumlah_model_tidak_jelas | model embedding (tidak disebut di abstrak) | tidak jelas | Inggris | PS |
| 38 | SR0070 | (teks lengkap, 1 Jan 2027) | jumlah_prompt_kosong, jumlah_model_tidak_jelas | model generasi teks (tidak dirinci) | tidak jelas | Inggris | PR |
| 39 | SR0075 | (teks lengkap, 1 Jan 2027) | efek_kosong, tanpa_doi | GPT-4o-mini (agen) | 1 | Inggris | FR; PS |
| 40 | SR0898 | (teks lengkap, 1 Jan 2027) | tanpa_doi, efek_tanpa_satuan_jelas | Qwen3-Coder, DeepSeek-Coder, Qwen2.5 (coding LLM) | 3 | Inggris | PR |
| 41 | SR0001 | (teks lengkap, 31 Des 2026) | efek_kosong | Llama 3.1, Mistral, Mistral-Nemo (beberapa LLM) | beberapa | Inggris | PS |
| 42 | SR0010 | (teks lengkap, 1 Jan 2027) | efek_tanpa_satuan_jelas | 25 LLM judge dari 6-8 vendor (GPT, Claude, Gemini, DeepSeek, Qwen, Lla | 25 | Inggris | PS |
| 43 | SR0016 | (teks lengkap, 31 Des 2026) | efek_tanpa_satuan_jelas | GPT-3.5 (text-davinci-002/003), ChatGPT, GPT-4 (3 model OpenAI) | 3 | Inggris | PS |
| 44 | SR0051 | (teks lengkap, 1 Jan 2027) | efek_tanpa_satuan_jelas | ChatGPT, Claude, Gemini (3 sistem konsumen) | 3 | Inggris | PS |
| 45 | SR0055 | (teks lengkap, 1 Jan 2027) | efek_kosong | ChatGPT 4o-mini, Claude 3.5 Sonnet, Gemini 2.5 Flash | 3 | Inggris | PS |
| 46 | SR0060 | (teks lengkap, 1 Jan 2027) | efek_tanpa_satuan_jelas | Qwen3-4B-Instruct, Llama-3.1-8B-Instruct, Mistral-7B-Instruct | 3 | Inggris | PS |
| 47 | SR0088 | (teks lengkap, 1 Jan 2027) | efek_tanpa_satuan_jelas | 8 LLM judge: GPT-3.5-turbo, GPT-4.1-nano, GPT-4.1, LLaMA-3.1-8B, LLaMA | 8 | Inggris | PS; PR |
| 48 | SR0193 | (teks lengkap, 1 Jan 2027) | efek_kosong | Llama-3.3-70B, Gemma-4-31B, Qwen3.5-9B | 3 | Inggris | FR |
| 49 | SR0197 | (teks lengkap, 1 Jan 2027) | efek_tanpa_satuan_jelas | Qwen2.5-1.5B-Instruct (fine-tuned) | 1 | Inggris | FR |
| 50 | SR0221 | (teks lengkap, 1 Jan 2027) | kandidat_duplikat | Gemma 3 12B | 1 | Inggris | FR |
| 51 | SR0257 | (teks lengkap, 1 Jan 2027) | efek_kosong | Llama-3.1-8B-Instruct, Mistral-7B, Qwen2.5-14B, DeepSeek-R1 (fine-tuni | beberapa | Inggris | FR |
| 52 | SR0439 | (teks lengkap, 1 Jan 2027) | efek_kosong | Gemini-3-Pro, Qwen3-VL, ChatGPT (berbagai Vid-LLM) | beberapa | Inggris | PR |
| 53 | SR0525 | (teks lengkap, 1 Jan 2027) | jumlah_prompt_kosong | GPT-5.1, GPT-3.5, GPT-4o | 3 | Inggris | FR |
| 54 | SR0562 | (teks lengkap, 31 Des 2026) | efek_tanpa_satuan_jelas | 6 baseline (termasuk GPT-3 text-davinci-003, Llama 3.1/3.2/3.3, Mistra | 6 | Inggris | PRE |
| 55 | SR0565 | (teks lengkap, 31 Des 2026) | efek_kosong | 4 varian BERT open-source | 4 | Inggris | PRE |
| 56 | SR0568 | (teks lengkap, 1 Jan 2027) | efek_kosong | GPT-4o, Llama-3-8B, Mistral-7B-v0.3 | 3 | Inggris | PRE |
| 57 | SR0569 | (teks lengkap, 1 Jan 2027) | efek_kosong | GPT-5, Gemini-2.5-Flash, Llama-3.1-8B-Instruct, Qwen2.5-7B-Instruct | 4 | Inggris | PRE |
| 58 | SR0574 | (teks lengkap, 1 Jan 2027) | efek_kosong | satu LLM state-of-the-art (tidak disebut spesifik di abstrak) | 1 | Inggris | PRE |
| 59 | SR0642 | (teks lengkap, 1 Jan 2027) | efek_kosong | 6 LLM (ChatGPT, Claude Sonnet 4.5, DeepSeek-R1, dll.) | 6 | Inggris | PRE |
| 60 | SR0649 | (teks lengkap, 31 Des 2026) | efek_kosong | GPT-4 | 1 | Prancis; Italia | PRE |
| 61 | SR0892 | (teks lengkap, 1 Jan 2027) | tanpa_doi | Llama-3-70B, Llama-2-13B, GPT-4, Claude 3.5 Sonnet, Llama 3.1 405B (be | beberapa | Inggris | OF; PR |
| 62 | SR0002 | (teks lengkap, 31 Des 2026) | - | 8 LLM (Llama3, Qwen1.5, Mistral, Claude 3.5 Sonnet, GPT-4, dll.) | 8 | Inggris | PS |
| 63 | SR0003 | (teks lengkap, 31 Des 2026) | - | Llama-2 (7B/13B base & chat), Llama-3 base, Mistral base, GPT-3.5 (8 m | 8 | Inggris | PS; OF |
| 64 | SR0004 | (teks lengkap, 31 Des 2026) | - | 7 LLM (GPT-4, GPT-4.1, Gemini 2.0 Flash, Gemma-2, Llama-3.1, Qwen-2, M | 7 | Inggris | PS |
| 65 | SR0005 | (teks lengkap, 31 Des 2026) | - | 26 LLM dari 7 keluarga (Gemma2, Llama3.1/3.2, Mistral, dll.) | 26 | Inggris | PS |
| 66 | SR0007 | (teks lengkap, 1 Jan 2027) | - | frontier & open-weight (GPT-5, Claude Opus 4.5, GPT-4o, Phi-4, Qwen3-3 | beberapa | Inggris | PS; PR |
| 67 | SR0009 | (teks lengkap, 1 Jan 2027) | - | GPT-4o, DeepSeek, ChatGPT, Llama-70B (beberapa) | beberapa | Inggris | PS; OF |
| 68 | SR0012 | (teks lengkap, 1 Jan 2027) | - | 13 LLM open & closed-source (Llama-3.1/3.2, Mistral-7B, Gemma-2, GPT-4 | 13 | Inggris | PS; PR |
| 69 | SR0013 | (teks lengkap, 31 Des 2026) | - | 9 LLM open-weight (Gemma-2-9B, Llama-3.1/3.2/3.3, Mistral-7B, Qwen2.5/ | 9 | Inggris | FR; PS |
| 70 | SR0014 | (teks lengkap, 31 Des 2026) | - | FLAN-T5, Mistral-7B, Llama3-8B/70B, GPT-3.5/4 (beberapa backbone) | beberapa | Inggris | PS |
| 71 | SR0019 | (teks lengkap, 1 Jan 2027) | - | Llama-2-13B, Llama-3.1-8B, Llama-3.2-3B, Qwen3-4B, Gemma-3-4B, GPT-3.5 | beberapa | Inggris | PS |
| 72 | SR0021 | (teks lengkap, 31 Des 2026) | - | 50 LLM open-source (Llama-2, Mistral-7B, Qwen1.5/2/2.5/3, dll.) | 50 | Inggris | PS |
| 73 | SR0025 | (teks lengkap, 1 Jan 2027) | - | Qwen2-VL-7B-Instruct, Gemini, GPT-4o (VLM) | beberapa | Inggris | PS |
| 74 | SR0026 | (teks lengkap, 31 Des 2026) | - | 8 model Llama/Qwen/Gemma (1.5B-9B) + GPT-4.1 + DeepSeek V3 | 10 | Inggris | PS; PR |
| 75 | SR0027 | (teks lengkap, 1 Jan 2027) | - | GPT-3.5, Llama3, ClinicalBERT, BioLlama3, BioBERT | 5 | Inggris | PS; PR |
| 76 | SR0029 | (teks lengkap, 1 Jan 2027) | - | MedGemma-4B & MedGemma-27B | 2 | Inggris | PS; OF |
| 77 | SR0030 | (teks lengkap, 1 Jan 2027) | - | 5 model open-weight (Mistral, Gemma, DeepSeek-Coder, Falcon, CodeLlama | 5 | Inggris | PS |
| 78 | SR0032 | (teks lengkap, 31 Des 2026) | - | GPT-5.4, Claude Opus 4.6, Gemini 3 Flash (3 frontier) | 3 | Inggris | PS |
| 79 | SR0040 | (teks lengkap, 1 Jan 2027) | - | Llama-3-Instruct (HPC) | 1 | Inggris | PS; PR |
| 80 | SR0044 | (teks lengkap, 31 Des 2026) | - | GPT-4o, Qwen (2.5-7B), Llama (3) | 3 | Inggris | PS |
| 81 | SR0047 | (teks lengkap, 31 Des 2026) | - | Qwen-2.5 (0.5B/1.5B), Gemma-2-2B, Llama-3.2-1B (on-device) + Gemini-2. | beberapa | Inggris | PS; OF |
| 82 | SR0049 | (teks lengkap, 1 Jan 2027) | - | WavLM-large + Vicuna-7B (juga diuji Llama 3 8B) | 1-2 | Inggris | PS; OF |
| 83 | SR0050 | (teks lengkap, 1 Jan 2027) | - | Llama-3.1-8B, Llama-3.2-3B, Qwen2.5-7B/14B | beberapa | Inggris | PS; PR |
| 84 | SR0059 | (teks lengkap, 1 Jan 2027) | - | GPT-5-mini, GPT-4.1-mini, GPT-4o-mini | 3 | Inggris | PS |
| 85 | SR0062 | (teks lengkap, 31 Des 2026) | - | GPT-4.1, GPT-4, Gemini 2.5 Flash, Qwen, Llama-3.3, DeepSeek | 6+ | Slovakia (low-resource) | PS; PR |
| 86 | SR0064 | (teks lengkap, 31 Des 2026) | - | Model vision-language (Qwen-VL, GPT-4, LLaVA, dll.) | beberapa | Inggris | PS |
| 87 | SR0066 | (teks lengkap, 1 Jan 2027) | - | GPT-5.4 mini, Gemini 2.5 Flash, Jais-2-8B-Chat | 3 | Arab (prompt Inggris) | PS |
| 88 | SR0067 | (teks lengkap, 1 Jan 2027) | - | 4 keluarga instruction-tuned (Gemma, Llama, Mistral, Qwen) | 4 | Inggris | PR |
| 89 | SR0069 | (teks lengkap, 1 Jan 2027) | - | Qwen2.5-1.5B/3B, SmolLM2-1.7B, Phi-3.5-Mini | 4 | Inggris | PS |
| 90 | SR0077 | (teks lengkap, 1 Jan 2027) | - | CLIP, BLIP-VQA, GPT-4o, LLaVA-1.5-7B, Qwen2.5VL-7B-Instruct | 5 | Inggris | PS |
| 91 | SR0083 | (teks lengkap, 1 Jan 2027) | - | Qwen2.5-0.5B/1.5B, Llama-3.2-1B (uji hingga 7B) | beberapa | Inggris | PR |
| 92 | SR0087 | (teks lengkap, 1 Jan 2027) | - | Qwen2.5-7B, Llama-3.1-8B, Gemma-3-4B, Mistral-7B (instruction-tuned) | 4 | Inggris | PS; PR |
| 93 | SR0093 | (teks lengkap, 1 Jan 2027) | - | Gemini 2.5 Flash | 1 | Inggris | FR; PS |
| 94 | SR0135 | (teks lengkap, 1 Jan 2027) | - | Gemma 2 2B, Phi-3 Mini 3.8B, Llama 3.2 3B, Mistral 7B, Meditron-7B | 5 | Inggris | PS |
| 95 | SR0181 | (teks lengkap, 1 Jan 2027) | - | GPT-4o-mini, Mistral-7B, Phi-3-mini (SLM) | 3 | Inggris | PS; OF |
| 96 | SR0186 | (teks lengkap, 1 Jan 2027) | - | 5 LLM open-weight (Llama-3.1-8B, Llama-3.3-70B, Llama-4-Maverick, Deep | 5 | Inggris | FR |
| 97 | SR0190 | (teks lengkap, 1 Jan 2027) | - | Qwen2.5-VL-7B, Gemma3-12B, Qwen3-VL, GLM4.1V, Phi-4, GPT-5.1 (beberapa | beberapa | Inggris | FR |
| 98 | SR0191 | (teks lengkap, 1 Jan 2027) | - | Llama-3.2-3B, Qwen2.5-3B/7B/14B, Llama-3.1-8B, Gemma3-4B/12B | 7 | Inggris | FR |
| 99 | SR0192 | (teks lengkap, 1 Jan 2027) | - | 4 frontier LLM (Claude Sonnet 4.5, Gemini 2.5 Pro, GPT-5-mini, Grok-4) | 4 | Inggris | FR |
| 100 | SR0198 | (teks lengkap, 1 Jan 2027) | - | 9 model (Studi 1), 20 model/8 provider (Studi 2) | 20 | Inggris | FR; PR |
| 101 | SR0200 | (teks lengkap, 1 Jan 2027) | - | 82 model dari 11 keluarga | 82 | Inggris | FR |
| 102 | SR0205 | (teks lengkap, 1 Jan 2027) | - | ChatGPT (satu LLM; GPT-5.2 disebut) | 1 | Inggris | FR |
| 103 | SR0208 | (teks lengkap, 1 Jan 2027) | - | 8 LLM (GPT-5.1, Claude Sonnet 4.5, Llama 4 Maverick, Qwen3, dll.) | 8 | Inggris | FR; PS |
| 104 | SR0210 | (teks lengkap, 1 Jan 2027) | - | Qwen2.5-7B, GPT-5-mini, Claude-Sonnet-5, Llama-3.1-8B, Qwen3.6-27B, Ge | beberapa | Inggris | FR |
| 105 | SR0212 | (teks lengkap, 1 Jan 2027) | - | GPT-4o, GPT-5.4, Claude Haiku 4.5, Claude Sonnet 4.6, Gemini 2.5 Flash | 6 | Inggris | FR |
| 106 | SR0220 | (teks lengkap, 1 Jan 2027) | - | Claude 3.5 Sonnet, GPT-4o, Gemini 1.5 Pro (3 frontier) | 3 | Inggris | FR |
| 107 | SR0226 | (teks lengkap, 1 Jan 2027) | - | 7 LLM (GPT-5, GPT-4o-mini, GPT-4.1-mini, Qwen3-VL, Claude Sonnet 4.6,  | 7 | Inggris | FR; PS |
| 108 | SR0232 | (teks lengkap, 1 Jan 2027) | - | GPT-5 (utama), GPT-4o | 2 | Inggris | FR |
| 109 | SR0233 | (teks lengkap, 1 Jan 2027) | - | 10 LLM (Claude Haiku 5.5, Gemini 3.1 Flash, Qwen 3.6 27B, Gemma 3 27B, | 10 | Inggris | FR |
| 110 | SR0238 | (teks lengkap, 1 Jan 2027) | - | 5 model instruction-tuned open-weight (Mistral, Llama 3.1, Qwen 2.5, G | 5 | Inggris | FR |
| 111 | SR0262 | (teks lengkap, 1 Jan 2027) | - | 6 model (Llama 4 Scout, Claude Sonnet 4.6, Gemma, Mistral, dll.) | 6 | Inggris | FR; PRE |
| 112 | SR0263 | (teks lengkap, 1 Jan 2027) | - | 14 LLM judge (GPT-5, GPT-5-mini, Qwen2.5, Qwen3, Llama, GPT-4o, dll.) | 14 | Inggris | FR; PS |
| 113 | SR0281 | (teks lengkap, 1 Jan 2027) | - | GPT-4.1, GPT-4o, GPT-4o-mini, Gemini 2.5 Flash, Qwen3 235B, Llama 4 Ma | 6 | Inggris | FR; PS; PR |
| 114 | SR0292 | (teks lengkap, 1 Jan 2027) | - | Qwen3-30B, Qwen3.5, Phi-3.5-MoE, Llama-3.3-70B, Qwen3-235B (MLLM) | beberapa | Multibahasa (code-switchi | FR |
| 115 | SR0313 | (teks lengkap, 1 Jan 2027) | - | GPT-5, Claude Sonnet 4.6, Gemini 3.1 Pro, Mistral Large | 4 | Inggris | FR |
| 116 | SR0405 | (teks lengkap, 1 Jan 2027) | - | 14 LLM (Qwen3-8B/32B, Gemma-3-12B, Mistral-Small-3, Llama 3/4, dll.) | 14 | Inggris | FR |
| 117 | SR0416 | (teks lengkap, 1 Jan 2027) | - | GPT-3.5, GPT-4, Llama-2-7B/13B/70B, Mistral-7B, PaLM (beberapa) | beberapa | Inggris | PR |
| 118 | SR0427 | (teks lengkap, 1 Jan 2027) | - | Llama, Qwen, GPT (3 model) | 3 | Multibahasa | PRE; PR |
| 119 | SR0440 | (teks lengkap, 1 Jan 2027) | - | GPT-4o, GPT-4o-mini, Claude-Sonnet-4, Claude-3.5-Haiku, Gemini-2.5-Fla | 7 | Inggris | PR |
| 120 | SR0458 | (teks lengkap, 1 Jan 2027) | - | 19 LLM (GPT-3.5, GPT-4o-mini, GPT-5, Claude 3.5/4.5, Gemini 2.5, Gemma | 19 | Inggris | PR |
| 121 | SR0459 | (teks lengkap, 31 Des 2026) | - | GPT-4o, GPT-4o mini, Llama-3 (8B/70B Instruct) (3 model) | 3 | Inggris | PR |
| 122 | SR0460 | (teks lengkap, 1 Jan 2027) | - | GPT-4.1-mini, GPT-4.1, Qwen2.5-7B, Llama-3.1-8B, Mistral-7B | 4-5 | Inggris | FR |
| 123 | SR0466 | (teks lengkap, 1 Jan 2027) | - | Claude Sonnet 5, GPT-5.6 Terra, Gemini 3.1 Pro, DeepSeek V4 Pro, 3 Olm | 7 | Inggris | PRE |
| 124 | SR0467 | (teks lengkap, 1 Jan 2027) | - | Grok 4.1, GPT-4.1, GPT-4o, Mistral Large, Claude 3.5 Sonnet, DeepSeek  | beberapa | Inggris | FR |
| 125 | SR0471 | (teks lengkap, 1 Jan 2027) | - | 11 frontier model (GPT-5-mini, GPT-5.6, Gemini 3.1/3.5, Claude Haiku/S | 11 | Inggris | PS |
| 126 | SR0489 | (teks lengkap, 1 Jan 2027) | - | GPT-5-nano, GPT-5.2, Gemini 3 Pro, Claude Sonnet/Opus 4.5, DeepSeek V3 | beberapa | Inggris | PR |
| 127 | SR0499 | (teks lengkap, 1 Jan 2027) | - | Claude Sonnet 4 (multi-agen DEF Arbitration) | beberapa instansiasi | Inggris | FR |
| 128 | SR0509 | (teks lengkap, 1 Jan 2027) | - | 56 model open-weight (OLMo2, Gemma 2/3, Qwen 2.5/3, LLaMA 3.2; 0.3B-32 | 56 | Inggris | PR |
| 129 | SR0520 | (teks lengkap, 1 Jan 2027) | - | Gemma-3-12B 4-bit quantized | 1 | Turki | PR |
| 130 | SR0527 | (teks lengkap, 1 Jan 2027) | - | 106 model (GPT-5, GPT-4.1, GPT-4o, Claude, Grok, dll.) | 106 | Inggris | PS |
| 131 | SR0531 | (teks lengkap, 1 Jan 2027) | - | 22 model (GPT-5, GPT-4.1, Claude Sonnet 4.5, GPT-4, Qwen 2.5-1.5B, Gro | 22 | Inggris | PR |
| 132 | SR0533 | (teks lengkap, 1 Jan 2027) | - | LLaVA-Med, MedGemma (medical VLM) | 2 | Inggris | PR |
| 133 | SR0548 | (teks lengkap, 1 Jan 2027) | - | Claude Code & ChatGPT (LLM sebagai analis statistik) | 2 | Inggris | FR |
| 134 | SR0552 | (teks lengkap, 1 Jan 2027) | - | Gemini 3.5 Flash-Lite | 1 | Inggris | PRE |
| 135 | SR0557 | (teks lengkap, 1 Jan 2027) | - | GPT-5.2, Gemini 3 Flash, Claude Sonnet 4.5 | 3 | Inggris | FR |
| 136 | SR0560 | (teks lengkap, 31 Des 2026) | - | InstructGPT, ChatGPT, GPT-4, Bing Copilot | 4 | Inggris | PRE; PR |
| 137 | SR0561 | (teks lengkap, 1 Jan 2027) | - | DeBERTa-v3-large (baseline), LLaMA-3.1-8B-Instruct, Gemma-3-12B-it (+  | 3-5 | Inggris | PRE |
| 138 | SR0563 | (teks lengkap, 1 Jan 2027) | - | GPT-5, Gemini-2.5-Pro, Claude-4-Sonnet, GPT-4o, Gemini-1.5-Pro, DeepSe | beberapa frontier | Inggris | PRE |
| 139 | SR0567 | (teks lengkap, 1 Jan 2027) | - | OLMo-2-13B-Instruct, Llama-3.3-70B-Instruct, DeepSeek-R1-Distill-Llama | 4 | Inggris | PRE |
| 140 | SR0579 | (teks lengkap, 1 Jan 2027) | - | GPT-4o (penerima skill), GPT-5.4 (optimizer), 7 LLM pembanding | 7 | Inggris | PRE |
| 141 | SR0603 | (teks lengkap, 1 Jan 2027) | - | Qwen3-4B-Base, Qwen3-8B, Pythia-2.8B (fine-tuned) | 3 | Inggris; Tionghoa | FR; PRE |
| 142 | SR0662 | (teks lengkap, 1 Jan 2027) | - | GPT-4o, Claude Sonnet 4.5, Gemini 2.0 Flash | 3 | Inggris | PRE |
| 143 | SR0713 | (teks lengkap, 31 Des 2026) | - | LLaMA-2 (7B/13B/70B), Falcon, GPT-3.5, ChatGPT (beberapa LLM open-sour | beberapa (LLaMA-2, Falcon, GPT-3.5) | Inggris | OF |
| 144 | SR0715 | (teks lengkap, 1 Jan 2027) | - | Mistral-7B, Llama-3.1-8B/70B, Qwen2.5-72B, GPT-4o, Mistral-Large, Deep | beberapa | Inggris | PR |
| 145 | SR0736 | (teks lengkap, 1 Jan 2027) | - | 5 model open-weight reasoning (DeepSeek-R1, Qwen3-4B, Llama-8B, Qwen-1 | 5 | Inggris | PR |
