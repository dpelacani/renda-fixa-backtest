#!/usr/bin/env python3
"""Build index.html from src/template.html and the files in data/.

Usage:  python3 build.py
Only the Python standard library is needed.
"""
import csv, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent
DATA = ROOT / "data"


def read_series(name):
    rows = list(csv.DictReader(open(DATA / name, newline="")))
    if not rows:
        sys.exit(f"{name} is empty")
    # The dashboard assumes monthly data starting in January 2000, with no gaps.
    y, m = 2000, 1
    out = []
    for r in rows:
        want = f"{y}-{m:02d}"
        if r["month"] != want:
            sys.exit(f"{name}: expected month {want}, found {r['month']} (series must start 2000-01 and have no gaps)")
        out.append(f"{float(r['pct']):.2f}")
        m += 1
        if m == 13:
            y, m = y + 1, 1
    return out


def wrap(vals, per_line=12):
    return "\n".join(" ".join(vals[i:i + per_line]) for i in range(0, len(vals), per_line))


def main():
    cdi = read_series("cdi_monthly.csv")
    ipca = read_series("ipca_monthly.csv")
    n = min(len(cdi), len(ipca))
    if len(cdi) != len(ipca):
        print(f"note: CDI has {len(cdi)} months and IPCA {len(ipca)}; using the first {n} of each")
    cdi, ipca = cdi[:n], ipca[:n]

    focus = json.load(open(DATA / "focus.json"))
    fc = {"sel": focus["sel"], "s": focus["s"], "i": focus["i"]}
    if len(fc["s"]) != 3 or len(fc["i"]) != 3:
        sys.exit("focus.json: 's' and 'i' must each have 3 values")

    html = (ROOT / "src" / "template.html").read_text(encoding="utf-8")
    html = (html.replace("{{CDI_S}}", wrap(cdi))
                .replace("{{IPCA_S}}", wrap(ipca))
                .replace("{{FOCUS}}", json.dumps(fc, separators=(",", ":"))))
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    last = 2000 + (n - 1) // 12, (n - 1) % 12 + 1
    print(f"wrote index.html: {n} months, Jan 2000 to {last[0]}-{last[1]:02d}")


if __name__ == "__main__":
    main()
