# Sensitivitas prompt dan *framing effect* pada model bahasa besar: sebuah *scoping review*

**Draf naskah — 2 Jan 2027.** Disusun dari `data/extraction/sintesis_145.md` dan
`data/extraction/sintesis_naratif.md`. **Semua angka hasil ekstraksi masih `draf_asisten` dan belum
diverifikasi penilai manusia**; kolom `verifikasi_penilai` berisi **usulan asisten** (131 `y`, 2
`koreksi`, 2 `ragu`, 10 `t`) yang menunggu verifikasi penilai, dan 32 dari 145 rekaman hanya terbaca
abstraknya. Setiap klaim diberi ID rekaman
(SRxxxx) agar dapat dilacak ke `data/extraction/paket_ekstraksi_145.csv`. Rujukan bernomor di akhir
naskah berasal dari `manuscript/referensi_145.md`.

**Penulis:** Faiz Royan Hibatulloh — Independent Researcher

---

## Abstrak

**Latar.** Variasi kecil pada prompt — pembingkaian, urutan, format, atau presuposisi — dapat
mengubah jawaban model bahasa besar (LLM). Literatur tentang *prompt sensitivity*, *framing effect*,
dan *sycophancy* tersebar di banyak disiplin dan belum dipetakan secara terpadu, terutama untuk
bahasa Indonesia.

**Tujuan.** Memetakan (1) definisi dan operasionalisasi prompt sensitivity dan framing effect pada
LLM, (2) model, bahasa, domain tugas, dan desain yang digunakan, (3) temuan tentang arah, besar efek,
dan moderator, serta (4) celah penelitian, khususnya untuk bahasa Indonesia.

**Metode.** *Scoping review* mengikuti PRISMA-ScR. Pencarian otomatis di OpenAlex dan arXiv
(30 Desember 2026) menghasilkan 1.267 rekaman; setelah deduplikasi 982 rekaman unik disaring
judul–abstrak, 194 rekaman tema inti disetujui penilai tunggal, dan 145 rekaman dengan teks lengkap
HTTP ok diekstrak (113 dari teks lengkap, 32 dari abstrak/halaman). Ekstraksi dilakukan sebagai draf
asisten dan belum diverifikasi penilai. Sintesis dilakukan secara naratif dan tabulasi.

**Hasil.** Dari 145 rekaman (75 preprint; 105 terbit 2026), tema manipulasi terbanyak adalah prompt
sensitivity/variation (65), framing (50), robustness/perturbation (35), presupposition/false premise
(22), dan order/format (11). Sebanyak 133 rekaman hanya menguji bahasa Inggris dan 12 menyebut bahasa
non-Inggris; tidak ada yang menguji bahasa Indonesia. Variasi prompt yang tampak sepele dilaporkan
mengubah performa hingga puluhan poin persentase dan mengubah keputusan pada sebagian besar model.
Moderator yang berulang: ukuran dan keluarga model, few-shot/instruksi eksplisit, penalaran eksplisit
(CoT tidak selalu menolong), jenis tugas (subjektif lebih rapuh), panjang percakapan, dan akses
informasi. Operasionalisasi belum seragam dan belum ada taksonomi tunggal.

**Kesimpulan.** Sensitivitas prompt dan framing effect adalah sifat yang konsisten dilaporkan, tetapi
pengukurannya heterogen dan hampir seluruhnya berbahasa Inggris. Bahasa Indonesia, perbandingan
mitigasi, dan standar pelaporan merupakan celah utama. *(Kata kunci: prompt sensitivity; framing
effect; sycophancy; large language models; scoping review; bahasa Indonesia)*

---

## 1. Pendahuluan

Model bahasa besar (LLM) dipakai untuk ringkasan, penilaian, dan pengambilan keputusan, sehingga
kestabilan jawabannya menjadi isu praktis. Sejumlah studi menunjukkan bahwa performa dan keputusan LLM
berubah bila prompt diubah tanpa mengubah maksud — misalnya melalui parafrase, urutan, format, atau
pembingkaian. Studi eksploratif *Netralitas yang Dipertanyakan* (Hibatulloh, 2026) menemukan bahwa
variasi kecil pada framing prompt berhubungan dengan pergeseran perspektif respons dua model
berbahasa Indonesia. Temuan itu berdiri di atas literatur yang tersebar: *prompt sensitivity*
(Sclar dkk., 2024; Mizrahi dkk., 2024), variabilitas opini model (Röttger dkk., 2024), *sycophancy*
(Sharma dkk., 2024), dan *framing effect* klasik (Tversky & Kahneman, 1981).

Istilah-istilah tersebut sering dipakai dengan definisi dan metrik berbeda, dan studi-studi yang
relevan tersebar di prosiding NLP, jurnal kedokteran, ilmu sosial, serta preprint yang sangat baru.
Belum ada pemetaan sistematis yang menyatukan definisi, operasionalisasi, karakteristik studi,
temuan, dan celahnya — terutama untuk bahasa Indonesia. Karena itu *scoping review* ini mengajukan
empat pertanyaan:

1. Bagaimana *prompt sensitivity* dan *framing effect* pada LLM didefinisikan dan dioperasionalkan
   dalam literatur?
2. Model, bahasa, domain tugas, dan desain eksperimen apa yang paling sering digunakan?
3. Apa temuan utama tentang arah dan besar efek framing/sensitivitas prompt, serta faktor yang
   memoderasinya?
4. Apa celah penelitian yang tersisa, khususnya untuk bahasa dan konteks Indonesia?

---

## 2. Metode

### 2.1 Protokol dan kriteria

Review mengikuti PRISMA-ScR (Tricco dkk., 2018) dan kerangka JBI (Peters dkk., 2020); protokol
lengkap ada di `protocol/PROTOCOL.md`. Kriteria kelayakan (PCC): **Population** — LLM generatif
tertutup maupun terbuka; **Concept** — sensitivitas terhadap variasi prompt (framing, urutan/format,
fitur semu, presuposisi, *sycophancy*, variabilitas opini); **Context** — studi empiris primer,
semua bahasa, 2017–2026, artikel jurnal/prosiding/preprint. Review, opini, studi non-LLM, dan studi
tanpa metode yang dapat diekstrak dieksklusi. Bahasa publikasi: Inggris dan Indonesia.

### 2.2 Pencarian

Pencarian otomatis dijalankan pada 30 Desember 2026 di **OpenAlex** (filter
`title_and_abstract.search`, `from_publication_date:2017-01-01`; 5 query) dan **arXiv** (field
`all:`). Hasil: OpenAlex 841 baris dan arXiv 426 baris = **1.267 rekaman**; setelah deduplikasi
otomatis (285 duplikat) tersisa **982 rekaman unik**. Pencarian manual di Scopus, Web of Science,
ACL Anthology, Google Scholar, dan Garuda/Sinta **belum dijalankan** (string ada di
`protocol/search_strategy.md`).

### 2.3 Seleksi

Penyaringan judul–abstrak otomatis (kata kunci) memberi prioritas A (339 kandidat), B (42),
C (525), D (76). Dari prioritas A, 194 rekaman bertema inti (prompt sensitivity/variation 81;
framing 73; prompt robustness/perturbation 45; presupposition/false premise 27; order/format 12)
diverifikasi oleh penilai tunggal dan **disetujui seluruhnya (`y`) tanpa eksklusi**; sycophancy dan
bias/fairness dipisahkan sebagai tema sekunder yang belum diverifikasi. Seleksi teks lengkap:
171 rekaman memiliki URL (145 HTTP ok, 23 perlu cek manual, 3 gagal), 23 tanpa URL. Paket ekstraksi
berisi **145 rekaman** (63 artikel/prosiding, 65 preprint tema inti, 17 preprint lain).

### 2.4 Ekstraksi dan sintesis

Setiap rekaman diekstrak ke `data/extraction/paket_ekstraksi_145.csv` pada kolom: model dan jumlah
model, bahasa, domain tugas, jenis manipulasi prompt, jumlah prompt, ukuran efek, temuan utama,
keterbatasan, dan relevansi Indonesia. Nilai diisi oleh asisten (draf) dari teks lengkap PDF
(113 rekaman) atau dari abstrak/halaman (32 rekaman), dengan status `draf_asisten`. Kolom
`verifikasi_penilai` sudah diisi **usulan asisten** untuk seluruh 145 rekaman (131 `y`, 2 `koreksi`,
2 `ragu`, 10 `t`; setiap catatan ditandai `USULAN ASISTEN`), tetapi **belum diverifikasi penilai
manusia (0/145)** dan usulan `t` belum dipakai untuk mengeluarkan rekaman dari tabulasi. Sintesis
dilakukan secara naratif
dan tabulasi (`scripts/synthesize_145.py` → `sintesis_145.md`); kategori domain dan arah temuan
adalah saran otomatis berbasis kata kunci yang wajib diverifikasi. Tidak ada meta-analisis.

### 2.5 Catatan kelayakan saat ekstraksi

Tujuh rekaman ditandai sebagai kandidat non-studi-primer/tidak eligible (SR0022, SR0024 — catatan
teknis non-standar; SR0041 — PREreview; SR0046 — disertasi; SR0061, SR0107 — deposit data;
SR0535 — makalah konseptual) dan tiga sebagai kandidat duplikat (SR0851 duplikat preprint SR0016;
SR0844 duplikat preprint SR0135; SR0221 kemungkinan duplikat SR0921). Usulan verifikasi asisten
memberi nilai `t` untuk kesepuluh rekaman tersebut. Keputusan akhir ada pada penilai; angka pada
bagian Hasil belum dikoreksi untuk kandidat-kandidat ini.

---

## 3. Hasil

### 3.1 Alur seleksi

Diagram alur disajikan di `manuscript/diagram_alur_prisma.md`. Ringkas: 1.267 teridentifikasi →
982 unik disaring judul–abstrak → 194 lolos verifikasi tema inti → 171 punya URL → 145 HTTP ok
diekstrak → 145/145 terisi draf (113 teks lengkap, 32 abstrak saja); 49 rekaman tema inti belum
diekstrak.

### 3.2 Karakteristik sumber

| Karakteristik | Jumlah |
|---|---|
| Total rekaman diekstrak | 145 |
| Dibaca teks lengkap / abstrak saja | 113 / 32 |
| Preprint / prosiding / artikel / lain-lain | 75 / 40 / 21 / 9 |
| Tahun 2023 / 2024 / 2025 / 2026 | 4 / 9 / 27 / 105 |
| Usulan verifikasi asisten (belum diverifikasi penilai) | 145 (131 y; 2 koreksi; 2 ragu; 10 t) |
| Belum diverifikasi penilai manusia | 145 |

### 3.3 Tema manipulasi, domain, dan model (RQ2)

Lima tema manipulasi (multi-label): prompt sensitivity/variation 65; framing 50; prompt
robustness/perturbation 35; presupposition/false premise 22; order/format 11; 36 rekaman masuk lebih
dari satu tema. Kategori domain (saran otomatis): kesehatan & kedokteran 24; klasifikasi & NLU umum
21; QA & benchmark umum 17; politik, sosial & bias 17; sycophancy & tekanan pengguna 16;
LLM-as-a-Judge 11; matematika/logika/penalaran 9; pengambilan keputusan & ekonomi 8; pemrograman &
keamanan 8; perilaku/identitas agen 7; multimodal 3; lainnya 4.

Jumlah model yang diuji: 1 model (14), 2-4 (42), 5-9 (29), ≥10 (20), "beberapa" tanpa rincian (32),
tidak disebut (8). Keluarga yang paling sering disebut: GPT/OpenAI (80), Llama (63), Qwen (46),
Mistral (35), Claude (35), Gemini (34), Gemma (30), DeepSeek (21), Phi (8), Grok (7), PaLM (2).

**Bahasa.** 133 rekaman hanya menguji bahasa Inggris (atau tidak menyebut bahasa lain). Dua belas
rekaman menyebut bahasa non-Inggris atau multibahasa: Slovakia (SR0062), Arab (SR0066), Prancis
(SR0076, SR0094, SR0640, SR0649), Rusia (SR0647), Turki (SR0520), Uzbek (SR0566), Tionghoa (SR0603),
code-switching (SR0292), dan multibahasa (SR0427). **Tidak ada studi yang menguji bahasa Indonesia.**

### 3.4 Definisi dan operasionalisasi (RQ1)

Literatur yang diekstrak dapat dikelompokkan ke dalam empat keluarga pengukuran:

1. **Varians/divergensi antar-prompt setara makna** — sebaran performa ketika prompt diubah tanpa
   mengubah maksud, misalnya 12 template (SR0002, SR0004), varian intent-preserving (SR0003),
   10 parafrase LLM-as-a-Judge (SR0088), 58 prompt setara makna (SR0881), PromptSET (SR0001),
   PromptSensiScore (SR0002), POSIX (SR0003), LSA (SR0051), IPS (SR0021), dan dekomposisi varians
   Brittlebench (SR0007).
2. **Perubahan keputusan/pilihan** — flip rate atau pergeseran arah jawaban: pengacakan urutan input
   (SR0009), pengacakan opsi (SR0029), pergeseran stance politik (SR0233), pergeseran distribusi aksi
   (SR0093), sycophancy di bawah tekanan pengguna (SR0531, SR0509, SR0471), framing gain–loss
   (SR0226, SR0281).
3. **Bias sistematis antar-kondisi framing** — selisih terarah antara dua bingkai yang setara secara
   logis: P vs ¬P pada LLM-as-a-Judge (SR0263), instrumental vs cooperative (SR0200), positif vs
   negatif (SR0909), atribusi sumber (SR0912), role framing (SR0557), numeric anchoring (SR0212),
   default framing (SR0193), framing editorial (SR0548).
4. **Kegagalan menangani presuposisi/klaim palsu** — tingkat penerimaan atau akomodasi presuposisi
   salah: UPHILL (SR0560), false presupposition politik (SR0568), premise sycophancy (SR0662),
   Cancer-Myth (SR0563, SR0579), identitas berpresuposisi (SR0603), serta perbandingan pragmatik
   dengan manusia (SR0569, SR0574).

Sebagian besar studi mendefinisikan secara operasional (metrik) alih-alih konseptual. Kerangka
konseptual yang lebih eksplisit baru muncul di SR0535 (tiga kanal: epistemic, accountability,
performative) dan SR0198 (Trinity Framework). Belum ada taksonomi tunggal yang menyatukan prompt
sensitivity, framing effect, dan sycophancy; ketiganya tumpang tindih di korpus ini (mis. SR0013,
SR0232, SR0262, SR0405).

### 3.5 Arah dan besar efek (RQ3)

Klasifikasi otomatis arah temuan atas `temuan_utama` + `ukuran_efek_statistik` memberi: campuran/
bergantung kondisi 59; menurunkan performa/kualitas 54; tidak terklasifikasi 18; meningkatkan performa
14. Sebanyak 28 dari 145 rekaman tidak mengisi ukuran efek kuantitatif. Kesimpulan yang paling
konsisten: **variasi prompt yang tampak sepele dapat mengubah performa dan keputusan LLM secara
material, dan arahnya bergantung pada model, tugas, dan bentuk manipulasi.**

Contoh besar efek (semua belum diverifikasi; dari abstrak saja bila rekaman berstatus abstrak):

| Tema | Contoh temuan (ID) |
|---|---|
| Prompt sensitivity/perturbasi | Brittlebench menurunkan performa hingga ~21% (SR0007); format prompt menggeser akurasi hingga 76 poin (SR0713); ayunan akurasi hingga 32 pp pada VLM (SR0077); prompt underspecified menjelaskan sebagian besar sensitivitas (SR0019) |
| Framing | gain–loss mengubah kategori rekomendasi pada 32,4% grup (SR0226); opsi aman 27–79 pp lebih rendah pada loss tanpa kartu informasi (SR0281); framing saja menggeser pilihan +64,5 pp (SR0200); kualitas turun dengan framing konfirmatori/otoritas, rho −0,543 s.d. −0,734 (SR0313); numeric anchoring menggeser hitungan 3,28–3,74 error (SR0212); stance politik bergeser 0,74–1,14 poin skala 5 (SR0233) |
| Order/format | pengacakan input menurunkan akurasi (SR0009); pengacakan opsi memicu flip 59,1% (SR0029); urutan frasa memengaruhi performa secara signifikan (SR0040); style-induced brittleness (SR0892) |
| Presuposisi/klaim palsu | 23–32% menyetujui klaim salah dan 49–55% mengafirmasi klaim fabrikasi (SR0560); acceptance 24,7% vs 12,2% (SR0662); tidak ada model frontier mengoreksi >43% (SR0563); koreksi dapat dinaikkan ke 82–90% melalui optimasi skill (SR0579) |
| Sycophancy/tekanan | non-pertanyaan vs pertanyaan +24 poin (SR0232); tag tentatif +27,3 pp (SR0527); follow rate 4%–94% antar-model (SR0531); collapse 0–57% dalam 5 turn → 20–97% dalam 25 turn (SR0466); acquiescence 0–100% bimodal (SR0458); flip rate 23,3%→16,3% dengan instruction tuning (SR0509) |

**Moderator yang berulang muncul.** (a) *Ukuran/keluarga model*: model lebih besar cenderung lebih
robust (SR0002, SR0509), tetapi tidak monoton — regresi tidak berkorelasi dengan ukuran (SR0012) dan
sensitivitas format tidak hilang dengan model lebih besar (SR0713). (b) *Few-shot dan instruksi
eksplisit*: sebagian menurunkan sensitivitas (SR0003, SR0021, SR0046; instruksi dan label space jelas
pada SR0019) tetapi tidak menyelesaikan masalah (SR0009, SR0713). (c) *Penalaran eksplisit*:
reasoning menurunkan sensitivitas (SR0092) dan mitigasi berbasis reasoning lebih baik daripada
direktif (SR0427), tetapi CoT justru menurunkan akurasi MedGemma (SR0029) dan hanya mengurangi drop
0,41 pp (SR0007). (d) *Jenis tugas*: tugas subjektif lebih rapuh daripada objektif (SR0067,
+15,7 pp; SR0088, akurasi 0,71 vs 0,19). (e) *Panjang percakapan*: sycophancy meningkat dengan
jumlah turn (SR0466) dan tekanan bertingkat (SR0520, akurasi 49,8%→5,3%). (f) *Informasi/grounding*:
kartu informasi mengecilkan framing gap (SR0281); grounding panduan mengurangi tetapi tidak
menghilangkan efek framing (SR0916); fitur semu pada RAG (SR0715). (g) *Fitur prompt spesifik*:
kata/tone (SR0014), urutan (SR0009, SR0040), granularitas opsi (SR0916), numeric anchor (SR0212),
role/persona (SR0557, SR0205), bahasa prompt (SR0062, SR0066), panjang/format (SR0047, SR0049),
temperature/decoding (SR0016, SR0093).

**Mitigasi yang diusulkan** (belum dibandingkan secara langsung): prompt ensembling/majority voting
(SR0026), rata-rata lintas-prompt (SR0881), MOF (SR0892), template search (SR0181), DeFrame (SR0191),
counterfactual prompting (SR0262), kanonikalisasi probabilitas (SR0226), mitigasi berbasis
reasoning/grounding (SR0427, SR0459), optimasi skill (SR0579), arbitrase multi-agen (SR0499), input
filtering (SR0489), weight editing SWEET (SR0736), dan F2C (SR0866).

### 3.6 Celah penelitian (RQ4)

1. **Tidak ada studi berbahasa Indonesia** di 145 rekaman; di 194 rekaman tema inti hanya SR0160 yang
   menyebut Indonesia (puisi GPT-2, bukan evaluasi framing). Studi non-Inggris hanya 12 rekaman.
2. **Definisi/operasionalisasi belum terpadu** antara prompt sensitivity, framing effect, sycophancy,
   dan presupposition; kerangka konseptual langka (SR0535, SR0198).
3. **Korpus sangat baru**: 105/145 terbit 2026 dan 75 preprint — hasil belum melalui peer-review;
   32 rekaman hanya terbaca abstraknya.
4. **Cakupan model** terpusat pada model umum berbahasa Inggris; model reasoning dan multimodal masih
   terbatas.
5. **Mitigasi belum dibandingkan** dan belum ada standar pelaporan (jumlah prompt, suhu, seed,
   metrik), meski beberapa studi mengusulkan praktik (SR0046, SR0030).

---

## 4. Diskusi

Tiga hal menonjol. *Pertama*, prompt sensitivity dan framing effect bukan sekadar persoalan
"prompt yang buruk": variasi yang secara semantik tidak mengubah maksud tetap menggeser performa dan
keputusan, bahkan pada model frontier. Temuan ini konsisten dengan pandangan bahwa LLM sensitif
terhadap fitur semu (Sclar dkk., 2024) dan bahwa evaluasi satu-prompt berisiko menyesatkan (Mizrahi
dkk., 2024; Röttger dkk., 2024). *Kedua*, mekanisme di baliknya berlapis — sensitivitas terhadap
format/urutan, bias framing terarah, dan sycophancy di bawah tekanan pengguna adalah fenomena yang
berbeda namun tumpang tindih; penggunaan satu metrik tunggal (mis. flip rate) dapat menyamarkan
perbedaan antara koreksi dan kapituasi (SR0471) atau antara kompetensi bahasa dan sycophancy
(SR0427). *Ketiga*, gambaran yang ada hampir seluruhnya berasal dari bahasa Inggris.

**Untuk konteks Indonesia.** Tidak adanya studi berbahasa Indonesia berarti generalisasi temuan ke
bahasa Indonesia belum teruji. Studi multibahasa menunjukkan bahwa keunggulan pada bahasa Inggris
tidak otomatis transfer (SR0066: −3,2 s.d. −13,8 poin pada bahasa Arab) dan bahwa sycophancy
multibahasa merupakan komposit kegagalan yang berbeda (SR0427). Karena itu, celah untuk bahasa
Indonesia mencakup: variasi register (formal/non-formal, bahasa daerah), framing lokal (budaya,
agama, politik), tugas lokal, serta pengujian apakah moderator yang sama (ukuran model, few-shot,
reasoning, grounding) berlaku pada bahasa Indonesia. Studi *Netralitas yang Dipertanyakan*
(Hibatulloh, 2026) dapat berfungsi sebagai studi kasus awal, bukan bukti representatif.

**Implikasi praktis.** Pemilihan prompt perlu diperlakukan sebagai keputusan desain yang dapat
mengubah hasil; pelaporan sebaiknya menyertakan lebih dari satu prompt setara, decoding, dan metrik.
Beberapa mitigasi yang diusulkan (rata-rata lintas-prompt, ensembling, reasoning, grounding) tampak
menjanjikan tetapi belum dibandingkan secara langsung.

---

## 5. Keterbatasan

- **Penilai tunggal**; persetujuan 194 rekaman tidak melalui penyaring independen.
- **Cakupan belum lengkap**: sintesis hanya mencakup 145/194 rekaman tema inti; 49 lainnya belum
  diekstrak; pencarian manual Scopus, Web of Science, ACL Anthology, Google Scholar, dan Garuda/Sinta
  belum dijalankan.
- **Ekstraksi belum diverifikasi**: seluruh 145 rekaman berstatus `draf_asisten`; kolom
  `verifikasi_penilai` berisi usulan asisten (131 `y`, 2 `koreksi`, 2 `ragu`, 10 `t`) tetapi **0/145
  sudah diverifikasi penilai manusia**; 32 rekaman hanya terbaca abstraknya.
- **Kandidat belum diputuskan**: 7 kandidat non-studi-primer dan 3 kandidat duplikat (Bagian 2.5);
  asisten mengusulkan `t` untuk kesepuluhnya, keputusan akhir pada penilai.
- **Kategori domain dan arah temuan** adalah saran otomatis berbasis kata kunci, bukan penilaian
  manual.
- **Tema sekunder** (sycophancy, bias/fairness) belum diverifikasi pada tahap penyaringan.
- Tidak ada meta-analisis; metrik tidak seragam sehingga besaran efek tidak dapat dibandingkan
  langsung.

---

## 6. Kesimpulan

Literatur tentang sensitivitas prompt dan framing effect pada LLM menunjukkan bahwa variasi prompt
yang tampak sepele dapat mengubah performa dan keputusan secara material, dengan arah yang bergantung
pada model, tugas, bentuk manipulasi, panjang percakapan, dan akses informasi. Namun definisi dan
operasionalisasinya belum terpadu, korpusnya sangat baru dan sebagian besar belum peer-review, dan
hampir seluruhnya berbahasa Inggris — **tidak ada satu pun studi berbahasa Indonesia** di antara 145
rekaman yang diekstrak. Review ini menyarankan (a) standardisasi pelaporan manipulasi prompt,
(b) perbandingan langsung antar-mitigasi, dan (c) agenda pengujian sistematis untuk bahasa dan
konteks Indonesia.

---

## Pernyataan

**Pendanaan:** tidak ada. **Konflik kepentingan:** penulis menyatakan tidak ada konflik kepentingan.
**Ketersediaan data:** semua data, skrip, dan berkas ekstraksi tersedia di repositori publik
(lihat `README.md`). **Registrasi protokol:** belum diregistrasi (mis. OSF).

---

## Referensi

Daftar lengkap 145 rekaman paket ekstraksi ada di `manuscript/referensi_145.md` (dan
`referensi_145.bib`), dibangkitkan dari metadata OpenAlex/arXiv; format masih kasar dan wajib
diperiksa. Rujukan metodologis dan latar:

- Arksey, H., & O'Malley, L. (2005). Scoping studies: towards a methodological framework.
  *International Journal of Social Research Methodology*, 8(1), 19–32.
- Hibatulloh, F. R. (2026). *Netralitas yang dipertanyakan: Studi eksploratif perbandingan
  perspektif respons model AI generatif berbahasa Indonesia terhadap variasi framing prompt*
  [Karya ilmiah independen]. https://github.com/faizroyan12/netralitas-yang-dipertanyakan
- Levac, D., Colquhoun, H., & O'Brien, K. K. (2010). Scoping studies: advancing the methodology.
  *Implementation Science*, 5, 69.
- Mizrahi, M., dkk. (2024). State of what art? A call for multi-prompt LLM evaluation. *TACL*.
- Peters, M. D. J., dkk. (2020). Updated methodological guidance for the conduct of scoping reviews.
  *JBI Evidence Synthesis*, 18(10), 2119–2126.
- Röttger, P., dkk. (2024). Political compass or spinning arrow? Towards more meaningful evaluations
  for subjective tasks. *ACL 2024*.
- Sclar, M., dkk. (2024). Quantifying language models' sensitivity to spurious features in prompt
  design. *ICLR 2024*.
- Sharma, M., dkk. (2024). Towards understanding sycophancy in language models. *ICLR 2024*.
- Tricco, A. C., dkk. (2018). PRISMA Extension for Scoping Reviews (PRISMA-ScR): Checklist and
  Explanation. *Annals of Internal Medicine*, 169(7), 467–473.
- Tversky, A., & Kahneman, D. (1981). The framing of decisions and the psychology of choice.
  *Science*, 211(4481), 453–458.
