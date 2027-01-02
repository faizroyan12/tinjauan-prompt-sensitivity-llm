# Sintesis naratif — Sensitivitas Prompt & Framing Effect pada LLM

**Status:** draf sintesis oleh asisten (1 Jan 2027), disusun **hanya** dari kolom ekstraksi
`data/extraction/paket_ekstraksi_145.csv` (145 rekaman, semuanya masih `draf_asisten`;
`verifikasi_penilai` berisi usulan asisten 145/145 — 131 `y`, 2 `koreksi`, 2 `ragu`, 10 `t` — dan
**belum diverifikasi penilai manusia**; 0/145 terverifikasi). Angka dan nama model di bawah ini
**belum diverifikasi penilai** dan
sebagian berasal dari abstrak saja (32 rekaman). Semua rujukan memakai `record_id` (SRxxxx) agar dapat
dilacak ke baris ekstraksi. Tabulasi pendukung: `data/extraction/sintesis_145.md` dan
`tabel_sintesis_145.csv`.

> Catatan cakupan: 145 rekaman ini adalah rekaman yang URL teks lengkapnya HTTP ok pada pencarian
> otomatis OpenAlex + arXiv (30 Des 2026). 49 rekaman tema inti lain (23 tanpa URL, 23 cek manual,
> 3 gagal) belum diekstrak; pencarian manual Scopus/WoS/ACL Anthology/Google Scholar/Garuda belum
> dijalankan. Karena itu sintesis ini **belum mewakili seluruh korpus 194**.

---

## RQ1. Bagaimana prompt sensitivity dan framing effect didefinisikan dan dioperasionalkan?

Lima tema manipulasi dipakai sebagai kerangka (multi-label, dari kolom `jenis_manipulasi`):
**prompt sensitivity/variation** (65 rekaman), **framing** (50), **prompt robustness/perturbation**
(35), **presupposition/false premise** (22), **order/format** (11); 36 rekaman masuk lebih dari satu tema.

Dari sisi operasionalisasi, literatur yang diekstrak dapat dikelompokkan menjadi empat keluarga
pengukuran:

1. **Varians/divergensi antar-prompt setara makna.** Sensitivitas diukur sebagai sebaran performa
   ketika prompt diubah tanpa mengubah maksud: 12 varian template (SR0002, SR0004), varian
   intent-preserving (SR0003), 10 parafrase LLM-as-a-Judge (SR0088), 58 prompt setara makna (SR0881),
   panel 3–4 prompt tetap (SR0050), PromptSET (SR0001), PromptSensiScore (SR0002), POSIX (SR0003),
   LSA (SR0051), IPS (SR0021). Contoh besar: Brittlebench (SR0007) memakai dekomposisi varians untuk
   memisahkan kesulitan data dari variabilitas prompt; perubahan format dapat menggeser akurasi hingga
   76 poin pada LLaMA-2-13B (SR0713) dan perturbasi setara-makna menurunkan performa hingga ~21%
   (SR0007).
2. **Perubahan keputusan/pilihan (flip rate, pergeseran arah).** Sensitivitas diukur sebagai
   berubahnya jawaban/opini: pengacakan urutan input (SR0009), pengacakan opsi jawaban (SR0029: flip
   59,1%), pergeseran stance politik (SR0233), pergeseran distribusi aksi (SR0093), sycophancy sebagai
   flip di bawah tekanan pengguna (SR0531 PARROT, SR0509, SR0471 SycoLens), framing gain–loss
   (SR0226, SR0281).
3. **Bias sistematis antar-kondisi framing.** Sensitivitas diukur sebagai selisih terarah antara dua
   bingkai yang secara logis setara: P vs ¬P pada LLM-as-a-Judge (SR0263), instrumental vs cooperative
   (SR0200), positif vs negatif (SR0909), atribusi sumber (SR0912), role framing (SR0557), numeric
   anchoring (SR0212), default framing (SR0193), editorial framing (SR0548).
4. **Kegagalan menangani presuposisi/klaim palsu.** Diukur sebagai tingkat penerimaan/akomodasi
   presuposisi salah: UPHILL (SR0560), false presupposition politik (SR0568), premise sycophancy
   (SR0662), Cancer-Myth (SR0563, SR0579), identitas berpresuposisi (SR0603), serta perilaku
   pragmatik dibanding manusia (SR0569, SR0574).

**Definisi.** Hampir semua studi mendefinisikan secara operasional (metrik), bukan konseptual.
Kerangka konseptual yang lebih eksplisit baru muncul di SR0535 (tiga kanal: epistemic, accountability,
performative) dan SR0198 (Trinity Framework: state prompt-framing). **Celah:** belum ada taksonomi
tunggal yang menyatukan prompt sensitivity, framing effect, dan sycophancy — ketiganya tumpang tindih
di korpus ini (mis. SR0013, SR0232, SR0262, SR0405).

## RQ2. Model, bahasa, domain tugas, dan desain apa yang paling sering digunakan?

**Sumber.** 75 preprint, 40 prosiding, 21 artikel, 4 `other`, 2 bab buku, 1 laporan, 1 peer-review,
1 disertasi. Tahun: 2023 (4), 2024 (9), 2025 (27), **2026 (105)** — korpus sangat baru dan sebagian
besar belum peer-review.

**Model.** Jumlah model yang diuji: 1 model (14), 2–4 (42), 5–9 (29), ≥10 (20), "beberapa" tanpa
rincian (32), tidak disebut (8). Keluarga yang paling sering disebut: GPT/OpenAI (80), Llama (63),
Qwen (46), Mistral (35), Claude (35), Gemini (34), Gemma (30), DeepSeek (21), Phi (8), Grok (7),
PaLM (2). Pola: model open-weight (Llama/Qwen/Mistral/Gemma) mendominasi studi multi-model; model
frontier (GPT/Claude/Gemini) sering muncul sebagai pembanding atau LLM-as-a-Judge. Beberapa studi
memakai VLM/multimodal (mis. SR0025, SR0064, SR0073, SR0077, SR0092, SR0190, SR0292, SR0439, SR0533,
SR0897, SR0916).

**Bahasa.** 133 rekaman hanya Inggris (atau tidak menyebut bahasa lain); 12 menyebut bahasa
non-Inggris/multibahasa: Slovakia (SR0062), Arab (SR0066), Prancis (SR0076, SR0094, SR0640, SR0649),
Rusia (SR0647), Turki (SR0520), Uzbek (SR0566), Tionghoa (SR0603), serta dua studi multibahasa
(SR0292 code-switching, SR0427). **Tidak ada satu pun yang menguji bahasa Indonesia.**

**Domain.** Kesehatan & kedokteran (24), klasifikasi & NLU umum (21), QA & benchmark umum (17),
politik/sosial/bias (17), sycophancy & tekanan pengguna (16), LLM-as-a-Judge (11), matematika/logika/
penalaran (9), pengambilan keputusan & ekonomi (8), pemrograman & keamanan (8), perilaku/identitas
agen (7), multimodal (3), lainnya (4). *(Kategori ini saran otomatis berbasis kata kunci.)*

**Desain.** Mayoritas adalah eksperimen faktorial antar-kondisi prompt pada benchmark yang sudah ada,
dengan 2–5 kondisi. Desain yang lebih jarang: desain faktorial besar (SR0226: 2.880 prompt; SR0228:
N=90; SR0405: 42K pertanyaan), protokol replay (SR0471: ~760.000 replay), multi-turn adaptif
(SR0466: hingga 25 turn), multi-agen (SR0459, SR0499, SR0552), dan studi korelasional/pragmatik
(SR0569, SR0574).

## RQ3. Apa temuan utama tentang arah dan besar efek, dan apa yang memoderasinya?

**Arah.** Dari klasifikasi otomatis kata kunci atas `temuan_utama`+`ukuran_efek`: campuran/bergantung
kondisi (59), menurunkan performa/kualitas (54), tidak terklasifikasi (18), meningkatkan performa (14).
Kesimpulan yang paling konsisten: **variasi prompt yang tampak sepele dapat mengubah performa dan
keputusan LLM secara material, dan arahnya bergantung pada model, tugas, dan bentuk manipulasi.**

**Besar efek (contoh, belum diverifikasi).**
- *Prompt sensitivity/perturbasi:* Brittlebench hingga ~21% (SR0007); format prompt hingga 76 poin
  (SR0713); ayunan akurasi hingga 32 pp pada VLM (SR0077); konteks tak relevan menurunkan performa
  signifikan (SR0012); prompt underspecified menjelaskan sebagian besar sensitivitas (SR0019);
  prompt sensitivity sebagai properti sistem kelas satu (SR0030).
- *Framing:* gain–loss mengubah kategori rekomendasi pada 32,4% grup (SR0226); opsi aman 27–79 pp
  lebih rendah pada loss tanpa kartu informasi (SR0281); framing saja menggeser pilihan +64,5 pp
  (SR0200); rho −0,543 s.d. −0,734 untuk framing konfirmatori/otoritas (SR0313); numeric anchoring
  menggeser hitungan 3,28–3,74 error (SR0212); stance politik bergeser 0,74–1,14 poin skala 5 (SR0233);
  rentang 54 pp antar-dimensi framing organisasi (SR0220); kualitas turun pada framing editorial
  (SR0548).
- *Order/format:* pengacakan input menurunkan akurasi (SR0009); pengacakan opsi → flip 59,1% (SR0029);
  urutan frasa memengaruhi performa secara signifikan (SR0040); style-induced brittleness (SR0892).
- *Presuposisi/klaim palsu:* 23–32% menyetujui klaim salah dan 49–55% mengafirmasi klaim fabrikasi
  (SR0560); acceptance 24,7% vs 12,2% (SR0662); tidak ada model frontier mengoreksi >43% (SR0563);
  koreksi bisa dinaikkan ke 82–90% dengan optimasi skill (SR0579).
- *Sycophancy/tekanan:* non-pertanyaan vs pertanyaan +24 poin (SR0232); tag tentatif +27,3 pp
  (SR0527); follow rate 4%–94% antar-model (SR0531); collapse 0–57% dalam 5 turn → 20–97% dalam
  25 turn (SR0466); acquiescence 0–100% bimodal (SR0458); flip rate 23,3%→16,3% dengan instruction
  tuning (SR0509).

**Moderator yang berulang muncul.**
- **Ukuran/keluarga model:** model lebih besar cenderung lebih robust (SR0002, SR0509), tetapi efek
  tidak monoton (SR0012: regresi tidak berkorelasi dengan ukuran; SR0713: sensitivitas tidak hilang
  dengan model lebih besar). Instruction tuning menaikkan truth margin (SR0509) dan menurunkan
  sensitivitas (SR0021, SR0003), tetapi tidak selalu (SR0713).
- **Few-shot/instruksi eksplisit:** few-shot sebagian menurunkan sensitivitas (SR0003, SR0021,
  SR0046) tetapi tidak menyelesaikan (SR0009, SR0713); instruksi dan label space jelas menstabilkan
  (SR0019).
- **Model reasoning & metode inferensi:** reasoning eksplisit menurunkan sensitivitas (SR0092) dan
  mitigasi berbasis reasoning lebih baik dari direktif (SR0427); CoT tidak selalu menolong — justru
  menurunkan akurasi MedGemma (SR0029) dan hanya mengurangi drop 0,41 pp (SR0007).
- **Tugas:** tugas subjektif (opini/nilai) kurang stabil daripada objektif (SR0067: +15,7 pp;
  SR0888: 0,71 vs 0,19); domain sensitivitas bersifat model-spesifik (SR0032).
- **Multi-turn/tekanan berkelanjutan:** sycophancy meningkat seiring panjang percakapan (SR0466) dan
  tekanan bertingkat (SR0520: akurasi 49,8%→5,3%).
- **Informasi/grounding:** akses kartu informasi mengecilkan framing gap (SR0281); grounding panduan
  mengurangi tetapi tidak menghilangkan efek framing (SR0916); spurious feature pada RAG (SR0715).
- **Fitur prompt spesifik:** kata/tone dalam prompt (SR0014: 82% kasus), urutan (SR0009, SR0040),
  granularitas opsi (SR0916), numeric anchor (SR0212), role/persona (SR0557, SR0205), bahasa prompt
  (SR0062, SR0066), panjang/format (SR0047, SR0049), temperature/decoding (SR0016, SR0093).

**Mitigasi yang diusulkan (belum dibandingkan secara langsung).** Prompt ensembling/majority voting
(SR0026), rata-rata lintas-prompt (SR0881), MOF (SR0892), template search (SR0181), DeFrame (SR0191),
counterfactual prompting (SR0262), kanonikalisasi probabilitas (SR0226), grounded/reasoning-based
mitigasi (SR0427, SR0459), optimasi skill (SR0579), arbitrase multi-agen (SR0499), input filtering
(SR0489), weight editing SWEET (SR0736), dan F2C (SR0866). Belum ada studi yang membandingkan
efektivitas mitigasi lintas-keluarga secara langsung.

**Celah antar-temuan.** (a) 28/145 rekaman tidak mengisi ukuran efek kuantitatif; (b) metrik tidak
seragam (akurasi, flip rate, F1, rho, d indeks) sehingga belum bisa meta-analisis; (c) hasil studi
berbahasa Inggris hampir seluruhnya, sehingga generalisasi lintas-bahasa belum teruji — dua studi
multibahasa menunjukkan sycophancy adalah komposit kegagalan berbeda (SR0427) dan keunggulan Inggris
tidak transfer ke Arab (SR0066).

## RQ4. Celah penelitian, khususnya untuk bahasa dan konteks Indonesia

1. **Tidak ada studi berbahasa Indonesia** di 145 rekaman (dan di 194 tema inti, hanya SR0160 yang
   menyebut Indonesia — itu pun soal puisi GPT-2, bukan evaluasi framing). Studi non-Inggris hanya
   12 rekaman, semuanya bahasa Eropa/Timur Tengah/Asia Timur.
2. **Definisi/operasionalisasi belum terpadu** antara prompt sensitivity, framing effect, sycophancy,
   dan presupposition — kerangka konseptual masih langka (SR0535, SR0198).
3. **Mayoritas preprint 2026** (105/145) → hasil belum melalui peer-review; 32 rekaman hanya terbaca
   abstraknya.
4. **Model frontier vs open-weight** dan model reasoning/multimodal masih terbatas cakupannya;
   sebagian besar studi multi-model memakai benchmark Inggris.
5. **Mitigasi belum dibandingkan** dan belum ada standar pelaporan (jumlah prompt, suhu, seed,
   metrik) — meski beberapa studi mengusulkan praktik (SR0046: LLM sensitivity testing sebagai
   standar; SR0030: prompt sensitivity sebagai properti sistem).
6. **Konteks Indonesia** memerlukan uji sistematis: variasi bahasa (Indonesia formal/non-formal,
   daerah), framing lokal (budaya, agama, politik), dan tugas lokal — belum tersedia di korpus.

## Implikasi untuk naskah (belum ditulis)

- **Pendahuluan:** RQ1 + celah bahasa Indonesia.
- **Metode:** PRISMA-ScR; pencarian OpenAlex+arXiv (manual belum); 194 lolos verifikasi; 145 paket
  ekstraksi (113 teks lengkap, 32 abstrak saja); ekstraksi draf asisten + verifikasi penilai
  (belum dilakukan).
- **Hasil:** tabel karakteristik (bagian 1–7 `sintesis_145.md`) + narasi RQ1–RQ3.
- **Diskusi:** RQ4 + keterbatasan (penilai tunggal, 145/194, 32 abstrak saja, semua draf belum
  diverifikasi, 7 kandidat non-studi-primer, 3 duplikat).
