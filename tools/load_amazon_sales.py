#!/usr/bin/env python3
"""Load an Amazon Associates "Linked Product" report into the Rundown Sales tab.

Export: Reports -> Download Reports -> Commissions: Linked Product, pick the date range, format XLSX or CSV.
Amazon stamps every row with one date, so pass the range you picked:

  RDN_DEALS_TOKEN=... python3 tools/load_amazon_sales.py <file> --start 2026-11-30 --end 2026-12-06 [--dry-run]

One row per product for that range (Week = the start date). Amazon doesn't report the referring site, so
Source stays blank; Sub ID holds the tracking ID. Rows match on Row Key, so re-loading updates them.
Bounties and Creator Connections earnings are not in this report.
"""
import csv, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_walmart_sales import BASE, TABLE, call  # same Sales table and API helper

SPECIAL = {
    "None": "Links to Amazon pages (no single product)",
    "jeffrossen": "Storefront (amazon.com/shop/jeffrossen)",
    "Other": "Other items bought after a click",
}


def num(v):
    try: return float(str(v).replace("$", "").replace(",", ""))
    except (TypeError, ValueError): return 0.0


def read_rows(path):
    if path.lower().endswith(".csv"):
        with open(path, newline="", encoding="utf-8-sig") as f:
            return list(csv.DictReader(f))
    import openpyxl
    ws = openpyxl.load_workbook(path).worksheets[0]  # not read_only: Amazon's files report no dimensions
    rows = [r for r in ws.iter_rows(values_only=True) if any(c not in (None, "") for c in r)]
    return [dict(zip(rows[0], r)) for r in rows[1:]]


def build(rows, start, end, tracking):
    out = []
    for r in rows:
        asin = str(r.get("ASIN") or "").strip()
        title = " ".join(str(r.get("Product Title") or "").split())
        cat = str(r.get("Category") or "").strip()
        if asin in SPECIAL:
            name, cat = SPECIAL[asin], "Other"
        else:
            name = title if title and title != "-" else f"Amazon item {asin}"
        if not cat or cat == "-": cat = "Other"
        out.append({"Product": name[:200], "Retailer": "Amazon", "SKU": asin, "Category": cat,
                    "Sub ID": tracking, "Week": start,
                    "Items Sold": int(num(r.get("Items Ordered"))),
                    "Sales": round(num(r.get("Ordered Revenue")), 2),
                    "Earned": round(num(r.get("Total Earnings")), 2),
                    "Row Key": f"Amazon|{asin}|{start}..{end}"})
    return sorted(out, key=lambda a: -a["Earned"])


def main():
    a = sys.argv
    path, start, end = a[1], a[a.index("--start") + 1], a[a.index("--end") + 1]
    tracking = a[a.index("--tracking") + 1] if "--tracking" in a else "jeffrossen06-20"
    recs = build(read_rows(path), start, end, tracking)
    print(f"{len(recs)} rows, sales ${sum(r['Sales'] for r in recs):,.2f}, earned ${sum(r['Earned'] for r in recs):,.2f}")
    if "--dry-run" in a:
        for r in recs[:5]: print(r)
        return
    token = os.environ["RDN_DEALS_TOKEN"]
    for i in range(0, len(recs), 50):
        batch = recs[i:i + 50]
        call(token, "create_records", {"base": BASE, "table": TABLE, "records": [{"fields": f} for f in batch],
                                       "upsert_on": ["Row Key"], "idempotency_key": f"amz|{start}|{end}|{i}|{len(batch)}"})
        print(f"  loaded {i + len(batch)}/{len(recs)}")
        time.sleep(0.5)


if __name__ == "__main__":
    main()
