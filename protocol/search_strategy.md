# Strategi Pencarian — Scoping Review Sensitivitas Prompt & Framing Effect LLM

Disusun: 30 Desember 2026. Semua string di bawah adalah **rencana yang sudah siap pakai**;
eksekusi otomatis baru tersedia untuk OpenAlex dan arXiv (`scripts/search_openalex.py`,
`scripts/search_arxiv.py`). Database lain dijalankan manual di antarmuka masing-masing.

## 1. Blok konsep (dipakai di semua database)

| Blok | Istilah |
|---|---|
| **Konsep A — manipulasi prompt** | "prompt sensitivity", "prompt variation", "prompt robustness", "framing effect", "question framing", "prompt framing", "spurious features", "sycophancy", "presupposition", "prompt order", "prompt format" |
| **Konsep B — subjek** | "large language model", "LLM", "language model", "GPT", "ChatGPT", "generative AI", "transformer" |
| **Batas** | 2017–2026; bahasa Inggris & Indonesia; artikel jurnal, prosiding, preprint |

## 2. String per database

### 2.1 OpenAlex (API, otomatis)
```
search = (prompt sensitivity OR prompt variation OR prompt robustness OR framing effect
          OR sycophancy OR presupposition) AND (large language model OR LLM OR GPT)
filter = from_publication_date:2017-01-01
```
Dijalankan oleh `scripts/search_openalex.py` (memakai parameter `search` + `filter`;
tanpa kunci API, polite pool via `mailto`).

### 2.2 arXiv (API, otomatis)
```
(all:"prompt sensitivity" OR all:"prompt variation" OR all:"prompt robustness"
 OR all:"framing effect" OR all:sycophancy OR all:presupposition)
AND (all:"language model" OR all:LLM OR all:GPT)
```
Dijalankan oleh `scripts/search_arxiv.py` (field `all:`, dibatasi 2017+).

### 2.3 Scopus (manual, TITLE-ABS-KEY)
```
TITLE-ABS-KEY(
  ("prompt sensitivity" OR "prompt variation" OR "prompt robustness"
   OR "framing effect" OR "question framing" OR "prompt framing"
   OR "spurious features" OR sycophancy OR presupposition)
  AND
  ("large language model" OR "large language models" OR LLM OR LLMs
   OR "language model" OR GPT OR ChatGPT OR "generative AI")
)
AND PUBYEAR > 2016
AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"cp") OR LIMIT-TO(DOCTYPE,"pr"))
```

### 2.4 Web of Science (manual, Topic Search — TS)
```
TS=(("prompt sensitivity" OR "prompt variation" OR "prompt robustness"
     OR "framing effect" OR "question framing" OR "prompt framing"
     OR "spurious features" OR sycophancy OR presupposition)
    AND
    ("large language model*" OR LLM* OR "language model*" OR GPT OR ChatGPT OR "generative AI"))
AND PY=2017-2026
```
(Refine: Document Types = Article, Proceedings Paper, Review; Review nanti dieksklusi manual.)

### 2.5 ACL Anthology (manual, pencarian situs / Google)
```
site:aclanthology.org ("prompt sensitivity" OR "framing effect" OR sycophancy OR "prompt variation")
```

### 2.6 Google Scholar (manual, 100 teratas per query)
```
"prompt sensitivity" OR "framing effect" "large language model"
"prompt variation" "language model" robustness
sycophancy "language model"
```
(Sortir relevansi; catat tanggal akses; ekspor via Publish or Perish / Zotero.)

### 2.7 Garuda / Sinta (manual, untuk literatur Indonesia)
```
prompt sensitivity OR framing effect OR "model bahasa" OR ChatGPT OR "kecerdasan buatan generatif"
```

## 3. Pencatatan

Setiap pencarian dicatat di `data/search/log_pencarian.csv`:
`tanggal;database;string;filter;jumlah_hit;berkas;catatan`.

## 4. Berkas hasil

| Berkas | Isi |
|---|---|
| `data/search/openalex_YYYYMMDD.json` | hasil mentah OpenAlex (per query) |
| `data/search/openalex_YYYYMMDD.csv` | ringkasan kolom: id, doi, judul, tahun, venue, penulis, abstrak |
| `data/search/arxiv_YYYYMMDD.csv` | hasil arXiv: id, judul, tahun, penulis, ringkasan, pdf_url |
| `data/search/log_pencarian.csv` | log semua pencarian |
