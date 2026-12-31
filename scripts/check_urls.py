"""Uji cepat ketersediaan teks lengkap (HTTP HEAD/GET ringan) untuk 194 rekaman.

Dijalankan: python scripts/check_urls.py [--limit N]
Keluaran : data/screening/cek_url_194.csv      (record_id, url, http_status, cek_url_ok, tanggal_cek)
           data/screening/ringkasan_teks_lengkap.txt diperbarui dengan ringkasan uji URL
Batas   : default semua URL yang ada (maks 171), jeda 0.3 dtk.
Interpretasi cek_url_ok:
  y = HTTP 200/206/301/302/303/307/308
  cek_manual = 403/405/406/429/204 (proteksi bot / perlu dibuka di browser)
  n = kode lain / error jaringan (perlu dicek manual)
"""
import argparse
import csv
import datetime as dt
import os
import time
import urllib.request
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "data", "screening")
PATH = os.path.join(OUT, "teks_lengkap_194.csv")
CEK = os.path.join(OUT, "cek_url_194.csv")
RINGKAS = os.path.join(OUT, "ringkasan_teks_lengkap.txt")


def head(url):
    last = ""
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method,
                                         headers={"User-Agent": "Mozilla/5.0 (compatible; scoping-review/1.0)"})
            with urllib.request.urlopen(req, timeout=15) as r:
                return r.status
        except Exception as e:
            code = getattr(e, "code", None) or getattr(getattr(e, "response", None), "status", None)
            last = code or str(e)[:60]
    return last


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()
    rows = list(csv.DictReader(open(PATH, encoding="utf-8-sig", newline=""), delimiter=";"))
    out, n = [], 0
    for r in rows:
        url = r.get("pdf_url") or r.get("oa_url")
        if not url:
            continue
        if args.limit and n >= args.limit:
            break
        st = head(url)
        s = str(st)
        ok = "y" if s in ("200", "206", "301", "302", "303", "307", "308") else (
            "cek_manual" if s in ("403", "405", "406", "429", "204") else "n")
        out.append({"record_id": r["record_id"], "url": url, "http_status": s, "cek_url_ok": ok,
                    "tanggal_cek": dt.date.today().isoformat()})
        n += 1
        time.sleep(0.3)
    with open(CEK, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["record_id", "url", "http_status", "cek_url_ok", "tanggal_cek"], delimiter=";")
        w.writeheader()
        w.writerows(out)
    c = Counter(o["cek_url_ok"] for o in out)
    lines = open(RINGKAS, encoding="utf-8").read().rstrip("\n").split("\n")
    lines = [l for l in lines if not l.startswith(("Uji URL", "  http ok", "  cek_manual", "  gagal", "  tanpa URL"))]
    lines += ["Uji URL (HEAD/GET ringan, %s):" % dt.date.today().isoformat(),
              f"  diuji : {len(out)}",
              f"  http ok : {c.get('y', 0)}",
              f"  cek_manual (403/405/429/204) : {c.get('cek_manual', 0)}",
              f"  gagal : {c.get('n', 0)}",
              f"  tanpa URL : {len(rows) - len(out)}"]
    open(RINGKAS, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
