"""Deduplikasi + penyaringan awal judul-abstrak (rule-based) untuk scoping review.

Dijalankan: python scripts/screen_title_abstract.py
Masukan  : data/search/openalex_*.csv, data/search/arxiv_*.csv
Keluaran : data/screening/records_unik.csv          (gabungan terdeduplikasi)
           data/screening/screening_judul_abstrak.csv (keputusan awal otomatis + alasan)
           data/screening/ringkasan_flow.txt        (angka alur PRISMA-ScR)

Catatan: keputusan di sini adalah SARAN OTOMATIS berbasis kata kunci; tetap harus
diverifikasi penilai manusia sebelum dipakai di naskah.
"""
import csv
import glob
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEARCH = os.path.join(BASE, "data", "search")
OUT = os.path.join(BASE, "data", "screening")

MANIP = [
    "prompt sensitivity", "prompt variation", "prompt robustness", "framing", "framed",
    "sycophan", "presupposition", "presuppose", "spurious feature", "prompt format",
    "prompt order", "prompt design", "prompt wording", "prompt phrasing", "question order",
    "question wording", "option order", "answer order", "prompt engineering", "prompt bias",
    "prompt perturbation", "prompt paraphrase", "prompt template", "instruction sensitivity",
    "anchoring", "order effect", "primacy", "recency", "nudge", "leading question",
]
LLM = [
    "language model", "large language", "llm", "llms", "gpt", "chatgpt", "transformer",
    "generative ai", "generative artificial", "foundation model", "claude", "gemini",
    "llama", "mistral", "openai", "instruction-tuned", "aligned model",
]
REVIEWISH = ["review", "survey", "overview", "meta-analysis", "systematic"]


def norm_title(t):
    t = (t or "").lower()
    t = re.sub(r"[^a-z0-9]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def hits(text, terms):
    low = (text or "").lower()
    return [w for w in terms if w in low]


def load_csv(pattern, source):
    rows = []
    for p in sorted(glob.glob(os.path.join(SEARCH, pattern))):
        with open(p, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f, delimiter=";"):
                if source == "OpenAlex":
                    rows.append({
                        "sumber": source, "id_sumber": r.get("openalex_id", ""),
                        "doi": r.get("doi", ""), "judul": r.get("judul", ""),
                        "tahun": r.get("tahun", ""), "venue": r.get("venue", ""),
                        "tipe": r.get("tipe", ""), "penulis": r.get("penulis", ""),
                        "abstrak": r.get("abstrak", ""), "query_id": r.get("query_id", ""),
                    })
                else:
                    rows.append({
                        "sumber": source, "id_sumber": r.get("arxiv_id", ""),
                        "doi": "", "judul": r.get("judul", ""),
                        "tahun": r.get("tahun", ""), "venue": "arXiv",
                        "tipe": "preprint", "penulis": r.get("penulis", ""),
                        "abstrak": r.get("ringkasan", ""), "query_id": r.get("query_id", ""),
                    })
    return rows


def main():
    os.makedirs(OUT, exist_ok=True)
    oa = load_csv("openalex_*.csv", "OpenAlex")
    ax = load_csv("arxiv_*.csv", "arXiv")
    n_raw = len(oa) + len(ax)

    # --- deduplikasi: id sumber, lalu judul ternormalisasi ---
    seen_id, seen_title, unik = set(), {}, []
    for r in oa + ax:
        key_id = (r["sumber"], r["id_sumber"])
        key_title = norm_title(r["judul"])
        if key_id in seen_id or (key_title and key_title in seen_title):
            continue
        seen_id.add(key_id)
        if key_title:
            seen_title[key_title] = True
        unik.append(r)

    # --- penyaringan awal ---
    out = []
    for i, r in enumerate(unik, 1):
        teks = r["judul"] + " " + r["abstrak"]
        m = hits(teks, MANIP)
        l = hits(teks, LLM)
        th = int(r["tahun"]) if str(r["tahun"]).isdigit() else 0
        rev = hits(r["judul"], REVIEWISH)
        if th and th < 2017:
            kep, alasan = "eksklusi_awal", "tahun < 2017"
        elif m and l:
            if rev:
                kep, alasan = "mungkin", "relevan tetapi judul tampak review/survey (cek tipe)"
            else:
                kep, alasan = "inklusi_awal", "kata kunci manipulasi + LLM ditemukan"
        elif m or l:
            kep, alasan = "mungkin", "hanya satu blok kata kunci ditemukan"
        else:
            kep, alasan = "eksklusi_awal", "tidak ada kata kunci manipulasi/LLM"
        out.append({
            "record_id": f"SR{i:04d}", "sumber": r["sumber"], "id_sumber": r["id_sumber"],
            "doi": r["doi"], "judul": r["judul"], "tahun": r["tahun"], "venue": r["venue"],
            "tipe": r["tipe"], "penulis": r["penulis"], "query_id": r["query_id"],
            "kata_manipulasi": "; ".join(m), "kata_llm": "; ".join(l),
            "keputusan_awal": kep, "alasan": alasan,
            "abstrak": r["abstrak"][:600],
            "verifikasi_manusia": "", "catatan_penilai": "",
        })

    fields_u = ["record_id", "sumber", "id_sumber", "doi", "judul", "tahun", "venue", "tipe", "penulis", "query_id"]
    with open(os.path.join(OUT, "records_unik.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields_u, delimiter=";")
        w.writeheader()
        w.writerows([{k: o[k] for k in fields_u} for o in out])
    with open(os.path.join(OUT, "screening_judul_abstrak.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()), delimiter=";")
        w.writeheader()
        w.writerows(out)

    from collections import Counter
    c = Counter(o["keputusan_awal"] for o in out)
    src = Counter(o["sumber"] for o in out)
    lines = [
        "ALUR PENYARINGAN AWAL (otomatis, belum diverifikasi manusia)",
        f"Rekaman teridentifikasi: OpenAlex {len(oa)} + arXiv {len(ax)} = {n_raw}",
        f"Duplikat (id/judul sama) dihapus: {n_raw - len(unik)}",
        f"Rekaman unik disaring judul-abstrak: {len(unik)}  (OpenAlex {src['OpenAlex']}, arXiv {src['arXiv']})",
        f"  inklusi_awal : {c.get('inklusi_awal', 0)}",
        f"  mungkin      : {c.get('mungkin', 0)}",
        f"  eksklusi_awal: {c.get('eksklusi_awal', 0)}",
        "Langkah berikut: verifikasi manusia atas kolom verifikasi_manusia (y/t) pada screening_judul_abstrak.csv",
    ]
    txt = "\n".join(lines)
    with open(os.path.join(OUT, "ringkasan_flow.txt"), "w", encoding="utf-8") as f:
        f.write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
