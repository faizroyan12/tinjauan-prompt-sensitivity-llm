"""Shortlist prioritas dari hasil penyaringan awal (untuk verifikasi manusia).

Dijalankan: python scripts/shortlist.py
Masukan  : data/screening/screening_judul_abstrak.csv
Keluaran : data/screening/screening_judul_abstrak.csv (diperbarui: review_terdeteksi,
           tipe_non_primer, skor_relevansi, prioritas)
           data/screening/shortlist_prioritasA.csv   (kandidat paling kuat untuk dicek penilai)
           data/screening/shortlist_prioritasA.md    (daftar 40 teratas, mudah dibaca)
           data/screening/ringkasan_flow.txt         (diperbarui)

Prioritas (saran, bukan keputusan final):
  A = judul memuat istilah manipulasi prompt DAN istilah LLM, bukan review/survey, bukan
      dataset/software/registrasi studi -> kandidat terkuat
  B = judul memuat istilah manipulasi prompt (istilah LLM hanya di abstrak)
  C = relevan menurut kata kunci abstrak saja (presisi lebih rendah)
  D = eksklusi otomatis (tahun < 2017, review/survey, non-primer) atau tidak relevan
"""
import csv
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "data", "screening")
SRC = os.path.join(OUT, "screening_judul_abstrak.csv")

MAN_TITLE = ["prompt sens", "prompt vari", "prompt robust", "framing", "framed", "sycophan",
             "presuppos", "spurious feature", "prompt format", "prompt order", "prompt design",
             "prompt wording", "prompt phrasing", "question order", "question wording",
             "option order", "answer order", "prompt bias", "prompt perturb", "prompt paraphras",
             "prompt templat", "instruction sens", "anchor", "order effect", "primacy", "recency",
             "leading question", "nudge"]
LLM_TITLE = ["language model", "large language", "llm", "gpt", "chatgpt", "transformer",
             "generative ai", "generative artificial", "foundation model", "claude", "gemini",
             "llama", "mistral", "openai", "instruction-tuned"]
MAN_ALL = MAN_TITLE + ["spurious correlation", "causal", "bias"]
REVIEW_RE = re.compile(r"\b(review|survey|overview|meta-analysis|systematic review|scoping)\b", re.I)
NON_PRIMER = {"dataset", "software", "study-registration"}


def hit(text, terms):
    t = (text or "").lower()
    return [w for w in terms if w in t]


def score(r):
    mt = hit(r["judul"], MAN_TITLE)
    lt = hit(r["judul"], LLM_TITLE)
    ma = hit(r["abstrak"], MAN_TITLE)
    la = hit(r["abstrak"], LLM_TITLE)
    s = 3 * (1 if mt else 0) + 3 * (1 if lt else 0) + min(len(ma), 4) + min(len(la), 3)
    return s, mt, lt, ma, la


def main():
    with open(SRC, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    fields = list(rows[0].keys())
    for extra in ["review_terdeteksi", "tipe_non_primer", "skor_relevansi", "prioritas"]:
        if extra not in fields:
            fields.append(extra)

    counts = {}
    for r in rows:
        s, mt, lt, ma, la = score(r)
        rev = "y" if REVIEW_RE.search(r["judul"] or "") else "n"
        nonp = "y" if (r["tipe"] or "").lower() in NON_PRIMER else "n"
        if r["keputusan_awal"] == "eksklusi_awal":
            pri = "D"
        elif rev == "y":
            pri = "D"
        elif nonp == "y":
            pri = "D"
        elif mt and lt:
            pri = "A"
        elif mt:
            pri = "B"
        else:
            pri = "C"
        r["review_terdeteksi"] = rev
        r["tipe_non_primer"] = nonp
        r["skor_relevansi"] = str(s)
        r["prioritas"] = pri
        counts[pri] = counts.get(pri, 0) + 1

    with open(SRC, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";")
        w.writeheader()
        w.writerows(rows)

    short = sorted([r for r in rows if r["prioritas"] == "A"],
                   key=lambda x: (-int(x["skor_relevansi"]), x["record_id"]))
    with open(os.path.join(OUT, "shortlist_prioritasA.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";")
        w.writeheader()
        w.writerows(short)

    md = ["# Shortlist prioritas A (kandidat terkuat) — saran otomatis, perlu verifikasi penilai",
          "",
          f"Jumlah: {len(short)} rekaman (dari 982 unik). Kriteria: judul memuat istilah manipulasi "
          "prompt + istilah LLM, bukan review/survey, bukan dataset/software/registrasi.",
          "Diurutkan menurut skor_relevansi. Teks lengkap kolom ada di `shortlist_prioritasA.csv`.",
          ""]
    for i, r in enumerate(short[:40], 1):
        md.append(f"{i}. **{r['judul']}** ({r['tahun']}, {r['venue'][:40]}, {r['tipe']}) — {r['record_id']}")
    md.append("")
    md.append("> Daftar lengkap (semua prioritas A) ada di `shortlist_prioritasA.csv`.")
    with open(os.path.join(OUT, "shortlist_prioritasA.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")

    lines = [
        "ALUR PENYARINGAN (otomatis; verifikasi manusia belum dilakukan)",
        "Rekaman teridentifikasi: OpenAlex 841 + arXiv 426 = 1267",
        "Duplikat (id/judul sama) dihapus: 285 -> 982 rekaman unik",
        "",
        "Keputusan awal (kata kunci):",
        "  inklusi_awal : 862",
        "  mungkin      : 112",
        "  eksklusi_awal: 8",
        "",
        "Prioritas shortlist (saran untuk verifikasi manual):",
        f"  A (kandidat terkuat) : {counts.get('A', 0)}",
        f"  B (judul manipulasi) : {counts.get('B', 0)}",
        f"  C (abstrak saja)     : {counts.get('C', 0)}",
        f"  D (eksklusi otomatis): {counts.get('D', 0)}  (review/survey, dataset/software, luar cakupan)",
        "",
        "Langkah berikut: penilai memverifikasi shortlist_prioritasA.csv (isi verifikasi_manusia = y/t),",
        "lalu lanjut ke prioritas B/C bila perlu.",
    ]
    with open(os.path.join(OUT, "ringkasan_flow.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print("\n".join(lines))
    print("\nContoh 8 teratas:")
    for r in short[:8]:
        print(f"  [{r['skor_relevansi']}] {r['record_id']} {r['judul'][:90]} ({r['tahun']})")


if __name__ == "__main__":
    main()
