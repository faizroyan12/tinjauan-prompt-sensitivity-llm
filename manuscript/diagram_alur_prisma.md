# Diagram alur PRISMA-ScR (draf, 2 Jan 2027)

Angka berasal dari `data/screening/ringkasan_flow.txt`, `ringkasan_teks_lengkap.txt`, dan
`data/extraction/paket_ekstraksi_145.csv`. Diagram ini versi teks; gambar final (mis. dengan
diagrams.net/Word) belum dibuat.

```mermaid
flowchart TD
    A["Teridentifikasi dari database (30 Des 2026)<br/>OpenAlex: 841<br/>arXiv: 426<br/>Total: 1.267"] --> B["Duplikat dihapus (id/judul sama): 285"]
    B --> C["Rekaman unik disaring judul–abstrak: 982"]
    C --> D["Shortlist prioritas (saran otomatis)<br/>A: 339 · B: 42 · C: 525 · D: 76"]
    D --> E["Paket verifikasi tema inti: 194 rekaman<br/>(prompt sensitivity 81; framing 73;<br/>robustness 45; presupposition 27; order/format 12)"]
    E --> F["Disetujui penilai tunggal: 194 (semua y, tanpa eksklusi)"]
    F --> G["Seleksi teks lengkap: 171 punya URL<br/>145 HTTP ok · 23 cek manual · 3 gagal<br/>23 tanpa URL"]
    G --> H["Paket ekstraksi: 145 rekaman<br/>113 dibaca teks lengkap · 32 abstrak/halaman"]
    H --> I["Draf ekstraksi terisi: 145/145<br/>(status draf_asisten; verifikasi_penilai = usulan asisten 131 y / 2 koreksi / 2 ragu / 10 t; belum diverifikasi penilai manusia)"]
    H --> J["Belum diekstrak: 49 rekaman tema inti<br/>(23 cek manual, 3 gagal, 23 tanpa URL)"]
    G --> K["Pencarian manual belum dijalankan:<br/>Scopus, Web of Science, ACL Anthology,<br/>Google Scholar, Garuda/Sinta"]
```

## Angka per tahap

| Tahap | n |
|---|---|
| Rekaman teridentifikasi (OpenAlex 841 + arXiv 426) | 1.267 |
| Duplikat dihapus | 285 |
| Rekaman unik disaring judul–abstrak | 982 |
| Prioritas A / B / C / D (saran otomatis) | 339 / 42 / 525 / 76 |
| Paket verifikasi tema inti | 194 |
| Disetujui penilai tunggal (`y`, tanpa eksklusi) | 194 |
| Punya URL teks lengkap | 171 |
| — HTTP ok → paket ekstraksi | 145 |
| — perlu cek manual | 23 |
| — gagal | 3 |
| Tanpa URL | 23 |
| Diekstrak (draf asisten) | 145 (113 teks lengkap + 32 abstrak saja) |
| Usulan verifikasi asisten (belum diverifikasi penilai manusia) | 145 (131 y; 2 koreksi; 2 ragu; 10 t) |
| Belum diekstrak | 49 |
| Kandidat non-studi-primer / tidak eligible | 7 (SR0022, SR0024, SR0041, SR0046, SR0061, SR0107, SR0535) |
| Kandidat duplikat | 3 (SR0851, SR0221, SR0844) |
