#!/usr/bin/env python3
"""Refresh data/cdi_monthly.csv and data/ipca_monthly.csv from the
Banco Central do Brasil SGS API, then run build.py.

  CDI:  SGS series 4391 (CDI accumulated in the month, % per month)
  IPCA: SGS series 433  (IPCA monthly change, %)

Usage:  python3 update_data.py
Needs internet access; only the Python standard library is used.

Note: the bundled CSVs were compiled from another source and may differ
from SGS by a few hundredths of a point in some months.
"""
import csv, json, pathlib, subprocess, sys, urllib.request
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent
URL = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{code}/dados?formato=json&dataInicial={a}&dataFinal={b}"


def fetch(code):
    out = {}
    today = date.today()
    # Query in 10-year chunks to stay within the API's window limits.
    for y0 in range(2000, today.year + 1, 10):
        a, b = f"01/01/{y0}", f"31/12/{min(y0 + 9, today.year)}"
        req = urllib.request.Request(URL.format(code=code, a=a, b=b), headers={"Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=60) as r:
            for row in json.load(r):
                d, m, y = row["data"].split("/")
                out[f"{y}-{m}"] = float(row["valor"])
    return out


def write(name, series):
    months = sorted(series)
    # Keep the longest run without gaps from 2000-01.
    rows, y, m = [], 2000, 1
    while f"{y}-{m:02d}" in series:
        rows.append((f"{y}-{m:02d}", series[f"{y}-{m:02d}"]))
        m += 1
        if m == 13:
            y, m = y + 1, 1
    if not rows:
        sys.exit(f"{name}: no data from 2000-01")
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["month", "pct"])
        w.writerows((k, f"{v:.2f}") for k, v in rows)
    print(f"{name}: {len(rows)} months, last {rows[-1][0]} (SGS had up to {months[-1]})")


def main():
    write("cdi_monthly.csv", fetch(4391))
    write("ipca_monthly.csv", fetch(433))
    subprocess.run([sys.executable, str(ROOT / "build.py")], check=True)


if __name__ == "__main__":
    main()
