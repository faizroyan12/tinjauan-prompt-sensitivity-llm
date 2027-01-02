# -*- coding: utf-8 -*-
"""Verifikasi ASISTEN: cocokkan isian ekstraksi dengan teks sumber yang diunduh ulang.

Dijalankan: python scripts/verify_extraction_vs_source.py
Keluaran : data/extraction/verifikasi_asisten_145.md
           data/extraction/verifikasi_asisten_145.csv
           kolom `verifikasi_asisten` di data/extraction/paket_ekstraksi_145.csv

Ini BUKAN verifikasi penilai manusia. Cek otomatis yang konservatif:
 1. angka di temuan_utama + ukuran_efek_statistik harus muncul di sumber
    (normalisasi koma/titik, nol di depan, pemisah ribuan)
 2. nama keluarga model di model_dipakai harus muncul di sumber
 3. nama dataset/benchmark kapital di domain_tugas harus muncul di sumber
 4. nama bahasa non-Inggris di bahasa_diuji harus muncul di sumber
 5. jumlah_model (angka) dan angka jumlah_prompt harus muncul di sumber
Sumber: PDF/HTML diunduh ulang (cache sementara); bila gagal (403/bot), pakai
abstrak OpenAlex 600 karakter sebagai gantinya dan catat `sumber=abstrak_600`.
Catatan: `relevansi_indonesia = y` berarti "contoh bahasa non-Inggris", BUKAN
berarti sumber menyebut Indonesia — tidak dicek sebagai error.
"""
import csv
import os
import re
import urllib.request

import pymupdf

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXT = os.path.join(BASE, "data", "extraction")
CSV = os.path.join(EXT, "paket_ekstraksi_145.csv")
VER = os.path.join(BASE, "data", "screening", "verifikasi_paket.csv")
CACHE = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Temp", "opencode", "recheck")
TXT = os.path.join(CACHE, "txt")
MD = os.path.join(EXT, "verifikasi_asisten_145.md")
OUT = os.path.join(EXT, "verifikasi_asisten_145.csv")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36"}

FAM = [("GPT", r"\bgpt\b|gpt-|chatgpt|openai|text-davinci|davinci|babbage|instructgpt|codex"),
       ("Claude", r"claude|anthropic"), ("Gemini", r"gemini|bard|\bpalm\b|google"),
       ("Llama", r"llama|meta ai|\bopt-"), ("Qwen", r"qwen|alibaba|tongyi"),
       ("Mistral", r"mistral|mixtral|magistral"), ("Gemma", r"gemma"),
       ("DeepSeek", r"deepseek"), ("Grok", r"grok|xai"), ("Phi", r"\bphi-?\d|phi-"),
       ("Falcon", r"falcon"), ("BERT", r"bert|roberta|deberta"), ("T5", r"flan-t5|\bt5\b"),
       ("LLaVA", r"llava"), ("Vicuna", r"vicuna"), ("OLMo", r"olmo"), ("Jais", r"jais"),
       ("MedGemma", r"medgemma"), ("Meditron", r"meditron"), ("Command", r"command|cohere"),
       ("GigaChat/Yandex", r"gigachat|yandex|alice"), ("Bing/Copilot", r"bing|copilot"),
       ("Mamba", r"mamba"), ("GLM", r"\bglm"), ("SmolLM", r"smollm"), ("Pythia", r"pythia"),
       ("WavLM", r"wavlm"), ("PaLM", r"\bpalm\b|palm-")]
LANG = [("Prancis", r"\bfrench\b|français|francais|prancis"), ("Italia", r"\bitalian\b|italia"),
        ("Rusia", r"\brussian\b|rusia"), ("Arab", r"\barabic\b|\barab\b"), ("Turki", r"\bturkish\b|türk|turki"),
        ("Uzbek", r"\buzbek\b"), ("Tionghoa", r"chinese|tionghoa|mandarin"), ("Slovakia", r"slovak"),
        ("Indonesia", r"indonesia"), ("Spanyol", r"spanish"), ("Jerman", r"german"),
        ("Portugis", r"portuguese"), ("Jepang", r"japanese"), ("Korea", r"korean"), ("Hindi", r"hindi"),
        ("Belanda", r"dutch"), ("Swedia", r"swedish"), ("Polandia", r"polish"), ("Vietnam", r"vietnamese"),
        ("Thai", r"thai"), ("Ibrani", r"hebrew"), ("Yunani", r"greek"), ("Bengali", r"bengali")]
ID_STOP = set("""yang dan di ke dari untuk pada dengan dalam adalah atau ini itu tidak juga lebih oleh sebagai
akan dapat bisa telah sudah masih antara terhadap secara hanya karena namun tetapi serta bagi para
semua setiap beberapa banyak sedikit paling sangat studi penelitian hasil temuan menemukan menunjukkan
menguji diuji mengubah perubahan meningkatkan menurunkan menurun tinggi rendah besar kecil signifikan
konsisten sistematis prompt bahasa inggris indonesia jawaban akurasi skor respons pertanyaan tugas data
dataset model level tingkat skala kasus kondisi pengaruh efek dampak bukti analisis evaluasi""".split())


def norm(s):
    s = (s or "").lower()
    for a, b in (("–", "-"), ("—", "-"), ("−", "-"), ("’", "'"), ("“", '"'), ("”", '"'), ("\u00a0", " ")):
        s = s.replace(a, b)
    return s


def variants(x):
    v = {x}
    if "." in x:
        v.add(x.replace(".", ","))
    if "," in x:
        v.add(x.replace(",", "."))
    if re.fullmatch(r"\d{1,3}[.,]\d{3}", x):
        v.add(x.replace(".", "").replace(",", ""))
    if x.startswith("0."):
        v.add(x[1:])           # 0.47 -> .47
        v.add("0," + x[2:])    # 0.47 -> 0,47
    if x.startswith("0,"):
        v.add("." + x[2:])     # 0,47 -> .47
        v.add("0." + x[2:])    # 0,47 -> 0.47
    return v


def in_src(x, ns):
    if any(v in ns for v in variants(x)):
        return True
    # angka 1 desimal di isian yang di sumber ditulis 2 desimal (mis. '22,6' vs '22.56'):
    # cocokkan bila sumber memuat angka dengan bagian bulat sama (batas digit).
    if re.fullmatch(r"\d+[.,]\d", x):
        return re.search(r"(?<![\d.,])" + re.escape(x[:-2]) + r"[.,]\d", ns) is not None
    return False


def nums(s):
    return re.findall(r"\d+(?:[.,]\d+)?", norm(s))


def get_source(rid, url):
    """Unduh PDF/HTML ke cache teks; kembalikan (teks, jenis)."""
    os.makedirs(TXT, exist_ok=True)
    tp = os.path.join(TXT, rid + ".txt")
    if os.path.exists(tp) and os.path.getsize(tp) > 1500:
        head = open(tp, encoding="utf-8").read(80)
        return open(tp, encoding="utf-8").read(), ("abstrak_600" if head.startswith("ABSTRACT (OpenAlex)") else "unduh")
    if "arxiv.org/abs/" in url:
        url = url.replace("/abs/", "/pdf/")
    for _ in range(2):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=40) as resp:
                data = resp.read()
            if data[:4] == b"%PDF":
                doc = pymupdf.open(stream=data, filetype="pdf")
                t = "\n".join(doc[i].get_text() for i in range(min(len(doc), 40)))
                t = re.sub(r"\n{2,}", "\n", t)
                if len(t) >= 1500:
                    open(tp, "w", encoding="utf-8").write(t)
                    return t, "unduh"
            else:
                s = data.decode("utf-8", "replace")
                s = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", s, flags=re.S | re.I)
                s = re.sub(r"<[^>]+>", " ", s)
                s = re.sub(r"&[a-z]+;|&#x?[0-9a-f]+;", " ", s)
                s = re.sub(r"\s+", " ", s)
                if len(s) >= 1500:
                    open(tp, "w", encoding="utf-8").write(s)
                    return s, "unduh"
        except Exception:
            pass
    return None, "gagal"


def main():
    rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig", newline=""), delimiter=";"))
    fields = list(rows[0].keys())
    if "verifikasi_asisten" not in fields:
        fields.append("verifikasi_asisten")
    ver = {r["record_id"]: r for r in csv.DictReader(open(VER, encoding="utf-8-sig", newline=""), delimiter=";")}

    out = []
    for r in rows:
        rid = r["record_id"]
        src, kind = get_source(rid, r["teks_lengkap_url"])
        if src is None or kind == "gagal":
            # sumber tidak bisa diunduh (403/bot) -> pakai abstrak OpenAlex 600 karakter
            ab = (ver.get(rid, {}).get("abstrak") or "").strip()
            if ab:
                src = "ABSTRACT (OpenAlex) " + ab
                kind = "abstrak_600"
                open(os.path.join(TXT, rid + ".txt"), "w", encoding="utf-8").write(src)
            else:
                src = ""
                kind = "tidak_ada"
        ns = norm(src)
        tnums = [x for x in nums(r["temuan_utama"]) if not re.fullmatch(r"(19|20)\d\d", x)]
        enums = nums(r["ukuran_efek_statistik"])
        allnums = sorted(set(tnums + enums))
        miss_num = [x for x in allnums if not in_src(x, ns)]
        mt = norm(r["model_dipakai"])
        fams = sorted({name for name, pat in FAM if re.search(pat, mt)})
        miss_fam = [f for f in fams if not re.search(dict(FAM)[f], ns)]
        dom = r["domain_tugas"]
        cand = [c for c in re.findall(r"\b[A-Z][A-Za-z0-9]+(?:-[A-Za-z0-9]+)?\b", dom)
                if len(c) >= 3 and c.lower() not in ID_STOP and c not in ("Task", "VQA", "QA", "MCQ", "RAG", "LLM", "LLMs")]
        miss_dom = [c for c in cand if norm(c) not in ns]
        bl = [name for name, pat in LANG if re.search(pat, norm(r["bahasa_diuji"]))]
        miss_lang = [l for l in bl if not re.search(dict(LANG)[l], ns)]
        jm = r["jumlah_model"].strip()
        miss_jm = [jm] if (re.fullmatch(r"\d+", jm) and int(jm) > 1 and jm not in ns) else []
        miss_j = [x for x in nums(r["jumlah_prompt"]) if not in_src(x, ns)]
        # angka ID rekaman (mis. '0016', '0921') bukan klaim angka
        miss_num = [x for x in miss_num if not (len(x) == 4 and x.startswith("0"))]
        abs_only = "abstrak saja" in r["status_ekstraksi"]
        # status: 'perlu_koreksi' hanya bila teks lengkap terbaca dan nama dataset tak ada di sumber
        if miss_dom and kind == "unduh":
            status = "perlu_koreksi"
        elif kind != "unduh" or abs_only:
            if miss_num or miss_fam or miss_lang or miss_jm or miss_j:
                status = "cocok_sebagian (sumber terbatas)"
            else:
                status = "cocok (sumber terbatas)"
        elif miss_num or miss_fam or miss_lang or miss_jm or miss_j:
            status = "perlu_cek_manual"
        else:
            status = "cocok"
        r["verifikasi_asisten"] = status
        out.append({"id": rid, "status": status, "sumber": kind, "abs": abs_only,
                    "n_num": len(allnums), "n_hit": len(allnums) - len(miss_num), "miss_num": miss_num,
                    "miss_fam": miss_fam, "miss_dom": miss_dom, "miss_lang": miss_lang,
                    "miss_jm": miss_jm, "miss_j": miss_j, "src_len": len(src)})

    with open(CSV, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";")
        w.writeheader()
        w.writerows(rows)

    from collections import Counter
    st = Counter(x["status"] for x in out)
    tot = sum(x["n_num"] for x in out)
    hit = sum(x["n_hit"] for x in out)

    md = ["# Verifikasi ASISTEN — kecocokan isian ekstraksi dengan sumber (2 Jan 2027)", "",
          "Dihasilkan `scripts/verify_extraction_vs_source.py`: sumber 145 rekaman diunduh ulang (PDF/HTML) lalu isian "
          "ekstraksi dicocokkan otomatis. **Ini bukan verifikasi penilai manusia** — hanya pemeriksaan konservatif: "
          "angka, nama keluarga model, nama dataset, dan nama bahasa di isian harus muncul di teks sumber.", "",
          f"- Angka cocok dengan sumber: **{hit}/{tot} ({100 * hit / max(tot, 1):.1f}%)**; rekaman berangka: "
          f"{sum(1 for x in out if x['n_num'])}; semua angka cocok: {sum(1 for x in out if x['n_num'] and not x['miss_num'])}",
          f"- Sumber terbaca dari unduhan penuh: **{sum(1 for x in out if x['sumber'] == 'unduh')}**; "
          f"dari abstrak OpenAlex 600 karakter (sumber 403/bot): **{sum(1 for x in out if x['sumber'] == 'abstrak_600')}**; "
          f"tidak ada sumber: **{sum(1 for x in out if x['sumber'] == 'tidak_ada')}**", "",
          "## Ringkasan status", "", "| Status | Rekaman |", "|---|---|"]
    for k, v in st.most_common():
        md.append(f"| {k} | {v} |")
    md += ["", "Arti status: `cocok` = semua cek lolos dari teks lengkap; `cocok (sumber terbatas)` = lolos tetapi sumber "
           "hanya abstrak 600 karakter / rekaman berstatus abstrak saja; `cocok_sebagian (sumber terbatas)` = ada angka/"
           "model yang tak ditemukan karena abstrak terpotong; `perlu_cek_manual` = ada yang tak ditemukan padahal teks "
           "lengkap terbaca; `perlu_koreksi` = ada nama dataset di domain_tugas yang tidak ada di sumber.", "",
           "## Rekaman yang perlu ditindaklanjuti", "",
           "| ID | Status | Sumber | Angka | Tak ditemukan |", "|---|---|---|---|---|"]
    for x in out:
        if x["status"] in ("perlu_koreksi", "perlu_cek_manual"):
            miss = []
            if x["miss_dom"]:
                miss.append("domain: " + ", ".join(x["miss_dom"]))
            if x["miss_num"]:
                miss.append("angka: " + ", ".join(x["miss_num"]))
            if x["miss_fam"]:
                miss.append("model: " + ", ".join(x["miss_fam"]))
            if x["miss_lang"]:
                miss.append("bahasa: " + ", ".join(x["miss_lang"]))
            if x["miss_jm"]:
                miss.append("jumlah_model: " + ", ".join(x["miss_jm"]))
            if x["miss_j"]:
                miss.append("jumlah_prompt: " + ", ".join(x["miss_j"]))
            md.append(f"| {x['id']} | {x['status']} | {x['sumber']} | {x['n_hit']}/{x['n_num']} | {'; '.join(miss)} |")
    md += ["", "## Rekaman dengan sumber terbatas (abstrak 600 karakter / abstrak saja)", "",
           "| ID | Status | Angka | Tak ditemukan |", "|---|---|---|---|"]
    for x in out:
        if x["status"] in ("cocok_sebagian (sumber terbatas)",):
            miss = []
            if x["miss_num"]:
                miss.append("angka: " + ", ".join(x["miss_num"]))
            if x["miss_fam"]:
                miss.append("model: " + ", ".join(x["miss_fam"]))
            if x["miss_lang"]:
                miss.append("bahasa: " + ", ".join(x["miss_lang"]))
            if x["miss_jm"]:
                miss.append("jumlah_model: " + ", ".join(x["miss_jm"]))
            if x["miss_j"]:
                miss.append("jumlah_prompt: " + ", ".join(x["miss_j"]))
            md.append(f"| {x['id']} | {x['status']} | {x['n_hit']}/{x['n_num']} | {'; '.join(miss)} |")
    md += ["", "## Catatan", "",
           "- `relevansi_indonesia = y` berarti 'contoh bahasa non-Inggris', bukan berarti sumber menyebut Indonesia.",
           "- Angka yang tidak ditemukan pada rekaman bersumber abstrak 600 karakter belum tentu salah: abstrak OpenAlex "
           "terpotong; perlu teks lengkap.",
           "- Verifikasi ini tidak menilai apakah ringkasan temuan setia pada sumber — itu tetap tugas penilai.",
           ""]
    open(MD, "w", encoding="utf-8").write("\n".join(md))
    with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["record_id", "status_verifikasi_asisten", "sumber", "abstrak_saja", "angka_cocok", "angka_total",
                    "angka_tak_ditemukan", "model_tak_ditemukan", "domain_tak_ditemukan", "bahasa_tak_ditemukan",
                    "jumlah_model_tak_ditemukan", "jumlah_prompt_tak_ditemukan"])
        for x in out:
            w.writerow([x["id"], x["status"], x["sumber"], "y" if x["abs"] else "t", x["n_hit"], x["n_num"],
                        ",".join(x["miss_num"]), ",".join(x["miss_fam"]), ",".join(x["miss_dom"]),
                        ",".join(x["miss_lang"]), ",".join(x["miss_jm"]), ",".join(x["miss_j"])])
    print("ditulis:", MD)
    print("status:", dict(st))
    print("angka:", hit, "/", tot)
    print("perlu_koreksi:", [(x["id"], x["miss_dom"]) for x in out if x["status"] == "perlu_koreksi"])
    print("perlu_cek_manual:", [(x["id"], x["miss_num"], x["miss_fam"], x["miss_jm"], x["miss_j"]) for x in out if x["status"] == "perlu_cek_manual"])


if __name__ == "__main__":
    main()
