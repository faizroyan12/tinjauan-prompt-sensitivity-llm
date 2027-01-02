# Protokol — Scoping Review Sensitivitas Prompt & Framing Effect pada LLM

**Status:** protokol v0.2 — **pencarian awal sudah dijalankan** (30 Des 2026, OpenAlex + arXiv); database lain dan penyaringan belum.
**Penulis:** Faiz Royan Hibatulloh — Independent Researcher
**Target:** publikasi jurnal (artikel *review*)
**Metode:** *scoping review* mengikuti PRISMA-ScR (Tricco dkk., 2018) dan kerangka JBI (Peters dkk., 2020)

---

## 1. Judul Kerja

*"Sensitivitas prompt dan framing effect pada model bahasa besar: sebuah scoping review"*
(versi Inggris: *"Prompt sensitivity and framing effects in large language models: a scoping review"*)

## 2. Latar Belakang Singkat

Studi 1 (*Netralitas yang Dipertanyakan*, Hibatulloh, 2026) menemukan bahwa variasi kecil pada framing prompt berhubungan dengan pergeseran perspektif respons dua model berbahasa Indonesia. Temuan itu berdiri di atas literatur yang tersebar: *prompt sensitivity* (Sclar dkk., 2024; Mizrahi dkk., 2024), variabilitas opini model (Röttger dkk., 2024), *sycophancy* (Sharma dkk., 2024), dan *framing effect* klasik (Tversky & Kahneman, 1981). Scoping review ini memetakan definisi, operasionalisasi, model/bahasa/tugas, temuan, dan celah penelitian — terutama untuk bahasa Indonesia.

Protokol ini berdiri sendiri sebagai karya terpisah dari studi empiris **Netralitas yang Dipertanyakan** (Hibatulloh, 2026); studi tersebut menjadi salah satu titik berangkat, tetapi cakupan review ini adalah literatur internasional yang lebih luas.

## 3. Pertanyaan Review

1. Bagaimana *prompt sensitivity* dan *framing effect* pada LLM didefinisikan dan dioperasionalkan dalam literatur?
2. Model, bahasa, domain tugas, dan desain eksperimen apa yang paling sering digunakan?
3. Apa temuan utama tentang arah dan besar efek framing/sensitivitas prompt, serta faktor yang memoderasinya?
4. Apa celah penelitian yang tersisa, khususnya untuk bahasa dan konteks Indonesia?

## 4. Kriteria Inklusi (PCC)

| Unsur | Kriteria |
|---|---|
| **Population** | Model bahasa besar (LLM) generatif — tertutup maupun terbuka |
| **Concept** | Sensitivitas terhadap variasi prompt: framing, urutan/format, fitur semu, presuposisi, *sycophancy*, variabilitas opini |
| **Context** | Studi empiris primer; semua bahasa; 2017–2026; artikel jurnal, prosiding, preprint |
| **Eksklusi** | Review, opini, studi non-LLM, tanpa metode yang dapat diekstraksi |
| **Bahasa** | Inggris dan Indonesia |

## 5. Strategi Pencarian

Rincian string per database ada di `search_strategy.md`. Ringkas:

| Database | Status (30 Des 2026) | Hasil |
|---|---|---|
| OpenAlex (API, otomatis) | **sudah dijalankan** | 841 baris, 832 unik (`data/search/openalex_20261230.*`) |
| arXiv (API, otomatis) | **sudah dijalankan** | 426 baris, 405 unik (`data/search/arxiv_20261230.csv`) |
| Scopus, Web of Science, ACL Anthology, Google Scholar, Garuda/Sinta | manual, belum | — |

Catatan eksekusi OpenAlex: parameter `search` (fulltext) menghasilkan hit terlalu luas
(>100 rb) dan tidak relevan; query final memakai filter `title_and_abstract.search` dengan
`from_publication_date:2017-01-01`. Query arXiv memakai field `all:`.

## 6. Proses Seleksi

1. Deduplikasi (Zotero/EndNote atau skrip).
2. Penyaringan judul–abstrak (dua penilai independen bila tersedia; jika tidak, satu penilai + verifikasi silang).
3. Teks lengkap dinilai dengan kriteria PCC.
4. Alur dilaporkan dalam diagram PRISMA-ScR (`prisma_scR_checklist.md`).

### 6.1 Hasil penyaringan otomatis sejauh ini (30 Des 2026)

| Tahap | Jumlah |
|---|---|
| Rekaman teridentifikasi (OpenAlex 841 + arXiv 426) | 1.267 |
| Duplikat dihapus (id/judul sama) | 285 |
| **Rekaman unik disaring judul–abstrak** | **982** |
| Keputusan awal: `inklusi_awal` / `mungkin` / `eksklusi_awal` | 862 / 112 / 8 |
| Prioritas A — judul memuat istilah manipulasi prompt **dan** istilah LLM, bukan review/survey, bukan dataset/software/registrasi | **339** |
| Prioritas B — judul memuat istilah manipulasi prompt (LLM di abstrak) | 42 |
| Prioritas C — relevan hanya menurut abstrak | 525 |
| Prioritas D — eksklusi otomatis (review/survey, dataset/software, di luar cakupan) | 76 |

Semua angka di atas adalah **saran otomatis berbasis kata kunci**. Shortlist prioritas A:
`data/screening/shortlist_prioritasA.csv` (daftar 40 teratas: `shortlist_prioritasA.md`).

**Paket verifikasi manusia (tema inti, N = 194):** `data/screening/verifikasi_paket.csv`
(plus `verifikasi_paket.md`, berisi 194 rekaman dengan abstrak singkat) — subset prioritas A
yang temanya termasuk inti review: prompt sensitivity/variation 81; framing 73; prompt
robustness/perturbation 45; presupposition/false premise 27; order/format 12. Sycophancy dan
bias/fairness dipisahkan sebagai tema sekunder (masih ada di shortlist A, `tema_sekunder`).

**Keputusan penilai (30 Des 2026):** penulis menyetujui **seluruh 194 rekaman tema inti
(`verifikasi_manusia = y`)** tanpa eksklusi tambahan, karena penilaian kelayakan bersifat
subjektif dan penilai tunggal. Konsekuensinya dicatat sebagai keterbatasan: tidak ada
penyaring independen, dan tema sekunder (sycophancy, bias/fairness) belum diverifikasi.
Diterapkan dengan `scripts/apply_verification.py`; lihat `ringkasan_flow.txt`.

**Ringkasan tema shortlist prioritas A (N = 339):** sycophancy 187; order/format effect 82;
prompt sensitivity/variation 81; framing effect 73; bias/fairness 60; prompt robustness/
perturbation 45; presupposition/false premise 27. Tahun: 2022 (1), 2023 (5), 2024 (17),
2025 (64), 2026 (252). Hanya **1** rekaman menyebut Indonesia — dan itu pun tentang puisi GPT-2,
bukan evaluasi framing. Ini menguatkan celah penelitian berbahasa Indonesia (RQ4).

## 7. Ekstraksi Data

Matriks ekstraksi (`data/extraction/matriks_ekstraksi.csv`): penulis/tahun, venue, model, bahasa, domain tugas, jenis manipulasi prompt, jumlah prompt, ukuran efek, temuan utama, keterbatasan, relevansi untuk konteks Indonesia.

### 7.0 Draf ekstraksi otomatis (31 Des 2026)

`data/extraction/draf_ekstraksi_194.csv` — draf dari **judul + abstrak** (194 rekaman):
`model`, `bahasa`, `domain_tugas`, `jenis_manipulasi`, `jumlah_prompt_disebut`,
`ukuran_efek_disebut`, `relevansi_indonesia` (`status_ekstraksi = draf_otomatis`), sedangkan
`temuan_utama` dan `keterbatasan` **sengaja kosong** untuk diisi penilai dari teks lengkap.
Terlihat: model khas disebut eksplisit hanya 46/194 (148 "tidak terdeteksi di judul/abstrak"),
bahasa disebut 15/194, dan hanya 1 rekaman menyebut Indonesia (SR0160). Artinya sebagian besar
atribut harus diisi manual dari teks lengkap.

### 7.1 Ketersediaan teks lengkap (31 Des 2026)

| Status | Jumlah |
|---|---|
| Rekaman lolos verifikasi judul–abstrak | 194 |
| Ada URL teks lengkap (arXiv / OpenAlex OA) | 171 |
| — HTTP ok (200/206/3xx) | 145 |
| — perlu dicek manual (403/405/429/204, proteksi bot) | 23 |
| — gagal (4xx/5xx/timeout) | 3 |
| Tanpa URL (perlu dicari manual/akses perpustakaan) | 23 |

Berkas: `data/screening/teks_lengkap_194.csv` (per rekaman: `is_oa`, `oa_status`, `oa_url`,
`pdf_url`, `keputusan_teks_lengkap`), `data/screening/cek_url_194.csv` (hasil uji HTTP, 31 Des
2026), `data/screening/ringkasan_teks_lengkap.txt`. Skrip: `scripts/fulltext_availability.py`,
`scripts/check_urls.py`. Catatan: 194 rekaman disetujui penilai tanpa eksklusi, sehingga
sebagian mungkin gugur saat ekstraksi (tidak ada metode primer yang dapat diekstrak); itu dicatat
saat ekstraksi.

### 7.2 Paket ekstraksi per rekaman (31 Des 2026)

`data/extraction/paket_ekstraksi_145.csv` (isian) + `paket_ekstraksi_145.md` (per rekaman:
metadata, URL teks lengkap, abstrak 600 karakter, kolom isian) + `urutan_ekstraksi.txt`.
145 rekaman yang URL-nya HTTP ok, diurutkan menurut prioritas baca: **1** artikel/prosiding
peer-review (63), **2** preprint tema inti (65), **3** preprint lain (17). Kolom isian:
`model_dipakai`, `jumlah_model`, `bahasa_diuji`, `domain_tugas`, `jenis_manipulasi_prompt`,
`jumlah_prompt`, `ukuran_efek_statistik`, `temuan_utama`, `keterbatasan`,
`relevansi_indonesia`, `status_ekstraksi`, `verifikasi_penilai`. Nilai draf otomatis tersedia
sebagai `_draf_*` (petunjuk dari judul+abstrak, wajib diverifikasi dari teks lengkap).
Skrip: `scripts/make_extraction_pack.py`.

**Contoh pengisian (13 rekaman prioritas 1, 31 Des 2026):** `scripts/fill_examples.py` mengisi
`data/extraction/paket_ekstraksi_145.csv` untuk 13 rekaman (12 dari PDF teks lengkap, 1
[SR0640] dari halaman artikel — hanya abstrak) dengan status
`draf_asisten (teks lengkap, 31 Des 2026)`; saat itu `verifikasi_penilai` masih kosong. Nilai seperti
nama model dan jumlah prompt disederhanakan dari teks — penilai perlu memeriksa ulang.
Contoh: SR0560 (UPHILL, presupposisi kesehatan: 4 model, setuju 23–32% klaim salah yang ada,
49–55% klaim fabrikasi); SR0713 (Sclar dkk., ICLR 2024: variasi format, hingga 76 poin);
SR0004 (Flaw or Artifact: sensitivitas sebagian artefak evaluasi).

**Batch 2 (31 Des 2026):** `scripts/fill_examples_batch2.py` menambah 13 rekaman prioritas 1
berikutnya (12 dari PDF teks lengkap via arXiv/Springer/PMC/Zenodo, 1 abstrak saja: SR0035).
Total terisi **26 rekaman** (24 teks lengkap + 2 abstrak saja: SR0640, SR0035); 119 belum.
SR0647 dilewati (teks lengkap 504/403). **Dua rekaman ditandai kandidat tidak eligible** saat
ekstraksi: SR0022 dan SR0024 adalah "catatan teknis" non-standar tanpa metode terkontrol
(tanpa data kuantitatif yang bisa diverifikasi) — keputusan akhir di penilai. Relevansi
Indonesia: 3 rekaman contoh menyebut konteks bahasa non-Inggris (SR0062 Slovakia, SR0640 & SR0649
Prancis/Italia), tidak ada yang Indonesia.

**Batch 3 (1 Jan 2027):** `scripts/fill_examples_batch3.py` mengisi **seluruh 37 rekaman prioritas 1
tersisa** → prioritas 1 (63 artikel/prosiding) **lengkap**. Dari 37: 26 dibaca dari PDF teks lengkap
(status `draf_asisten (teks lengkap, 1 Jan 2027)`), 11 hanya abstrak (status `draf_asisten (abstrak
saja, 1 Jan 2027)`): SR0052, SR0073, SR0076, SR0092, SR0094, SR0188, SR0211 (hanya judul — abstrak
tidak tersedia di OpenAlex/S2/Crossref), SR0386, SR0424, SR0566, SR0647. Total terisi **63/145**;
sisa **82** = 65 prioritas 2 + 17 prioritas 3. 50 terbaca teks lengkap, 13 abstrak saja.
Relevansi Indonesia: tambahan konteks bahasa non-Inggris (Prancis: SR0076, SR0094; Turki: SR0520;
Uzbek: SR0566; Rusia: SR0647) — tetap **tidak ada** yang Indonesia.

**Batch 4 (1 Jan 2027):** `scripts/fill_examples_batch4.py` mengisi **seluruh 65 rekaman prioritas 2**
→ prioritas 2 (preprint tema inti) **lengkap**. Dari 65: 46 dibaca dari PDF teks lengkap, 19 hanya
abstrak/halaman (arXiv/OpenReview/OSF/Zenodo). Catatan kualitas: **SR0851 adalah duplikat preprint
dari SR0016** (EMNLP 2023) dan **SR0221 kemungkinan duplikat SR0921** (working manuscript vs arXiv) —
perlu deduplikasi saat sintesis. **4 kandidat non-studi-primer** ditandai: SR0061 (deposit data OSF),
SR0107 (paket data Zenodo), SR0041 (PREreview JudgeSense), SR0046 (disertasi). Total terisi
**128/145** (96 teks lengkap + 32 abstrak saja); sisa **17** = prioritas 3. Relevansi Indonesia:
tambahan bahasa non-Inggris — Arab (SR0066), Tionghoa (SR0603); tetap **tidak ada** yang Indonesia.

**Batch 5 (1 Jan 2027):** `scripts/fill_examples_batch5.py` mengisi **17 rekaman prioritas 3 tersisa**
→ **145/145 rekaman terisi** (89 teks lengkap 1 Jan + 24 teks lengkap 31 Des + 30 abstrak saja 1 Jan +
2 abstrak saja 31 Des = 113 teks lengkap + 32 abstrak saja). Dari 17: 16 dibaca dari PDF teks lengkap,
1 (SR0579) dari halaman HTML medRxiv. Semua berstatus `draf_asisten`; saat batch 5 selesai
`verifikasi_penilai` **masih kosong** untuk seluruh 145 → ekstraksi belum final. Ringkasan batch 5: sycophancy mendominasi (PARROT, SycoEval-EM,
SPINE, SC-matrix multibahasa, premise sycophancy sejarah, sycophancy keuangan agentic); tidak ada kandidat
non-studi-primer tambahan yang ditandai di batch ini.

**Ringkasan baca (1 Jan 2027):** `scripts/summarize_extraction_filled.py` menulis
`data/extraction/ringkasan_ekstraksi_terisi.md` — tabel 145 rekaman terisi (status, model, bahasa,
domain, jenis manipulasi, jumlah prompt, ukuran efek, temuan, keterbatasan, relevansi Indonesia).
Berkas ini hanya alat baca; nilai tetap draf asisten yang wajib diverifikasi penilai.

## 8. Sintesis

Sintesis naratif + tabulasi (bukan meta-analisis). Pengelompokan berdasarkan jenis manipulasi, bahasa, dan jenis model. Peta celah penelitian disajikan di bagian diskusi.

**Sintesis bertabulasi (1 Jan 2027):** `scripts/synthesize_145.py` → `data/extraction/sintesis_145.md`
+ `data/extraction/tabel_sintesis_145.csv` (karakteristik sumber, tema, kategori domain, rentang jumlah
model, keluarga model, bahasa, arah temuan, silang tema × domain). Kategori domain dan arah temuan
adalah **saran otomatis berbasis kata kunci** — wajib diverifikasi penilai. Angka kunci: 75 preprint /
40 prosiding / 21 artikel; 2026 = 105; tema: PS 65, framing 50, robustness 35, presupposition 22,
order/format 11 (36 multi-tema); hanya Inggris 133, non-Inggris 12; 7 kandidat non-studi-primer
(SR0022, SR0024, SR0041, SR0046, SR0061, SR0107, SR0535), 3 kandidat duplikat (SR0851, SR0221, SR0844).

**Sintesis naratif (1 Jan 2027):** `data/extraction/sintesis_naratif.md` — draf sintesis per RQ
(RQ1 definisi/operasionalisasi, RQ2 karakteristik, RQ3 temuan & moderator, RQ4 celah) yang disusun
hanya dari kolom ekstraksi `paket_ekstraksi_145.csv`; semua angka masih draf asisten dan 32 rekaman
hanya dari abstrak.

**Draf naskah (2 Jan 2027):** `manuscript/naskah_draf.md` — draf lengkap (Abstrak, Pendahuluan,
Metode, Hasil, Diskusi, Keterbatasan, Kesimpulan, Pernyataan, Referensi) disusun dari `sintesis_145.md`
+ `sintesis_naratif.md`; setiap klaim diberi ID SRxxxx. `manuscript/diagram_alur_prisma.md` (diagram
alur teks/mermaid + angka per tahap). `manuscript/referensi_145.md` + `referensi_145.bib` (145 entri,
dibangkitkan `scripts/make_references.py` dari metadata — format kasar, wajib diperiksa).
`protocol/prisma_scR_checklist.md` diperbarui (status `[x]/[~]/[ ]`). Naskah masih **draf**:
angka belum diverifikasi penilai, belum ada penomoran halaman/gaya jurnal final, dan gambar diagram
belum dibuat.

**Alat verifikasi penilai ekstraksi (2 Jan 2027):** `scripts/qc_ekstraksi.py` →
`data/extraction/qc_ekstraksi_145.md/.csv` (flag prioritas: abstrak_saja 32, efek_kosong 28,
tanpa_doi 18, efek_tanpa_satuan_jelas 12, jumlah_prompt_kosong 10, jumlah_model_tidak_jelas 8,
kandidat_non_studi_primer 7, kandidat_duplikat 3, bahasa_tidak_pasti 1; 84 rekaman tanpa flag).
`scripts/make_verification_sheet.py` → `data/extraction/verifikasi_ekstraksi_145.csv` + `.md`
(145 baris urut prioritas QC; awalnya kolom `verifikasi_penilai` dan `catatan_penilai` kosong, siap
diisi penilai: `y`/`koreksi`/`ragu`/`t`; `--md-only` merender ulang `.md` dari CSV tanpa menghapus
isian). `scripts/apply_extraction_verification.py` menerapkan lembar ke `paket_ekstraksi_145.csv`
(mengisi `verifikasi_penilai`, menambahkan catatan bertanda `VERIFIKASI`).

**Usulan verifikasi asisten (2 Jan 2027):** sesuai permintaan penilai ("kamu nilai nanti saya
verif"), asisten mengisi `verifikasi_penilai` + `catatan_penilai` untuk **145/145** rekaman melalui
`scripts/usulan_verifikasi_asisten.py` (lembar `verifikasi_ekstraksi_145.csv/.md`; `.md` dirender
dengan `make_verification_sheet.py --md-only`). Sebaran usulan: **131 `y`, 2 `koreksi`, 2 `ragu`,
10 `t`**; setiap catatan berawalan `USULAN ASISTEN 2 Jan 2027` dan diakhiri "Menunggu verifikasi
penilai." Usulan `y` didasarkan pada verifikasi otomatis vs sumber (angka, keluarga model, dataset,
bahasa) dan pembacaan ringkas — **bukan pembacaan baris-per-baris manusia**. Rincian:
`t` = 7 kandidat non-studi-primer (SR0022, SR0024, SR0041, SR0046, SR0061, SR0107, SR0535) + 3
kandidat duplikat (SR0851, SR0844, SR0221); `ragu` = SR0094 & SR0211 (tanpa abstrak/sumber
terproteksi); `koreksi` = SR0049 (domain sudah dikoreksi) & SR0035 (diperluas dari abstrak penuh
OpenAlex: 4 model, 96 prompt, 384 respons); `y` termasuk SR0640 (flag "Eropa" vs "European" =
false positive; dicocokkan dengan abstrak penuh). Dari 10 rekaman berstatus
`cocok_sebagian (sumber terbatas)`, 7 dari 10 dicek ulang dengan abstrak penuh (SR0035, SR0052, SR0188,
SR0204, SR0228, SR0369, SR0566), 2 tetap `ragu`, 1 (SR0041) `t`; SR0640 (status `perlu_koreksi`) juga
dicek dengan abstrak penuh. Usulan diterapkan dengan
`scripts/apply_extraction_verification.py`; `summarize_extraction_filled.py` dan
`synthesize_145.py` dijalankan ulang. **Status verifikasi penilai manusia: 0/145** — penilai tetap
harus memeriksa dan boleh menimpa nilai; fokus awal: 2 `ragu`, 2 `koreksi`, 10 `t`, dan 32 rekaman
abstrak saja.

**Verifikasi ASISTEN vs sumber (2 Jan 2027):** `scripts/verify_extraction_vs_source.py` mengunduh ulang
sumber (PDF/HTML) 145 rekaman lalu mencocokkan isian (angka, keluarga model, nama dataset, nama bahasa)
dengan teks sumber. Hasil: **382/406 angka cocok (94,1%)**; status `cocok` 112, `cocok (sumber terbatas)`
22, `cocok_sebagian (sumber terbatas)` 10, `perlu_koreksi` 1 (SR0640 — kata "Eropa" ditulis "European"
di sumber, false positive). Sumber: 130 unduhan penuh, 13 abstrak OpenAlex 600 karakter (403/bot),
2 tanpa sumber (SR0094, SR0211). Satu kesalahan nyata ditemukan & dikoreksi: **domain SR0049** semula
"libri, CommonVoice, TED-LIUM, AMI" → **LibriSpeech, CallHome, AMI, ContactCenter** (dikoreksi di
`fill_examples_batch3.py` + CSV, catatan bertanda `KOREKSI ASISTEN`). Kolom baru `verifikasi_asisten`
di `paket_ekstraksi_145.csv`; laporan `data/extraction/verifikasi_asisten_145.md/.csv`. **Ini bukan
verifikasi penilai** — skrip ini tidak mengisi `verifikasi_penilai`; ringkasan temuan tidak dinilai
setia-tidaknya oleh skrip ini.

## 9. Rencana Pelaporan

- Checklist PRISMA-ScR (`prisma_scR_checklist.md`).
- Diagram alur PRISMA.
- Naskah di `manuscript/`: Pendahuluan, Metode, Hasil, Diskusi, Kesimpulan.

## 10. Status dan Langkah Berikutnya

- [x] Folder dan kerangka protokol dibuat
- [x] String pencarian per database (`search_strategy.md`)
- [x] Pencarian OpenAlex dan arXiv dijalankan; hasil + log tersimpan
- [x] Deduplikasi otomatis (285 duplikat) + penyaringan awal (982 unik)
- [x] Shortlist prioritas A untuk verifikasi penilai (339 kandidat) + ringkasan tema/bahasa
- [x] Paket verifikasi tema inti (194 rekaman) siap diisi penilai
- [x] Verifikasi manusia: penilai menyetujui semua 194 rekaman tema inti (`y`, tanpa eksklusi)
- [x] Seleksi teks lengkap: 171 rekaman punya URL (145 HTTP ok, 23 cek manual, 3 gagal), 23 tanpa URL
- [ ] Jalankan pencarian manual: Scopus, Web of Science, ACL Anthology, Google Scholar, Garuda/Sinta
- [x] Draf ekstraksi asisten untuk 145/145 rekaman paket (`draf_asisten`, 113 teks lengkap + 32 abstrak saja)
- [~] Verifikasi penilai atas draf ekstraksi — lembar sudah diisi **usulan asisten** 145/145 (131 y, 2 koreksi, 2 ragu, 10 t); **0/145 diverifikasi penilai manusia**
- [x] Verifikasi ASISTEN vs sumber (2 Jan 2027): 382/406 angka cocok; 1 koreksi (SR0049); lihat `verifikasi_asisten_145.md`
- [x] Sintesis bertabulasi + draf sintesis naratif (`data/extraction/sintesis_145.md`, `sintesis_naratif.md`)
- [x] Draf naskah `manuscript/naskah_draf.md` + diagram alur teks + daftar referensi 145
- [ ] Verifikasi penilai atas angka ekstraksi & naskah; format jurnal final; gambar diagram

## 11. Referensi Kunci

- Arksey, H., & O'Malley, L. (2005). Scoping studies: towards a methodological framework. *International Journal of Social Research Methodology*, 8(1), 19–32.
- Levac, D., Colquhoun, H., & O'Brien, K. K. (2010). Scoping studies: advancing the methodology. *Implementation Science*, 5, 69.
- Peters, M. D. J., dkk. (2020). Updated methodological guidance for the conduct of scoping reviews. *JBI Evidence Synthesis*, 18(10), 2119–2126.
- Tricco, A. C., dkk. (2018). PRISMA Extension for Scoping Reviews (PRISMA-ScR): Checklist and Explanation. *Annals of Internal Medicine*, 169(7), 467–473.
- Tversky, A., & Kahneman, D. (1981). The framing of decisions and the psychology of choice. *Science*, 211(4481), 453–458.
- Sclar, M., dkk. (2024). Quantifying language models' sensitivity to spurious features in prompt design. *ICLR 2024*.
- Mizrahi, M., dkk. (2024). State of what art? A call for multi-prompt LLM evaluation. *TACL*.
- Röttger, P., dkk. (2024). Political compass or spinning arrow? Towards more meaningful evaluations for subjective tasks. *ACL 2024*.
- Sharma, M., dkk. (2024). Towards understanding sycophancy in language models. *ICLR 2024*.
