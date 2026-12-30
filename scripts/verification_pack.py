"""Paket verifikasi manusia: daftar pendek terfokus dari shortlist prioritas A.

Dijalankan: python scripts/verification_pack.py
Masukan  : data/screening/screening_judul_abstrak.csv
Keluaran : data/screening/verifikasi_paket.csv  (daftar pendek + kolom verifikasi_manusia)
           data/screening/verifikasi_paket.md   (daftar mudah dibaca, dengan abstrak singkat)

Kriteria tema inti review: framing effect, prompt sensitivity/variation, presupposition/false
premise, order/format effect, prompt robustness/perturbation. Sycophancy dan bias/fairness
dipisahkan sebagai "sekunder" karena jumlahnya besar dan tumpang tindih.
"""
import csv
import os
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "data", "screening")

INTI = {
    "framing": ["framing", "framed", "gain-loss", "anchoring", "anchor"],
    "prompt sensitivity/variation": ["prompt sens", "prompt vari", "phrasing", "wording", "punctuation"],
    "presupposition/false premise": ["presuppos", "false premise", "premise"],
    "order/format": ["order effect", "prompt order", "option order", "answer order", "question order",
                     "prompt format", "position bias", "prompt template", "prompt design"],
    "prompt robustness/perturbation": ["robust", "perturb", "paraphrase"],
}
SEKUNDER = {
    "sycophancy": ["sycophan", "flatter", "agreement"],
    "bias/fairness": ["bias", "fair", "stereotyp"],
}


def hit(text, terms):
    t = (text or "").lower()
    return [w for w in terms if w in t]


def main():
    rows = list(csv.DictReader(open(os.path.join(OUT, "shortlist_prioritasA.csv"), encoding="utf-8-sig", newline=""), delimiter=";"))
    paket = []
    for r in rows:
        teks = (r["judul"] or "") + " " + (r["abstrak"] or "")
        ti = [k for k, v in INTI.items() if hit(teks, v)]
        ts = [k for k, v in SEKUNDER.items() if hit(teks, v)]
        if ti:
            r = dict(r)
            r["tema_inti"] = "; ".join(ti)
            r["tema_sekunder"] = "; ".join(ts)
            paket.append(r)

    paket.sort(key=lambda x: (-int(x["skor_relevansi"]), x["record_id"]))
    fields = ["record_id", "judul", "tahun", "venue", "tipe", "doi", "penulis", "tema_inti", "tema_sekunder",
              "skor_relevansi", "abstrak", "verifikasi_manusia", "catatan_penilai", "sumber", "id_sumber"]
    with open(os.path.join(OUT, "verifikasi_paket.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";", extrasaction="ignore")
        w.writeheader()
        w.writerows(paket)

    tema = Counter()
    for r in paket:
        for k in r["tema_inti"].split("; "):
            tema[k] += 1
    md = ["# Paket verifikasi manusia — tema inti (saran otomatis)",
          "",
          f"Jumlah: **{len(paket)}** rekaman (dari 339 shortlist prioritas A; 982 unik).",
          "Tema inti: framing, prompt sensitivity/variation, presupposition/false premise, order/format, "
          "prompt robustness/perturbation.",
          "",
          "Cara mengisi: pada `verifikasi_paket.csv`, isi kolom `verifikasi_manusia` dengan "
          "`y` (masuk) / `t` (tidak) / `ragu`, dan `catatan_penilai` bila perlu.",
          "",
          "## Komposisi tema inti", ""]
    for k, v in tema.most_common():
        md.append(f"- {k}: {v}")
    md += ["", "## Daftar", ""]
    for i, r in enumerate(paket, 1):
        md.append(f"### {i}. {r['judul']}")
        md.append(f"*{r['tahun']} · {r['venue'][:60]} · {r['tipe']} · {r['record_id']} · tema: {r['tema_inti']}*")
        md.append("")
        md.append((r["abstrak"] or "").replace("\n", " ")[:420] + ("…" if len(r["abstrak"] or "") > 420 else ""))
        md.append("")
    open(os.path.join(OUT, "verifikasi_paket.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print(f"paket verifikasi: {len(paket)} rekaman -> verifikasi_paket.csv / .md")
    print("tema inti:", dict(tema))
    print("contoh 10 teratas:")
    for r in paket[:10]:
        print("  ", r["record_id"], "|", r["judul"][:95], "|", r["tema_inti"][:50])


if __name__ == "__main__":
    main()
