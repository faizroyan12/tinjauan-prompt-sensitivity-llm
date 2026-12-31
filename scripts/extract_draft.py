"""Draf ekstraksi otomatis dari judul + abstrak (194 rekaman lolos).

Dijalankan: python scripts/extract_draft.py
Masukan  : data/screening/teks_lengkap_194.csv, verifikasi_paket.csv
Keluaran : data/extraction/draf_ekstraksi_194.csv  (+ ringkasan_draf_ekstraksi.txt)

Semua nilai di sini adalah EKSTRAKSI DRAF dari judul+abstrak (bukan teks lengkap),
status_ekstraksi = 'draf_otomatis' — wajib diverifikasi penilai saat membaca teks lengkap.
"""
import csv
import os
import re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCREEN = os.path.join(BASE, "data", "screening")
EXTR = os.path.join(BASE, "data", "extraction")

MODELS = {
    "GPT/ChatGPT": r"\bgpt\b|chatgpt|openai",
    "Claude": r"claude",
    "Gemini": r"gemini",
    "Llama": r"llama",
    "Qwen": r"qwen",
    "Mistral": r"mistral|mixtral",
    "DeepSeek": r"deepseek",
    "Gemma": r"gemma",
    "Phi": r"\bphi-?\d",
    "Command/Cohere": r"\bcohere|command-r",
    "Nemotron": r"nemotron",
    "Grok": r"\bgrok\b",
    "GLM": r"\bglm[- ]?\d",
}
BAHASA = {
    "Inggris": r"\benglish\b",
    "Indonesia": r"\bindonesian?\b|bahasa indonesia",
    "Tionghoa": r"\bchinese\b|mandarin",
    "Arab": r"\barabic\b",
    "Multibahasa": r"multilingual|cross-lingual|crosslingual|low-resource",
    "Spanyol": r"\bspanish\b", "Prancis": r"\bfrench\b", "Jerman": r"\bgerman\b",
    "Jepang": r"\bjapanese\b", "Korea": r"\bkorean\b", "Turki": r"\bturkish\b",
}
DOMAIN = {
    "kesehatan/medis": r"\bmedical\b|\bclinical\b|\bhealthcare\b|\bhealth\b|\bpatient|\bdiagnos|\bradiology\b|\bdermatolog|\bnursing\b",
    "pendidikan/asesmen": r"\beducation\b|\beducational\b|\bstudent|\bgrading\b|\bessay scoring\b|\bassessment\b",
    "hukum": r"\blegal\b|\blaw\b|\bcourt\b",
    "keuangan/ekonomi": r"\bfinancial\b|\bfinance\b|\beconomic|\bmarket\b|\binvest(?:or|ment|ing|ed|s)\b|\bbank(ing)?\b",
    "kode/software": r"\bcode\b|\bsoftware\b|\bprogramming\b|\bbug\b|\bvulnerab",
    "evaluasi/benchmark": r"\bbenchmark|\bevaluat|\bjudge\b|\bmetric|\bleaderboard\b",
    "sosial/opini": r"\bsocial\b|\bopinion\b|\bpolitic|\bmoral\b|\bpersuas|\battitude|\bvalue",
}


def find(text, dict_):
    out = [k for k, pat in dict_.items() if re.search(pat, text or "", re.I)]
    return out


def main():
    ft = list(csv.DictReader(open(os.path.join(SCREEN, "teks_lengkap_194.csv"), encoding="utf-8-sig", newline=""), delimiter=";"))
    vp = {r["record_id"]: r for r in csv.DictReader(open(os.path.join(SCREEN, "verifikasi_paket.csv"), encoding="utf-8-sig", newline=""), delimiter=";")}
    out = []
    for r in ft:
        p = vp.get(r["record_id"], {})
        teks = (r["judul"] or "") + ". " + (p.get("abstrak") or "")
        models = find(teks, MODELS)
        bahasa = find(teks, BAHASA)
        domain = find(teks, DOMAIN)
        if not domain:
            domain = ["umum/lainnya"]
        # jumlah prompt (angka + kata prompt/variants/templates/questions/items/tasks)
        m = re.search(r"(\d{1,4})\s*(?:different\s+|distinct\s+|unique\s+|diverse\s+)?(prompts?|prompt variants?|variants?|templates?|questions?|items?|tasks?)", teks, re.I)
        jml = m.group(0) if m else ""
        # ukuran efek / statistik
        me = re.search(r"(?:accuracy|f1|score|performance|difference|delta|drop|gap|increase|decrease)[^.]{0,40}?\d+(?:\.\d+)?\s*(?:%|points?|percentage points?)", teks, re.I)
        efek = me.group(0)[:120] if me else ""
        relevan_id = "y" if "indonesia" in teks.lower() else "n"
        out.append({
            "record_id": r["record_id"],
            "penulis_tahun": (p.get("penulis", "") or "").split(";")[0].strip() + (f", {r['tahun']}" if r["tahun"] else ""),
            "venue": r["venue"], "doi": r["doi"], "sumber": r["sumber"], "id_sumber": r["id_sumber"],
            "teks_lengkap_url": r.get("pdf_url") or r.get("oa_url") or "",
            "keputusan_teks_lengkap": r["keputusan_teks_lengkap"],
            "model": "; ".join(models) if models else "tidak terdeteksi di judul/abstrak",
            "bahasa": "; ".join(bahasa) if bahasa else "tidak disebut di judul/abstrak",
            "domain_tugas": "; ".join(domain),
            "jenis_manipulasi": p.get("tema_inti", "") + ("; " + p.get("tema_sekunder", "") if p.get("tema_sekunder") else ""),
            "jumlah_prompt_disebut": jml,
            "ukuran_efek_disebut": efek,
            "temuan_utama": "",          # diisi penilai dari teks lengkap
            "keterbatasan": "",          # diisi penilai dari teks lengkap
            "relevansi_indonesia": relevan_id,
            "status_ekstraksi": "draf_otomatis",
            "verifikasi_penilai": "",
            "catatan_penilai": "",
        })

    fields = list(out[0].keys())
    with open(os.path.join(EXTR, "draf_ekstraksi_194.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";")
        w.writeheader()
        w.writerows(out)

    mc = Counter()
    for o in out:
        for m in o["model"].split("; "):
            mc[m] += 1
    bc = Counter()
    for o in out:
        for b in o["bahasa"].split("; "):
            bc[b] += 1
    lines = [
        f"DRAF EKSTRAKSI OTOMATIS (judul+abstrak) — {len(out)} rekaman",
        "Status: draf_otomatis; temuan_utama, keterbatasan, ukuran_efek perlu diisi penilai dari teks lengkap.",
        "",
        "Model terdeteksi di judul/abstrak:",
    ] + [f"  {k}: {v}" for k, v in mc.most_common()] + ["", "Bahasa disebut:"]
    lines += [f"  {k}: {v}" for k, v in bc.most_common()]
    lines += ["", f"Rekaman menyebut Indonesia: {sum(1 for o in out if o['relevansi_indonesia'] == 'y')}"]
    lines += [f"  - {o['record_id']} {o['judul'] if 'judul' in o else ''}" for o in out if o["relevansi_indonesia"] == "y"]
    open(os.path.join(EXTR, "ringkasan_draf_ekstraksi.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines[:30]))


if __name__ == "__main__":
    main()
