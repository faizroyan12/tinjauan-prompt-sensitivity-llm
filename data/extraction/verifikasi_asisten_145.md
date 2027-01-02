# Verifikasi ASISTEN — kecocokan isian ekstraksi dengan sumber (2 Jan 2027)

Dihasilkan `scripts/verify_extraction_vs_source.py`: sumber 145 rekaman diunduh ulang (PDF/HTML) lalu isian ekstraksi dicocokkan otomatis. **Ini bukan verifikasi penilai manusia** — hanya pemeriksaan konservatif: angka, nama keluarga model, nama dataset, dan nama bahasa di isian harus muncul di teks sumber.

- Angka cocok dengan sumber: **382/406 (94.1%)**; rekaman berangka: 90; semua angka cocok: 84
- Sumber terbaca dari unduhan penuh: **130**; dari abstrak OpenAlex 600 karakter (sumber 403/bot): **13**; tidak ada sumber: **2**

## Ringkasan status

| Status | Rekaman |
|---|---|
| cocok | 112 |
| cocok (sumber terbatas) | 22 |
| cocok_sebagian (sumber terbatas) | 10 |
| perlu_koreksi | 1 |

Arti status: `cocok` = semua cek lolos dari teks lengkap; `cocok (sumber terbatas)` = lolos tetapi sumber hanya abstrak 600 karakter / rekaman berstatus abstrak saja; `cocok_sebagian (sumber terbatas)` = ada angka/model yang tak ditemukan karena abstrak terpotong; `perlu_cek_manual` = ada yang tak ditemukan padahal teks lengkap terbaca; `perlu_koreksi` = ada nama dataset di domain_tugas yang tidak ada di sumber.

## Rekaman yang perlu ditindaklanjuti

| ID | Status | Sumber | Angka | Tak ditemukan |
|---|---|---|---|---|
| SR0640 | perlu_koreksi | unduh | 1/1 | domain: Eropa |

## Rekaman dengan sumber terbatas (abstrak 600 karakter / abstrak saja)

| ID | Status | Angka | Tak ditemukan |
|---|---|---|---|
| SR0035 | cocok_sebagian (sumber terbatas) | 0/0 | bahasa: Turki |
| SR0052 | cocok_sebagian (sumber terbatas) | 3/11 | angka: 0,041, 0,058, 0,730, 0,824, 10, 5, 82, 91,09; jumlah_model: 5 |
| SR0094 | cocok_sebagian (sumber terbatas) | 0/2 | angka: 1, 210; model: Gemini, Llama, Mistral; bahasa: Prancis; jumlah_model: 7; jumlah_prompt: 210 |
| SR0188 | cocok_sebagian (sumber terbatas) | 0/5 | angka: 5,38, 5,56, 7,37, 9,15, 9,36 |
| SR0211 | cocok_sebagian (sumber terbatas) | 0/0 | model: GPT |
| SR0566 | cocok_sebagian (sumber terbatas) | 0/0 | bahasa: Uzbek |
| SR0204 | cocok_sebagian (sumber terbatas) | 1/4 | angka: 11,36, 18,76, 25,76; jumlah_model: 4; jumlah_prompt: 4 |
| SR0041 | cocok_sebagian (sumber terbatas) | 0/2 | angka: 0,057, 0,181 |
| SR0228 | cocok_sebagian (sumber terbatas) | 1/1 | jumlah_prompt: 3 |
| SR0369 | cocok_sebagian (sumber terbatas) | 5/9 | angka: 0.5, 1,0, 1,22, 7; model: Falcon, Mamba |

## Catatan

- `relevansi_indonesia = y` berarti 'contoh bahasa non-Inggris', bukan berarti sumber menyebut Indonesia.
- Angka yang tidak ditemukan pada rekaman bersumber abstrak 600 karakter belum tentu salah: abstrak OpenAlex terpotong; perlu teks lengkap.
- Verifikasi ini tidak menilai apakah ringkasan temuan setia pada sumber — itu tetap tugas penilai.
