# Scoping Review — Sensitivitas Prompt dan Framing Effect pada Model Bahasa Besar

**Status:** protokol dalam penyusunan — **belum ada pencarian literatur yang dijalankan**.
**Penulis:** Faiz Royan Hibatulloh — Independent Researcher
**Target:** publikasi jurnal (artikel *review*)
**Metode:** *scoping review* mengikuti PRISMA-ScR (Tricco dkk., 2018) dan kerangka JBI (Peters dkk., 2020)

---

## 1. Judul Kerja

*"Sensitivitas prompt dan framing effect pada model bahasa besar: sebuah scoping review"*
(versi Inggris untuk jurnal: *"Prompt sensitivity and framing effects in large language models: a scoping review"*)

## 2. Latar Belakang Singkat

Studi 1 (*Netralitas yang Dipertanyakan*, Hibatulloh, 2026) menemukan bahwa variasi kecil pada framing prompt berhubungan dengan pergeseran perspektif respons dua model berbahasa Indonesia. Temuan itu berdiri di atas literatur yang tersebar: *prompt sensitivity* (Sclar dkk., 2024; Mizrahi dkk., 2024), variabilitas opini model (Röttger dkk., 2024), *sycophancy* (Sharma dkk., 2024), dan *framing effect* klasik (Tversky & Kahneman, 1981). Literatur ini tumbuh cepat, tersebar di banyak venue, dan jarang dipetakan secara sistematis — terutama yang menyangkut bahasa non-Inggris seperti bahasa Indonesia.

Scoping review ini memetakan: (a) bagaimana studi-studi tersebut mendefinisikan dan mengukur sensitivitas prompt/framing; (b) model, bahasa, dan tugas yang diuji; (c) temuan utama dan ukuran efeknya; serta (d) celah penelitian, khususnya untuk bahasa Indonesia.

## 3. Pertanyaan Review

1. Bagaimana *prompt sensitivity* dan *framing effect* pada LLM didefinisikan dan dioperasionalkan dalam literatur?
2. Model, bahasa, domain tugas, dan desain eksperimen apa yang paling sering digunakan?
3. Apa temuan utama tentang arah dan besar efek framing/sensitivitas prompt, serta faktor apa yang memoderasinya?
4. Apa celah penelitian yang tersisa, khususnya untuk bahasa dan konteks Indonesia?

## 4. Kriteria Inklusi (PCC — Population, Concept, Context)

| Unsur | Kriteria |
|---|---|
| **Population** | Model bahasa besar (LLM) generatif — tertutup maupun terbuka |
| **Concept** | Sensitivitas terhadap variasi prompt: framing, urutan/format, fitur semu, presuposisi, *sycophancy*, variabilitas opini |
| **Context** | Studi empiris primer; semua bahasa; semua tahun (database: 2017–sekarang); artikel jurnal, prosiding, preprint |
| **Eksklusi** | Review, opini, studi non-LLM (mis. model klasik/word embedding), studi murni manusia tanpa model, artikel tanpa metode yang dapat diekstraksi |
| **Bahasa** | Inggris dan Indonesia |

## 5. Strategi Pencarian (rencana)

- **Database:** Scopus, Web of Science, Google Scholar (100 teratas), arXiv, ACL Anthology, OpenAlex.
- **Kata kunci inti:** ("prompt sensitivity" OR "prompt sensitivity" OR "framing effect" OR "prompt variation" OR sycophancy OR "prompt robustness") AND ("large language model" OR LLM OR GPT OR ChatGPT).
- **Grey literature:** preprint (arXiv, SSRN), makalah konferensi (ACL, EMNLP, NAACL), repositori Indonesia (Garuda, Sinta).
- **Manajemen:** hasil ekspor ke `data/search/`; deduplikasi; penyaringan di `data/screening/`.
- **Periode:** 2017 (Transformer) – 2026.
- **Pencarian ulang:** satu kali sebelum penulisan akhir, dicatat tanggalnya.

## 6. Proses Seleksi

1. Deduplikasi (Zotero/EndNote atau skrip).
2. Penyaringan judul–abstrak oleh dua penilai independen (bila tersedia) atau satu penilai + verifikasi silang.
3. Teks lengkap dinilai dengan kriteria PCC.
4. Alur dilaporkan dalam diagram PRISMA-ScR (`protocol/prisma_scR_checklist.md`).

## 7. Ekstraksi Data

Matriks ekstraksi (`data/extraction/matriks_ekstraksi.csv`) memuat: penulis/tahun, venue, model, bahasa, domain tugas, jenis manipulasi prompt, ukuran sampel prompt, ukuran efek/statistik, temuan utama, keterbatasan, relevansi untuk konteks Indonesia.

## 8. Sintesis

Sintesis naratif + tabulasi (bukan meta-analisis, karena heterogenitas desain). Pengelompokan berdasarkan jenis manipulasi (framing, format, urutan, presuposisi, sycophancy), bahasa, dan jenis model. Peta celah penelitian disajikan di bagian diskusi.

## 9. Rencana Pelaporan

- Checklist PRISMA-ScR (`protocol/prisma_scR_checklist.md`).
- Diagram alur PRISMA (dibuat dengan `scripts/` atau template).
- Naskah di `manuscript/` mengikuti struktur jurnal: Pendahuluan, Metode, Hasil, Diskusi, Kesimpulan.

## 10. Status dan Langkah Berikutnya

- [x] Folder dan kerangka protokol dibuat
- [ ] Finalisasi kata kunci dan string pencarian per database
- [ ] Jalankan pencarian; simpan ekspor ke `data/search/`
- [ ] Deduplikasi dan penyaringan judul–abstrak
- [ ] Seleksi teks lengkap
- [ ] Ekstraksi data
- [ ] Sintesis dan penulisan naskah

> **Catatan:** semua bagian di atas adalah *rencana*; belum ada pencarian yang dijalankan dan belum ada data literatur yang dikumpulkan.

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
