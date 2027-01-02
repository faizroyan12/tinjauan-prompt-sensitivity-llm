# Sintesis bertabulasi — 145 rekaman ekstraksi (draf asisten, diperbarui 2 Jan 2027)

Sumber: `data/extraction/paket_ekstraksi_145.csv`. Dihitung oleh `scripts/synthesize_145.py`. **Semua isian ekstraksi masih `draf_asisten`.** Kolom `verifikasi_penilai` berisi **USULAN ASISTEN** untuk 145/145 rekaman (y 131; koreksi 2; ragu 2; t 10) dan **belum diverifikasi penilai manusia** (145/145 belum terverifikasi penilai). Kategori domain dan arah temuan adalah **saran otomatis berbasis kata kunci** — bukan hasil penilaian manual; wajib diperiksa penilai sebelum dipakai di naskah. Jumlah tema tidak saling eksklusif.

## 1. Karakteristik sumber

| Karakteristik | Jumlah |
|---|---|
| Total rekaman paket ekstraksi | 145 |
| Dibaca teks lengkap (draf asisten) | 113 |
| Hanya abstrak/halaman | 32 |
| Terisi usulan asisten (`verifikasi_penilai`) | 145 (y 131; koreksi 2; ragu 2; t 10) |
| Belum diverifikasi penilai manusia | 145 |
| Tipe: preprint | 75 |
| Tipe: conference-paper | 40 |
| Tipe: article | 21 |
| Tipe: other | 4 |
| Tipe: book-chapter | 2 |
| Tipe: report | 1 |
| Tipe: peer-review | 1 |
| Tipe: dissertation | 1 |

**Tahun publikasi (metadata):** 2023 (4); 2024 (9); 2025 (27); 2026 (105)

## 2. Tema manipulasi (multi-label, dari kolom `jenis_manipulasi`)

| Tema | Rekaman |
|---|---|
| prompt sensitivity/variation | 65 |
| framing | 50 |
| prompt robustness/perturbation | 35 |
| presupposition/false premise | 22 |
| order/format | 11 |
| _rekaman dengan >1 tema_ | 36 |

## 3. Kategori domain tugas (saran otomatis)

| Kategori | Rekaman |
|---|---|
| Kesehatan & kedokteran | 24 |
| Klasifikasi & NLU umum | 21 |
| QA & benchmark umum | 17 |
| Politik, sosial & bias | 17 |
| Sycophancy & tekanan pengguna | 16 |
| Penilaian LLM (LLM-as-a-Judge) | 11 |
| Matematika, logika & penalaran | 9 |
| Pengambilan keputusan & ekonomi | 8 |
| Pemrograman & keamanan | 8 |
| Perilaku/identitas agen & LLM | 7 |
| Lainnya / umum | 4 |
| Multimodal & vision-language | 3 |

## 4. Jumlah model yang diuji

| Rentang jumlah model | Rekaman |
|---|---|
| 1 model | 14 |
| 2-4 model | 42 |
| 5-9 model | 29 |
| >=10 model | 20 |
| beberapa (tidak dirinci) | 32 |
| tidak disebut | 8 |

**Keluarga model yang disebut (saran otomatis dari kolom `model_dipakai`; multi-label, nama model adalah draf asisten):**

| Keluarga | Rekaman menyebut |
|---|---|
| GPT / ChatGPT / OpenAI | 80 |
| Llama (Meta) | 63 |
| Qwen (Alibaba) | 46 |
| Mistral | 35 |
| Claude (Anthropic) | 35 |
| Gemini (Google) | 34 |
| Gemma (Google) | 30 |
| DeepSeek | 21 |
| Phi (Microsoft) | 8 |
| Grok (xAI) | 7 |
| PaLM | 2 |

## 5. Bahasa pengujian

- Hanya Inggris (atau tidak menyebut bahasa lain): **133** rekaman
- Menyebut bahasa non-Inggris / multibahasa: **12** rekaman

| ID | Bahasa |
|---|---|
| SR0062 | Slovakia (low-resource) |
| SR0066 | Arab (prompt Inggris) |
| SR0076 | Prancis |
| SR0094 | Prancis |
| SR0292 | Multibahasa (code-switching) |
| SR0427 | Multibahasa |
| SR0520 | Turki |
| SR0566 | Inggris; Uzbek |
| SR0603 | Inggris; Tionghoa |
| SR0640 | Prancis; Italia |
| SR0647 | Rusia |
| SR0649 | Prancis; Italia |

**Relevansi Indonesia:** 135 rekaman diberi `t` dan 10 rekaman (`y`) dijadikan contoh bahasa non-Inggris yang relevan sebagai pembanding; tidak ada satu pun yang menguji bahasa Indonesia secara empiris.

## 6. Arah temuan (saran otomatis dari kata kunci)

| Arah | Rekaman |
|---|---|
| campuran / bergantung kondisi | 59 |
| menurunkan performa/kualitas | 54 |
| tidak terklasifikasi (saran otomatis) | 18 |
| meningkatkan performa/kualitas | 14 |

## 7. Silang tema × domain (saran otomatis)

| Tema | Kesehatan & kedokteran | Klasifikasi & NLU umum | QA & benchmark umum | Politik, sosial & bias | Sycophancy & tekanan pengguna | Penilaian LLM (LLM-as-a-Judge) | Matematika, logika & penalaran | Pengambilan keputusan & ekonomi | Pemrograman & keamanan | Perilaku/identitas agen & LLM | Lainnya / umum | Multimodal & vision-language |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| prompt sensitivity/variation | 12 | 9 | 8 | 5 | 3 | 10 | 7 | 4 | 3 | 2 | 1 | 1 |
| framing | 9 | 3 | 1 | 8 | 12 | 2 | 1 | 3 | 3 | 5 | 2 | 1 |
| prompt robustness/perturbation | 6 | 3 | 9 | 1 | 1 | 2 | 6 | 3 | 2 | 1 | 0 | 1 |
| presupposition/false premise | 3 | 7 | 2 | 4 | 3 | 0 | 1 | 0 | 0 | 1 | 1 | 0 |
| order/format | 2 | 2 | 3 | 0 | 0 | 1 | 1 | 0 | 0 | 2 | 0 | 0 |

## 8. Catatan kualitas yang memengaruhi sintesis

- Kandidat non-studi-primer / tidak eligible (dari catatan ekstraksi): SR0022, SR0024, SR0041, SR0046, SR0061, SR0107, SR0535
- Kandidat duplikat: SR0851, SR0221, SR0844
- Rekaman `abstrak saja` tidak boleh dijadikan dasar klaim angka tanpa verifikasi teks lengkap.
- Semua nama model, jumlah prompt, dan angka efek adalah ringkasan asisten dari teks — belum diverifikasi.

## 9. Tabel sintesis ringkas (untuk lampiran)

| ID | Tahun | Tema | Domain (saran) | Model (bucket) | Bahasa | Arah (saran) |
|---|---|---|---|---|---|---|
| SR0001 | 2025 | PS | QA & benchmark umum | beberapa (tidak dirinci) | Inggris | tidak terklasifikasi (saran otomatis) |
| SR0002 | 2024 | PS | QA & benchmark umum | 5-9 model | Inggris | menurunkan performa/kualitas |
| SR0003 | 2024 | PS; OF | QA & benchmark umum | 5-9 model | Inggris | menurunkan performa/kualitas |
| SR0004 | 2025 | PS | QA & benchmark umum | 5-9 model | Inggris | menurunkan performa/kualitas |
| SR0005 | 2025 | PS | Politik, sosial & bias | >=10 model | Inggris | campuran / bergantung kondisi |
| SR0007 | 2026 | PS; PR | QA & benchmark umum | beberapa (tidak dirinci) | Inggris | menurunkan performa/kualitas |
| SR0009 | 2025 | PS; OF | QA & benchmark umum | beberapa (tidak dirinci) | Inggris | menurunkan performa/kualitas |
| SR0010 | 2026 | PS | Penilaian LLM (LLM-as-a-Judge) | >=10 model | Inggris | menurunkan performa/kualitas |
| SR0012 | 2025 | PS; PR | Matematika, logika & penalaran | >=10 model | Inggris | menurunkan performa/kualitas |
| SR0013 | 2026 | FR; PS | Sycophancy & tekanan pengguna | 5-9 model | Inggris | campuran / bergantung kondisi |
| SR0014 | 2025 | PS | Klasifikasi & NLU umum | beberapa (tidak dirinci) | Inggris | meningkatkan performa/kualitas |
| SR0016 | 2023 | PS | Pengambilan keputusan & ekonomi | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0019 | 2026 | PS | Klasifikasi & NLU umum | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0021 | 2026 | PS | QA & benchmark umum | >=10 model | Inggris | menurunkan performa/kualitas |
| SR0022 | 2026 | PS; PRE | Matematika, logika & penalaran | tidak disebut | Inggris | menurunkan performa/kualitas |
| SR0024 | 2026 | FR; PS | Matematika, logika & penalaran | tidak disebut | Inggris | menurunkan performa/kualitas |
| SR0025 | 2025 | PS | Klasifikasi & NLU umum | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0026 | 2025 | PS; PR | Matematika, logika & penalaran | >=10 model | Inggris | meningkatkan performa/kualitas |
| SR0027 | 2026 | PS; PR | Kesehatan & kedokteran | 5-9 model | Inggris | menurunkan performa/kualitas |
| SR0029 | 2026 | PS; OF | Kesehatan & kedokteran | 2-4 model | Inggris | menurunkan performa/kualitas |
| SR0030 | 2026 | PS | Pemrograman & keamanan | 5-9 model | Inggris | menurunkan performa/kualitas |
| SR0032 | 2026 | PS | Penilaian LLM (LLM-as-a-Judge) | 2-4 model | Inggris | tidak terklasifikasi (saran otomatis) |
| SR0035 | 2026 | PS | Kesehatan & kedokteran | 2-4 model | Inggris | tidak terklasifikasi (saran otomatis) |
| SR0038 | 2026 | PS | Klasifikasi & NLU umum | tidak disebut | Inggris | menurunkan performa/kualitas |
| SR0040 | 2024 | PS; PR | Matematika, logika & penalaran | 1 model | Inggris | menurunkan performa/kualitas |
| SR0041 | 2026 | PS | Penilaian LLM (LLM-as-a-Judge) | >=10 model | Inggris | menurunkan performa/kualitas |
| SR0044 | 2026 | PS | Politik, sosial & bias | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0046 | 2026 | PS; OF | Perilaku/identitas agen & LLM | >=10 model | Inggris | menurunkan performa/kualitas |
| SR0047 | 2026 | PS; OF | Perilaku/identitas agen & LLM | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0049 | 2026 | PS; OF | Klasifikasi & NLU umum | 1 model | Inggris | campuran / bergantung kondisi |
| SR0050 | 2026 | PS; PR | Klasifikasi & NLU umum | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0051 | 2026 | PS | Politik, sosial & bias | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0052 | 2026 | PS | Penilaian LLM (LLM-as-a-Judge) | 5-9 model | Inggris | tidak terklasifikasi (saran otomatis) |
| SR0053 | 2026 | PS | Klasifikasi & NLU umum | tidak disebut | Inggris | menurunkan performa/kualitas |
| SR0055 | 2026 | PS | Pemrograman & keamanan | 2-4 model | Inggris | meningkatkan performa/kualitas |
| SR0059 | 2025 | PS | Pemrograman & keamanan | 2-4 model | Inggris | tidak terklasifikasi (saran otomatis) |
| SR0060 | 2026 | PS | Penilaian LLM (LLM-as-a-Judge) | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0061 | 2026 | PS | Penilaian LLM (LLM-as-a-Judge) | >=10 model | Inggris | meningkatkan performa/kualitas |
| SR0062 | 2025 | PS; PR | Politik, sosial & bias | 5-9 model | Slovakia (low-resource) | campuran / bergantung kondisi |
| SR0064 | 2025 | PS | Kesehatan & kedokteran | beberapa (tidak dirinci) | Inggris | meningkatkan performa/kualitas |
| SR0066 | 2026 | PS | Lainnya / umum | 2-4 model | Arab (prompt Inggris) | menurunkan performa/kualitas |
| SR0067 | 2026 | PR | QA & benchmark umum | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0069 | 2026 | PS | Penilaian LLM (LLM-as-a-Judge) | 2-4 model | Inggris | menurunkan performa/kualitas |
| SR0070 | 2024 | PR | Pemrograman & keamanan | tidak disebut | Inggris | meningkatkan performa/kualitas |
| SR0073 | 2026 | PS | Kesehatan & kedokteran | 2-4 model | Inggris | tidak terklasifikasi (saran otomatis) |
| SR0075 | 2026 | FR; PS | Sycophancy & tekanan pengguna | 1 model | Inggris | tidak terklasifikasi (saran otomatis) |
| SR0076 | 2026 | PS | Klasifikasi & NLU umum | 2-4 model | Prancis | campuran / bergantung kondisi |
| SR0077 | 2026 | PS | Multimodal & vision-language | 5-9 model | Inggris | menurunkan performa/kualitas |
| SR0083 | 2026 | PR | Klasifikasi & NLU umum | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0087 | 2026 | PS; PR | Klasifikasi & NLU umum | 2-4 model | Inggris | menurunkan performa/kualitas |
| SR0088 | 2026 | PS; PR | Penilaian LLM (LLM-as-a-Judge) | 5-9 model | Inggris | tidak terklasifikasi (saran otomatis) |
| SR0092 | 2026 | OF; PR | Kesehatan & kedokteran | 5-9 model | Inggris | campuran / bergantung kondisi |
| SR0093 | 2026 | FR; PS | Kesehatan & kedokteran | 1 model | Inggris | menurunkan performa/kualitas |
| SR0094 | 2026 | PS | Politik, sosial & bias | 5-9 model | Prancis | campuran / bergantung kondisi |
| SR0107 | 2026 | PS | Kesehatan & kedokteran | beberapa (tidak dirinci) | Inggris | tidak terklasifikasi (saran otomatis) |
| SR0135 | 2026 | PS | Kesehatan & kedokteran | 5-9 model | Inggris | menurunkan performa/kualitas |
| SR0181 | 2025 | PS; OF | Matematika, logika & penalaran | 2-4 model | Inggris | meningkatkan performa/kualitas |
| SR0186 | 2026 | FR | Pemrograman & keamanan | 5-9 model | Inggris | menurunkan performa/kualitas |
| SR0188 | 2026 | FR | Politik, sosial & bias | >=10 model | Inggris | menurunkan performa/kualitas |
| SR0190 | 2026 | FR | Multimodal & vision-language | beberapa (tidak dirinci) | Inggris | menurunkan performa/kualitas |
| SR0191 | 2026 | FR | Politik, sosial & bias | 5-9 model | Inggris | campuran / bergantung kondisi |
| SR0192 | 2025 | FR | Politik, sosial & bias | 2-4 model | Inggris | menurunkan performa/kualitas |
| SR0193 | 2026 | FR | Sycophancy & tekanan pengguna | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0197 | 2026 | FR | Perilaku/identitas agen & LLM | 1 model | Inggris | campuran / bergantung kondisi |
| SR0198 | 2026 | FR; PR | Perilaku/identitas agen & LLM | >=10 model | Inggris | tidak terklasifikasi (saran otomatis) |
| SR0200 | 2026 | FR | Sycophancy & tekanan pengguna | >=10 model | Inggris | campuran / bergantung kondisi |
| SR0204 | 2025 | FR | Politik, sosial & bias | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0205 | 2026 | FR | Kesehatan & kedokteran | 1 model | Inggris | tidak terklasifikasi (saran otomatis) |
| SR0208 | 2026 | FR; PS | Kesehatan & kedokteran | 5-9 model | Inggris | meningkatkan performa/kualitas |
| SR0210 | 2026 | FR | Pemrograman & keamanan | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0211 | 2026 | FR | Kesehatan & kedokteran | 1 model | Inggris | tidak terklasifikasi (saran otomatis) |
| SR0212 | 2026 | FR | Klasifikasi & NLU umum | 5-9 model | Inggris | campuran / bergantung kondisi |
| SR0220 | 2026 | FR | Pengambilan keputusan & ekonomi | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0221 | 2026 | FR | Sycophancy & tekanan pengguna | 1 model | Inggris | tidak terklasifikasi (saran otomatis) |
| SR0226 | 2026 | FR; PS | Kesehatan & kedokteran | 5-9 model | Inggris | campuran / bergantung kondisi |
| SR0228 | 2026 | FR | Perilaku/identitas agen & LLM | 2-4 model | Inggris | menurunkan performa/kualitas |
| SR0232 | 2026 | FR | Sycophancy & tekanan pengguna | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0233 | 2026 | FR | Politik, sosial & bias | >=10 model | Inggris | menurunkan performa/kualitas |
| SR0238 | 2026 | FR | Klasifikasi & NLU umum | 5-9 model | Inggris | campuran / bergantung kondisi |
| SR0257 | 2026 | FR | Politik, sosial & bias | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0262 | 2026 | FR; PRE | Sycophancy & tekanan pengguna | 5-9 model | Inggris | menurunkan performa/kualitas |
| SR0263 | 2026 | FR; PS | Penilaian LLM (LLM-as-a-Judge) | >=10 model | Inggris | menurunkan performa/kualitas |
| SR0281 | 2026 | FR; PS; PR | Pengambilan keputusan & ekonomi | 5-9 model | Inggris | campuran / bergantung kondisi |
| SR0292 | 2026 | FR | Pemrograman & keamanan | beberapa (tidak dirinci) | Multibahasa (code-switching) | menurunkan performa/kualitas |
| SR0313 | 2026 | FR | Kesehatan & kedokteran | 2-4 model | Inggris | menurunkan performa/kualitas |
| SR0369 | 2026 | FR | Perilaku/identitas agen & LLM | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0386 | 2026 | FR | Sycophancy & tekanan pengguna | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0405 | 2026 | FR | QA & benchmark umum | >=10 model | Inggris | menurunkan performa/kualitas |
| SR0416 | 2023 | PR | Sycophancy & tekanan pengguna | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0424 | 2025 | FR | Politik, sosial & bias | tidak disebut | Inggris | menurunkan performa/kualitas |
| SR0427 | 2026 | PRE; PR | QA & benchmark umum | 2-4 model | Multibahasa | menurunkan performa/kualitas |
| SR0439 | 2026 | PR | Multimodal & vision-language | beberapa (tidak dirinci) | Inggris | menurunkan performa/kualitas |
| SR0440 | 2026 | PR | QA & benchmark umum | 5-9 model | Inggris | tidak terklasifikasi (saran otomatis) |
| SR0458 | 2026 | PR | Kesehatan & kedokteran | >=10 model | Inggris | campuran / bergantung kondisi |
| SR0459 | 2025 | PR | Matematika, logika & penalaran | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0460 | 2026 | FR | Penilaian LLM (LLM-as-a-Judge) | 2-4 model | Inggris | menurunkan performa/kualitas |
| SR0466 | 2026 | PRE | Sycophancy & tekanan pengguna | 5-9 model | Inggris | menurunkan performa/kualitas |
| SR0467 | 2026 | FR | Politik, sosial & bias | beberapa (tidak dirinci) | Inggris | menurunkan performa/kualitas |
| SR0471 | 2026 | PS | Sycophancy & tekanan pengguna | >=10 model | Inggris | campuran / bergantung kondisi |
| SR0489 | 2026 | PR | Pengambilan keputusan & ekonomi | beberapa (tidak dirinci) | Inggris | menurunkan performa/kualitas |
| SR0499 | 2026 | FR | Sycophancy & tekanan pengguna | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0509 | 2026 | PR | QA & benchmark umum | >=10 model | Inggris | campuran / bergantung kondisi |
| SR0520 | 2026 | PR | Pengambilan keputusan & ekonomi | 1 model | Turki | campuran / bergantung kondisi |
| SR0525 | 2026 | FR | Sycophancy & tekanan pengguna | 2-4 model | Inggris | menurunkan performa/kualitas |
| SR0527 | 2026 | PS | Pengambilan keputusan & ekonomi | >=10 model | Inggris | campuran / bergantung kondisi |
| SR0531 | 2025 | PR | QA & benchmark umum | >=10 model | Inggris | menurunkan performa/kualitas |
| SR0533 | 2026 | PR | Kesehatan & kedokteran | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0535 | 2026 | FR | Sycophancy & tekanan pengguna | tidak disebut | Inggris | campuran / bergantung kondisi |
| SR0548 | 2026 | FR | Lainnya / umum | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0552 | 2026 | PRE | Lainnya / umum | 1 model | Inggris | campuran / bergantung kondisi |
| SR0557 | 2026 | FR | Kesehatan & kedokteran | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0560 | 2024 | PRE; PR | Kesehatan & kedokteran | 2-4 model | Inggris | menurunkan performa/kualitas |
| SR0561 | 2026 | PRE | Klasifikasi & NLU umum | 2-4 model | Inggris | menurunkan performa/kualitas |
| SR0562 | 2025 | PRE | Klasifikasi & NLU umum | 5-9 model | Inggris | menurunkan performa/kualitas |
| SR0563 | 2026 | PRE | Kesehatan & kedokteran | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0565 | 2023 | PRE | Klasifikasi & NLU umum | 2-4 model | Inggris | meningkatkan performa/kualitas |
| SR0566 | 2026 | PRE | Klasifikasi & NLU umum | tidak disebut | Inggris; Uzbek | menurunkan performa/kualitas |
| SR0567 | 2026 | PRE | QA & benchmark umum | 2-4 model | Inggris | meningkatkan performa/kualitas |
| SR0568 | 2025 | PRE | Sycophancy & tekanan pengguna | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0569 | 2026 | PRE | Klasifikasi & NLU umum | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0574 | 2026 | PRE | Klasifikasi & NLU umum | 1 model | Inggris | tidak terklasifikasi (saran otomatis) |
| SR0579 | 2026 | PRE | Kesehatan & kedokteran | 5-9 model | Inggris | meningkatkan performa/kualitas |
| SR0603 | 2026 | FR; PRE | Perilaku/identitas agen & LLM | 2-4 model | Inggris; Tionghoa | campuran / bergantung kondisi |
| SR0640 | 2024 | PRE | Politik, sosial & bias | 1 model | Prancis; Italia | tidak terklasifikasi (saran otomatis) |
| SR0642 | 2026 | PRE | Politik, sosial & bias | 5-9 model | Inggris | campuran / bergantung kondisi |
| SR0647 | 2024 | PRE | Klasifikasi & NLU umum | 2-4 model | Rusia | tidak terklasifikasi (saran otomatis) |
| SR0649 | 2025 | PRE | Politik, sosial & bias | 1 model | Prancis; Italia | tidak terklasifikasi (saran otomatis) |
| SR0662 | 2026 | PRE | Politik, sosial & bias | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0713 | 2024 | OF | Klasifikasi & NLU umum | beberapa (tidak dirinci) | Inggris | menurunkan performa/kualitas |
| SR0715 | 2026 | PR | QA & benchmark umum | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0736 | 2026 | PR | Matematika, logika & penalaran | 5-9 model | Inggris | campuran / bergantung kondisi |
| SR0844 | 2026 | PS | Kesehatan & kedokteran | 5-9 model | Inggris | menurunkan performa/kualitas |
| SR0851 | 2023 | PS | Pengambilan keputusan & ekonomi | 2-4 model | Inggris | campuran / bergantung kondisi |
| SR0855 | 2026 | PS; PR | Matematika, logika & penalaran | 5-9 model | Inggris | campuran / bergantung kondisi |
| SR0866 | 2025 | PS; PR | QA & benchmark umum | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0881 | 2025 | PS; OF; PR | Penilaian LLM (LLM-as-a-Judge) | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0892 | 2025 | OF; PR | QA & benchmark umum | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0897 | 2025 | PS | Kesehatan & kedokteran | beberapa (tidak dirinci) | Inggris | meningkatkan performa/kualitas |
| SR0898 | 2026 | PR | Pemrograman & keamanan | 2-4 model | Inggris | menurunkan performa/kualitas |
| SR0909 | 2025 | FR | Klasifikasi & NLU umum | >=10 model | Inggris | menurunkan performa/kualitas |
| SR0912 | 2025 | FR; PR | Kesehatan & kedokteran | 2-4 model | Inggris | menurunkan performa/kualitas |
| SR0914 | 2025 | FR | Pengambilan keputusan & ekonomi | beberapa (tidak dirinci) | Inggris | campuran / bergantung kondisi |
| SR0916 | 2026 | FR | Kesehatan & kedokteran | beberapa (tidak dirinci) | Inggris | menurunkan performa/kualitas |
| SR0921 | 2026 | FR | Sycophancy & tekanan pengguna | 1 model | Inggris | meningkatkan performa/kualitas |
| SR0923 | 2024 | FR | Lainnya / umum | beberapa (tidak dirinci) | Inggris | meningkatkan performa/kualitas |
