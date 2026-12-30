"""Ringkasan tema, bahasa, dan tahun dari shortlist prioritas A (saran otomatis).

Dijalankan: python scripts/analyze_shortlist.py
Keluaran : data/screening/ringkasan_tema.csv
           data/screening/ringkasan_tema.txt (dibaca manusia)
"""
import csv
import os
import re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "data", "screening")

TEMA = {
    "prompt sensitivity / variation": ["prompt sens", "prompt vari", "phrasing", "wording", "punctuation"],
    "framing effect": ["framing", "framed", "gain-loss", "anchoring", "anchor"],
    "sycophancy": ["sycophan", "agreement", "flatter"],
    "presupposition / false premise": ["presuppos", "false premise", "premise"],
    "prompt robustness / perturbation": ["robust", "perturb", "paraphrase", "adversarial prompt"],
    "order / format effect": ["order", "format", "position", "template"],
    "bias / fairness evaluation": ["bias", "fair", "stereotyp"],
}
ID_HINTS = ["indonesia", "bahasa", "indonesian"]
MULTILINGUAL = ["multilingual", "cross-lingual", "crosslingual", "low-resource", "non-english", "non-english"]


def hits(text, terms):
    t = (text or "").lower()
    return any(w in t for w in terms)


def main():
    rows = list(csv.DictReader(open(os.path.join(OUT, "shortlist_prioritasA.csv"), encoding="utf-8-sig", newline=""), delimiter=";"))
    tema_rows, tahun, bahasa = [], Counter(), Counter()
    for r in rows:
        teks = (r["judul"] or "") + " " + (r["abstrak"] or "")
        tt = [k for k, v in TEMA.items() if hits(teks, v)]
        tema_rows.append({"record_id": r["record_id"], "judul": r["judul"], "tahun": r["tahun"],
                          "tema": "; ".join(tt) if tt else "lain"})
        tahun[r["tahun"]] += 1
        if hits(teks, ID_HINTS):
            bahasa["menyebut Indonesia/bahasa Indonesia"] += 1
        if hits(teks, MULTILINGUAL):
            bahasa["multilingual/low-resource"] += 1

    tema_count = Counter()
    for t in tema_rows:
        for k in t["tema"].split("; "):
            tema_count[k] += 1

    with open(os.path.join(OUT, "ringkasan_tema.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["record_id", "judul", "tahun", "tema"], delimiter=";")
        w.writeheader()
        w.writerows(tema_rows)

    lines = [f"Shortlist prioritas A: {len(rows)} rekaman", "", "Tema (satu rekaman bisa >1 tema):"]
    for k, v in tema_count.most_common():
        lines.append(f"  {k}: {v}")
    lines += ["", "Tahun:"]
    for k in sorted(tahun):
        lines.append(f"  {k}: {tahun[k]}")
    lines += ["", "Bahasa / konteks:"]
    for k, v in bahasa.most_common():
        lines.append(f"  {k}: {v}")
    if not bahasa.get("menyebut Indonesia/bahasa Indonesia"):
        lines.append("  -> TIDAK ADA rekaman yang menyebut Indonesia/bahasa Indonesia pada shortlist ini")
    open(os.path.join(OUT, "ringkasan_tema.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    for r, t in zip(rows, tema_rows):
        if "indonesia" in ((r["judul"] or "") + " " + (r["abstrak"] or "")).lower():
            print("  [indonesia]", r["record_id"], r["judul"][:100])


if __name__ == "__main__":
    main()
