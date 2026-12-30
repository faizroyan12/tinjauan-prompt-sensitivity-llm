"""Pencarian OpenAlex untuk scoping review (tanpa kunci API).

Dijalankan: python scripts/search_openalex.py [--max-per-query 200] [--out-dir data/search]
Keluaran  : data/search/openalex_<tanggal>.json  (hasil mentah per query)
            data/search/openalex_<tanggal>.csv   (ringkasan untuk penyaringan)
            data/search/log_pencarian.csv         (log, append)

Query memakai filter `title_and_abstract.search` agar hasil relevan (bukan fulltext).
"""
import argparse
import csv
import datetime as dt
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

QUERIES = {
    "q1_prompt_sensitivity": '("prompt sensitivity" OR "prompt variation" OR "prompt robustness") AND ("language model" OR "language models" OR LLM OR LLMs OR GPT)',
    "q2_framing_effect": '("framing effect" OR "framing effects" OR "question framing" OR "prompt framing") AND ("language model" OR "language models" OR LLM OR LLMs OR GPT)',
    "q3_sycophancy": 'sycophancy AND ("language model" OR "language models" OR LLM OR LLMs)',
    "q4_presupposition": 'presupposition AND ("language model" OR "language models" OR LLM OR LLMs)',
    "q5_spurious_features": '"spurious features" AND (prompt OR "language model" OR LLM)',
}

BASE = "https://api.openalex.org/works"
MAILTO = "faizroyan12@users.noreply.github.com"  # polite pool
DATE = "from_publication_date:2017-01-01"
SLEEP = 0.6  # detik antar request (hindari 429)


def fetch(query, per_page=200, cursor="*", tries=4):
    flt = DATE + ',title_and_abstract.search:' + query
    params = {"filter": flt, "per-page": str(min(per_page, 200)), "cursor": cursor, "mailto": MAILTO}
    url = BASE + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "scoping-review-script/1.0 (mailto:%s)" % MAILTO})
    last = None
    for k in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.loads(r.read().decode("utf-8"))
        except (urllib.error.HTTPError, json.JSONDecodeError, TimeoutError) as e:
            last = e
            time.sleep(3 * (k + 1))
    raise RuntimeError(f"gagal fetch ({last})")


def short_abstract(inv):
    if not inv:
        return ""
    pos = []
    for w, idxs in inv.items():
        for i in idxs:
            pos.append((i, w))
    pos.sort()
    return " ".join(w for _, w in pos)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-per-query", type=int, default=200)
    ap.add_argument("--out-dir", default=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "search"))
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)

    today = dt.date.today().strftime("%Y%m%d")
    raw_path = os.path.join(args.out_dir, f"openalex_{today}.json")
    csv_path = os.path.join(args.out_dir, f"openalex_{today}.csv")
    log_path = os.path.join(args.out_dir, "log_pencarian.csv")

    raw_all, rows = {}, []
    log_new = not os.path.exists(log_path)
    with open(log_path, "a", newline="", encoding="utf-8-sig") as lf:
        lw = csv.DictWriter(lf, fieldnames=["tanggal", "database", "query_id", "string", "filter",
                                            "jumlah_hit", "berkas", "catatan"], delimiter=";")
        if log_new:
            lw.writeheader()
        for qid, q in QUERIES.items():
            cursor, got, total = "*", 0, None
            try:
                while got < args.max_per_query:
                    data = fetch(q, per_page=min(200, args.max_per_query - got), cursor=cursor)
                    total = data.get("meta", {}).get("count")
                    items = data.get("results", [])
                    raw_all.setdefault(qid, []).extend(items)
                    for w in items:
                        rows.append({
                            "query_id": qid,
                            "openalex_id": w.get("id", ""),
                            "doi": w.get("doi") or "",
                            "judul": w.get("title") or "",
                            "tahun": w.get("publication_year") or "",
                            "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or "",
                            "tipe": w.get("type") or "",
                            "penulis": "; ".join(a["author"]["display_name"] for a in w.get("authorships", [])[:6]),
                            "abstrak": short_abstract(w.get("abstract_inverted_index")),
                            "sitasi": w.get("cited_by_count") or 0,
                        })
                    got += len(items)
                    cursor = data.get("meta", {}).get("next_cursor")
                    if not items or not cursor:
                        break
                    time.sleep(SLEEP)
                lw.writerow({"tanggal": dt.date.today().isoformat(), "database": "OpenAlex", "query_id": qid,
                             "string": q, "filter": DATE, "jumlah_hit": total,
                             "berkas": os.path.basename(raw_path), "catatan": f"diambil {got} teratas"})
                print(f"{qid}: total={total} diambil={got}")
            except Exception as e:
                print(f"{qid}: GAGAL {e}")
                lw.writerow({"tanggal": dt.date.today().isoformat(), "database": "OpenAlex", "query_id": qid,
                             "string": q, "filter": DATE, "jumlah_hit": total,
                             "berkas": os.path.basename(raw_path), "catatan": f"GAGAL: {e}"})
            time.sleep(SLEEP)

    with open(raw_path, "w", encoding="utf-8") as f:
        json.dump(raw_all, f, ensure_ascii=False)
    if rows:
        with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter=";")
            w.writeheader()
            w.writerows(rows)
        uniq = len({r["openalex_id"] for r in rows})
        print(f"baris={len(rows)} unik={uniq} -> {csv_path}")
    print(f"mentah -> {raw_path}")


if __name__ == "__main__":
    main()
