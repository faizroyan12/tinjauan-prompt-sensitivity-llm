# Scoping Review — Sensitivitas Prompt dan Framing Effect pada Model Bahasa Besar

**Penulis:** Faiz Royan Hibatulloh — Independent Researcher
**Target:** artikel review untuk publikasi jurnal
**Status:** pencarian awal OpenAlex + arXiv sudah dijalankan (30 Des 2026); database lain & penyaringan belum

## Ringkasan

Scoping review ini memetakan literatur tentang *prompt sensitivity* dan *framing effect*
pada model bahasa besar (LLM): definisi dan pengukuran, model/bahasa/tugas yang diuji,
temuan utama, dan celah penelitian — terutama untuk bahasa Indonesia.
Metode mengikuti PRISMA-ScR (Tricco dkk., 2018).

## Isi Repositori

| Berkas | Keterangan |
|---|---|
| `protocol/PROTOCOL.md` | protokol lengkap |
| `protocol/search_strategy.md` | string pencarian final per database |
| `protocol/prisma_scR_checklist.md` | checklist PRISMA-ScR 21 item (belum dicentang) |
| `protocol/ringkasan_protokol.md` | ringkasan satu halaman |
| `data/search/openalex_20261230.json` | hasil mentah OpenAlex (5 query) |
| `data/search/openalex_20261230.csv` | 841 baris (832 unik) untuk penyaringan |
| `data/search/arxiv_20261230.csv` | 426 baris (405 unik) |
| `data/search/log_pencarian.csv` | log semua pencarian |
| `data/screening/` | hasil deduplikasi + penyaringan awal + shortlist prioritas A |
| `data/extraction/matriks_ekstraksi.csv` | templat matriks ekstraksi (header saja) |
| `scripts/search_openalex.py` | pencarian OpenAlex (API publik) |
| `scripts/search_arxiv.py` | pencarian arXiv (API publik) |
| `scripts/screen_title_abstract.py` | deduplikasi + penyaringan awal otomatis |
| `scripts/shortlist.py` | shortlist prioritas A/B/C/D |
| `scripts/analyze_shortlist.py` | ringkasan tema, tahun, bahasa dari shortlist |
| `scripts/verification_pack.py` | paket verifikasi tema inti (194 rekaman) untuk penilai |
| `scripts/apply_verification.py` | terapkan keputusan verifikasi (`y`/`t`/`ragu`) ke berkas penyaringan |
| `scripts/fulltext_availability.py` | seleksi teks lengkap: cek URL OA/PDF 194 rekaman |
| `scripts/check_urls.py` | uji HTTP ringan ketersediaan URL (hasil di `cek_url_194.csv`) |
| `scripts/extract_draft.py` | draf ekstraksi otomatis dari judul+abstrak (`data/extraction/draf_ekstraksi_194.csv`) |
| `scripts/make_extraction_pack.py` | paket ekstraksi per rekaman 145 URL HTTP ok (`data/extraction/paket_ekstraksi_145.*`) |
| `scripts/fill_examples.py` | contoh pengisian 13 rekaman prioritas 1 dari teks lengkap (status `draf_asisten`) |
| `scripts/fill_examples_batch2.py` | batch 2: 13 rekaman prioritas 1 berikutnya (status `draf_asisten`) |
| `scripts/fill_examples_batch3.py` | batch 3: 37 rekaman prioritas 1 tersisa (total 63/145 terisi) |
| `scripts/fill_examples_batch4.py` | batch 4: 65 rekaman prioritas 2 (total 128/145 terisi) |
| `scripts/fill_examples_batch5.py` | batch 5: 17 rekaman prioritas 3 tersisa (total 145/145 terisi) |
| `scripts/summarize_extraction_filled.py` | tabel baca ekstraksi terisi → `data/extraction/ringkasan_ekstraksi_terisi.md` |
| `scripts/synthesize_145.py` | sintesis bertabulasi 145 rekaman → `data/extraction/sintesis_145.md`, `tabel_sintesis_145.csv` |
| `data/extraction/sintesis_naratif.md` | draf sintesis naratif per RQ (dari kolom ekstraksi) |
| `scripts/make_references.py` | daftar referensi 145 rekaman → `manuscript/referensi_145.md/.bib` |
| `scripts/qc_ekstraksi.py` | flag prioritas verifikasi → `data/extraction/qc_ekstraksi_145.md/.csv` |
| `scripts/make_verification_sheet.py` | lembar verifikasi penilai 145 rekaman → `verifikasi_ekstraksi_145.csv/.md`; `--md-only` render ulang .md tanpa menghapus isian |
| `scripts/usulan_verifikasi_asisten.py` | mengisi lembar dengan **usulan penilaian asisten** (`verifikasi_penilai`: y/koreksi/ragu/t + catatan `USULAN ASISTEN`) — belum verifikasi penilai manusia |
| `scripts/apply_extraction_verification.py` | terapkan `verifikasi_penilai`/catatan dari lembar ke paket ekstraksi |
| `scripts/verify_extraction_vs_source.py` | verifikasi ASISTEN: cocokkan isian dengan sumber diunduh ulang → `verifikasi_asisten_145.md/.csv` + kolom `verifikasi_asisten` |
| `manuscript/naskah_draf.md` | draf naskah lengkap (2 Jan 2027; semua angka masih draf asisten) |
| `manuscript/diagram_alur_prisma.md` | diagram alur PRISMA-ScR (teks/mermaid) + angka per tahap |
| `LICENSE` | CC BY 4.0 |

## Status

Sudah: protokol, string pencarian, pencarian otomatis OpenAlex & arXiv, deduplikasi + penyaringan awal otomatis, shortlist prioritas A (339 kandidat) + ringkasan tema, paket verifikasi tema inti (194 rekaman) — **disetujui penilai (semua `y`, tanpa eksklusi)**, seleksi teks lengkap (171 punya URL: 145 HTTP ok, 23 cek manual, 3 gagal; 23 tanpa URL), draf ekstraksi (`data/extraction/draf_ekstraksi_194.csv`), **draf ekstraksi asisten 145/145 rekaman paket** (113 teks lengkap + 32 abstrak saja; `data/extraction/paket_ekstraksi_145.csv`, status `draf_asisten`).
Sintesis bertabulasi + draf sintesis naratif sudah dibuat (`data/extraction/sintesis_145.md`, `sintesis_naratif.md`), tetapi semua angka masih draf asisten dan belum diverifikasi penilai.
Draf naskah lengkap ada di `manuscript/naskah_draf.md` (2 Jan 2027) — masih draf: angka belum diverifikasi penilai, format jurnal final & gambar diagram belum dibuat.
Lembar verifikasi (`data/extraction/verifikasi_ekstraksi_145.csv`, diurutkan prioritas QC) sudah diisi **usulan penilaian asisten** untuk 145/145 rekaman: **131 `y`, 2 `koreksi`, 2 `ragu`, 10 `t`**; setiap catatan ditandai `USULAN ASISTEN` dan **belum diverifikasi penilai manusia (0/145 terverifikasi)** — penilai tinggal memeriksa/menimpa. **Verifikasi asisten** vs sumber sudah dijalankan: 382/406 angka cocok (94,1%), 112 `cocok` + 22 `cocok (sumber terbatas)` + 10 `cocok_sebagian` + 1 false positive; 1 kesalahan dikoreksi (domain SR0049) — lihat `data/extraction/verifikasi_asisten_145.md`. Ini bukan verifikasi penilai.
Belum: Scopus/WoS/ACL Anthology/Google Scholar/Garuda (manual), verifikasi penilai manusia atas draf ekstraksi (`verifikasi_penilai` masih berisi usulan asisten), format jurnal final.

**Keterbatasan yang dicatat:** penilai tunggal; persetujuan 194 rekaman tidak melalui penyaring independen; tema sekunder (sycophancy, bias/fairness) belum diverifikasi.

## Karya Terkait

- Hibatulloh, F. R. (2026). *Netralitas yang dipertanyakan: Studi eksploratif perbandingan perspektif respons model AI generatif berbahasa Indonesia terhadap variasi framing prompt* [Karya ilmiah independen]. https://github.com/faizroyan12/netralitas-yang-dipertanyakan
