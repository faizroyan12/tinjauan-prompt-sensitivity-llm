"""Pencarian arXiv untuk scoping review (API publik, tanpa kunci).

Dijalankan: python scripts/search_arxiv.py [--max-per-query 100] [--out-dir data/search]
Keluaran  : data/search/arxiv_<tanggal>.csv  (id, judul, tahun, penulis, ringkasan, pdf_url, query_id)
            data/search/log_pencarian.csv    (log, append)
"""
import argparse
import csv
import datetime as dt
import os
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

QUERIES = {
    "q1_prompt_sensitivity": 'all:"prompt sensitivity" AND (all:"language model" OR all:LLM OR all:GPT)',
    "q2_prompt_variation": 'all:"prompt variation" AND (all:"language model" OR all:LLM)',
    "q3_framing_effect": 'all:"framing effect" AND (all:"language model" OR all:LLM OR all:GPT)',
    "q4_sycophancy": 'all:sycophancy AND (all:"language model" OR all:LLM)',
    "q5_presupposition": 'all:presupposition AND (all:"language model" OR all:LLM)',
    "q6_prompt_robustness": 'all:"prompt robustness" AND (all:LLM OR all:"language model")',
}

NS = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
API = "https://export.arxiv.org/api/query"


def search(query, max_results):
    params = {
        "search_query": query,
        "start": "0",
        "max_results": str(max_results),
        "sortBy": "relevance",
        "sortOrder": "descending",
    }
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "scoping-review-script/1.0"})
    with urllib.request.urlopen(req, timeout=90) as r:
        xml = r.read().decode("utf-8", "replace")
    root = ET.fromstring(xml)
    total = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
    out = []
    for e in root.findall("a:entry", NS):
        def t(tag):
            el = e.find(tag, NS)
            return (el.text or "").strip() if el is not None and el.text else ""
        aid = t("a:id")
        out.append({
            "arxiv_id": aid.rsplit("/", 1)[-1],
            "judul": " ".join(t("a:title").split()),
            "tanggal": t("a:published")[:10],
            "tahun": t("a:published")[:4],
            "penulis": "; ".join(a.find("a:name", NS).text for a in e.findall("a:author", NS)[:6]),
            "ringkasan": " ".join(t("a:summary").split()),
            "pdf_url": aid.replace("http://", "https://"),
            "kategori": (e.find("arxiv:primary_category", NS).attrib.get("term") if e.find("arxiv:primary_category", NS) is not None else ""),
        })
    return out, (total.text if total is not None else "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-per-query", type=int, default=100)
    ap.add_argument("--out-dir", default=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "search"))
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)

    today = dt.date.today().strftime("%Y%m%d")
    csv_path = os.path.join(args.out_dir, f"arxiv_{today}.csv")
    log_path = os.path.join(args.out_dir, "log_pencarian.csv")

    rows = []
    log_new = not os.path.exists(log_path)
    with open(log_path, "a", newline="", encoding="utf-8-sig") as lf:
        lw = csv.DictWriter(lf, fieldnames=["tanggal", "database", "query_id", "string", "filter",
                                            "jumlah_hit", "berkas", "catatan"], delimiter=";")
        if log_new:
            lw.writeheader()
        for qid, q in QUERIES.items():
            items, total = search(q, args.max_per_query)
            for it in items:
                it["query_id"] = qid
                rows.append(it)
            lw.writerow({"tanggal": dt.date.today().isoformat(), "database": "arXiv", "query_id": qid,
                         "string": q, "filter": "semua tahun (disaring 2017+ saat screening)",
                         "jumlah_hit": total, "berkas": os.path.basename(csv_path),
                         "catatan": f"diambil {len(items)} teratas"})
            print(f"{qid}: total={total} diambil={len(items)}")
            time.sleep(3.0)  # arXiv polite: 1 request / 3 detik

    with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter=";")
        w.writeheader()
        w.writerows(rows)
    uniq = len({r["arxiv_id"] for r in rows})
    print(f"baris={len(rows)} unik={uniq} -> {csv_path}")


if __name__ == "__main__":
    main()
