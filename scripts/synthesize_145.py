# -*- coding: utf-8 -*-
"""Sintesis bertabulasi atas 145 rekaman ekstraksi (draf asisten).

Dijalankan: python scripts/synthesize_145.py
Keluaran : data/extraction/sintesis_145.md
           data/extraction/tabel_sintesis_145.csv

Semua angka dihitung otomatis dari kolom hasil ekstraksi (draf asisten, BELUM
diverifikasi penilai). Kategori domain dan arah temuan adalah SARAN OTOMATIS
berbasis kata kunci — wajib diverifikasi penilai sebelum masuk naskah.
"""
import csv
import os
import re
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(BASE, "data", "extraction", "paket_ekstraksi_145.csv")
MD = os.path.join(BASE, "data", "extraction", "sintesis_145.md")
OUT = os.path.join(BASE, "data", "extraction", "tabel_sintesis_145.csv")

# ---- saran otomatis kategori domain (kata kunci pada domain_tugas) ----------
DOMAIN_RULES = [
    ("Kesehatan & kedokteran", r"kesehatan|medis|medqa|medmcqa|pubmedqa|klinis|radiolog|dermatolog|ortopedi|demensia|opioid|perawatan|vqa-rad|slake|cancer|melanoma|dokter|pasien"),
    ("Penilaian LLM (LLM-as-a-Judge)", r"llm-as-a-judge|judge|penilaian kualitas artikel|divergent thinking|provenance|essay scoring|automated essay|humor judgment|sentimen"),
    ("Sycophancy & tekanan pengguna", r"sycophancy|tekanan|persuasi|opini pengguna|false premise|false presupposition|klaim pengguna|user-belief|rebuttal|kolusi|voting|collective-action|prisoner"),
    ("Politik, sosial & bias", r"politik|bias|fairness|bbq|ideolog|opini|misinformasi|klaim|keberlanjutan|kebijakan|media|migrasi|sosial"),
    ("Pengambilan keputusan & ekonomi", r"keputusan|decision|keuangan|saham|pasar|game|simulasi|konsumen|hukum|legal"),
    ("Matematika, logika & penalaran", r"matematika|gsm8k|reasoning|logika|bbh|mbpp|penalaran|benchmark penalaran|distractor|hpc"),
    ("Pemrograman & keamanan", r"pemrograman|kode|code|kerentanan|cve|swe-bench|livecodebench|software|uml|keamanan|prompt sistem|adversarial"),
    ("Klasifikasi & NLU umum", r"klasifikasi|nlu|superglue|nli|natural instructions|few-shot|sentimen|embedding|information retrieval|ranking|asr|teks|linguistik|pragmatik|presupposition"),
    ("Multimodal & vision-language", r"vision|vlm|vqa|gambar|image|video|radiologi|grounding|hrbench|gasvideo"),
    ("QA & benchmark umum", r"\bqa\b|mcq|benchmark|evaluasi|triviaqa|hotpotqa|mmlu|arc|supernaturalinstructions|rag|11 dataset|4 tugas nlp"),
    ("Perilaku/identitas agen & LLM", r"perilaku|identitas|ekspresi diri|relasional|alignment|entropi|agen generatif|gabm|efisiensi energi"),
    ("Lainnya / umum", r"."),
]

# ---- saran otomatis arah temuan (kata kunci pada temuan+efek) ---------------
ARAH_RULES = [
    ("menurunkan performa/kualitas", r"menurunkan|turun|lebih rendah|degradasi|drop|menurun|berkurang|berkurangnya|penurunan|collapse|backfire|gagal|salah|rendah|brittle|rapuh|terganggu|flip|berubah|bergeser|menggeser|mengubah|distorsi|bias|overstate|sycophan|salah mengidentifikasi|memburuk|melorot|melemah"),
    ("meningkatkan performa/kualitas", r"meningkatkan|naik|lebih tinggi|membaik|mengungguli|gain|peningkatan|\+|menguatkan|menaikkan"),
    ("campuran / bergantung kondisi", r"bervariasi|bergantung|tergantung|berbeda antar|heterogen|tidak konsisten|campuran|tradeoff|trade-off|paradoks|inverted"),
]


def kategori_domain(dom):
    d = (dom or "").lower()
    for nama, pat in DOMAIN_RULES:
        if re.search(pat, d):
            return nama
    return "Lainnya / umum"


def arah_temuan(txt):
    t = (txt or "").lower()
    hits = [nama for nama, pat in ARAH_RULES if re.search(pat, t)]
    if not hits:
        return "tidak terklasifikasi (saran otomatis)"
    if len(hits) == 1:
        return hits[0]
    return "campuran / bergantung kondisi"


def bucket_model(v):
    v = (v or "").strip().lower()
    if v in ("", "tidak jelas", "tidak disebut", "tidak disebut eksplisit", "tidak jelas di abstrak"):
        return "tidak disebut"
    m = re.match(r"\d+", v)
    if m:
        n = int(m.group(0))
        if n == 1:
            return "1 model"
        if n <= 4:
            return "2-4 model"
        if n <= 9:
            return "5-9 model"
        return ">=10 model"
    if "beberapa" in v or "+" in v or "keluarga" in v:
        return "beberapa (tidak dirinci)"
    return "tidak disebut"


def cell(v, n=None):
    v = (v or "").replace("|", "/").replace("\n", " ").strip()
    if n and len(v) > n:
        v = v[: n - 1] + "…"
    return v or "-"


def main():
    rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig", newline=""), delimiter=";"))
    n = len(rows)
    for r in rows:
        r["_kat_domain"] = kategori_domain(r["domain_tugas"])
        r["_arah"] = arah_temuan(r["temuan_utama"] + " " + r["ukuran_efek_statistik"])
        r["_bucket_model"] = bucket_model(r["jumlah_model"])

    tema = Counter()
    for r in rows:
        for t in r["jenis_manipulasi"].split(";"):
            t = t.strip()
            if t:
                tema[t] += 1
    tema_multi = sum(1 for r in rows if ";" in r["jenis_manipulasi"])

    by_tahun = Counter(r["tahun"] for r in rows)
    by_tipe = Counter(r["tipe"] for r in rows)
    by_kat = Counter(r["_kat_domain"] for r in rows)
    by_bucket = Counter(r["_bucket_model"] for r in rows)
    by_arah = Counter(r["_arah"] for r in rows)

    # bahasa: normalisasi ringan
    non_ing = [r for r in rows if not r["bahasa_diuji"].strip().startswith("Inggris") or ";" in r["bahasa_diuji"] or "Multibahasa" in r["bahasa_diuji"]]
    ing_only = n - len(non_ing)

    # tema x domain
    cross = defaultdict(Counter)
    for r in rows:
        for t in set(x.strip() for x in r["jenis_manipulasi"].split(";") if x.strip()):
            cross[t][r["_kat_domain"]] += 1

    # status bukti
    abstrak_only = sum(1 for r in rows if "abstrak saja" in r["status_ekstraksi"])
    teks_lengkap = n - abstrak_only
    # Kolom verifikasi_penilai diisi USULAN ASISTEN (2 Jan 2027); belum diverifikasi penilai manusia.
    nilai_verif = Counter((r["verifikasi_penilai"] or "").strip() or "(kosong)" for r in rows)
    usulan_terisi = sum(v for k, v in nilai_verif.items() if k != "(kosong)")
    rincian_usulan = "; ".join(f"{k} {nilai_verif[k]}" for k in ("y", "koreksi", "ragu", "t") if nilai_verif[k])
    belum_verif_manusia = n  # semua masih usulan asisten sampai penilai manusia memverifikasi

    # kandidat non-eligible / duplikat (dari keterbatasan/catatan)
    non_eligible = [r["record_id"] for r in rows if "tidak eligible" in (r["keterbatasan"] + r["catatan_penilai"]).lower() or "non-studi-primer" in r["catatan_penilai"].lower()]
    duplikat = [r["record_id"] for r in rows if "duplikat" in (r["keterbatasan"] + r["catatan_penilai"]).lower()]

    md = []
    A = md.append
    A("# Sintesis bertabulasi — 145 rekaman ekstraksi (draf asisten, diperbarui 2 Jan 2027)")
    A("")
    A("Sumber: `data/extraction/paket_ekstraksi_145.csv`. Dihitung oleh `scripts/synthesize_145.py`. "
      "**Semua isian ekstraksi masih `draf_asisten`.** Kolom `verifikasi_penilai` berisi **USULAN ASISTEN** untuk "
      f"{usulan_terisi}/{n} rekaman ({rincian_usulan}) dan **belum diverifikasi penilai manusia** "
      f"({belum_verif_manusia}/{n} belum terverifikasi penilai). Kategori domain dan arah temuan adalah "
      "**saran otomatis berbasis kata kunci** — bukan hasil penilaian manual; wajib diperiksa penilai sebelum "
      "dipakai di naskah. Jumlah tema tidak saling eksklusif.")
    A("")
    A("## 1. Karakteristik sumber")
    A("")
    A("| Karakteristik | Jumlah |")
    A("|---|---|")
    A(f"| Total rekaman paket ekstraksi | {n} |")
    A(f"| Dibaca teks lengkap (draf asisten) | {teks_lengkap} |")
    A(f"| Hanya abstrak/halaman | {abstrak_only} |")
    A(f"| Terisi usulan asisten (`verifikasi_penilai`) | {usulan_terisi} ({rincian_usulan}) |")
    A(f"| Belum diverifikasi penilai manusia | {belum_verif_manusia} |")
    for k, v in sorted(by_tipe.items(), key=lambda t: -t[1]):
        A(f"| Tipe: {k} | {v} |")
    A("")
    A("**Tahun publikasi (metadata):** " + "; ".join(f"{k} ({v})" for k, v in sorted(by_tahun.items())))
    A("")
    A("## 2. Tema manipulasi (multi-label, dari kolom `jenis_manipulasi`)")
    A("")
    A("| Tema | Rekaman |")
    A("|---|---|")
    for k, v in tema.most_common():
        A(f"| {k} | {v} |")
    A(f"| _rekaman dengan >1 tema_ | {tema_multi} |")
    A("")
    A("## 3. Kategori domain tugas (saran otomatis)")
    A("")
    A("| Kategori | Rekaman |")
    A("|---|---|")
    for k, v in by_kat.most_common():
        A(f"| {k} | {v} |")
    A("")
    A("## 4. Jumlah model yang diuji")
    A("")
    A("| Rentang jumlah model | Rekaman |")
    A("|---|---|")
    for k in ("1 model", "2-4 model", "5-9 model", ">=10 model", "beberapa (tidak dirinci)", "tidak disebut"):
        if by_bucket.get(k):
            A(f"| {k} | {by_bucket[k]} |")
    A("")
    A("**Keluarga model yang disebut (saran otomatis dari kolom `model_dipakai`; multi-label, nama model adalah draf asisten):**")
    A("")
    A("| Keluarga | Rekaman menyebut |")
    A("|---|---|")
    fam = [("GPT / ChatGPT / OpenAI", r"gpt|chatgpt|openai"), ("Llama (Meta)", r"llama"),
           ("Qwen (Alibaba)", r"qwen"), ("Mistral", r"mistral"), ("Claude (Anthropic)", r"claude"),
           ("Gemini (Google)", r"gemini"), ("Gemma (Google)", r"gemma"), ("DeepSeek", r"deepseek"),
           ("Phi (Microsoft)", r"phi-"), ("Grok (xAI)", r"grok"), ("PaLM", r"palm|bard")]
    for nama, pat in fam:
        c = sum(1 for r in rows if re.search(pat, r["model_dipakai"], re.I))
        A(f"| {nama} | {c} |")
    A("")
    A("## 5. Bahasa pengujian")
    A("")
    A(f"- Hanya Inggris (atau tidak menyebut bahasa lain): **{ing_only}** rekaman")
    A(f"- Menyebut bahasa non-Inggris / multibahasa: **{len(non_ing)}** rekaman")
    A("")
    A("| ID | Bahasa |")
    A("|---|---|")
    for r in sorted(non_ing, key=lambda x: x["record_id"]):
        A(f"| {r['record_id']} | {cell(r['bahasa_diuji'])} |")
    A("")
    y_ids = [r["record_id"] for r in rows if r["relevansi_indonesia"].strip().startswith("y")]
    A(f"**Relevansi Indonesia:** {n - len(y_ids)} rekaman diberi `t` dan {len(y_ids)} rekaman (`y`) dijadikan contoh "
      "bahasa non-Inggris yang relevan sebagai pembanding; tidak ada satu pun yang menguji bahasa Indonesia secara empiris.")
    A("")
    A("## 6. Arah temuan (saran otomatis dari kata kunci)")
    A("")
    A("| Arah | Rekaman |")
    A("|---|---|")
    for k, v in by_arah.most_common():
        A(f"| {k} | {v} |")
    A("")
    A("## 7. Silang tema × domain (saran otomatis)")
    A("")
    kats = [k for k, _ in by_kat.most_common()]
    A("| Tema | " + " | ".join(kats) + " |")
    A("|---|" + "---|" * len(kats))
    for t, _ in tema.most_common():
        A(f"| {t} | " + " | ".join(str(cross[t].get(k, 0)) for k in kats) + " |")
    A("")
    A("## 8. Catatan kualitas yang memengaruhi sintesis")
    A("")
    A(f"- Kandidat non-studi-primer / tidak eligible (dari catatan ekstraksi): {', '.join(non_eligible) or '-'}")
    A(f"- Kandidat duplikat: {', '.join(duplikat) or '-'}")
    A("- Rekaman `abstrak saja` tidak boleh dijadikan dasar klaim angka tanpa verifikasi teks lengkap.")
    A("- Semua nama model, jumlah prompt, dan angka efek adalah ringkasan asisten dari teks — belum diverifikasi.")
    A("")
    A("## 9. Tabel sintesis ringkas (untuk lampiran)")
    A("")
    A("| ID | Tahun | Tema | Domain (saran) | Model (bucket) | Bahasa | Arah (saran) |")
    A("|---|---|---|---|---|---|---|")
    for r in sorted(rows, key=lambda x: x["record_id"]):
        A("| " + " | ".join([
            r["record_id"], cell(r["tahun"]),
            cell(r["jenis_manipulasi"].replace("prompt sensitivity/variation", "PS")
                 .replace("prompt robustness/perturbation", "PR")
                 .replace("presupposition/false premise", "PRE")
                 .replace("order/format", "OF").replace("framing", "FR")),
            r["_kat_domain"], r["_bucket_model"], cell(r["bahasa_diuji"]), r["_arah"],
        ]) + " |")
    A("")
    open(MD, "w", encoding="utf-8").write("\n".join(md))

    with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["record_id", "tahun", "tipe", "tema", "kategori_domain_saran", "bucket_model",
                    "jumlah_model", "bahasa_diuji", "arah_temuan_saran", "status_ekstraksi"])
        for r in sorted(rows, key=lambda x: x["record_id"]):
            w.writerow([r["record_id"], r["tahun"], r["tipe"], r["jenis_manipulasi"], r["_kat_domain"],
                        r["_bucket_model"], r["jumlah_model"], r["bahasa_diuji"], r["_arah"], r["status_ekstraksi"]])

    print("ditulis:", MD)
    print("ditulis:", OUT)
    print("tema:", tema.most_common())
    print("domain:", by_kat.most_common())
    print("bucket:", by_bucket.most_common())
    print("arah:", by_arah.most_common())
    print("non-Inggris:", len(non_ing), "| abstrak saja:", abstrak_only, "| usulan verifikasi:", usulan_terisi, "| belum diverifikasi penilai manusia:", belum_verif_manusia)
    print("non-eligible:", non_eligible)
    print("duplikat:", duplikat)


if __name__ == "__main__":
    main()
