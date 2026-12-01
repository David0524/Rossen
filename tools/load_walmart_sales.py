#!/usr/bin/env python3
"""Load a Walmart Creator "Advanced Action Listing" export into the Rundown Sales tab.

Export: Reports -> Advanced Action Listing, Show -> Order SKU Info + Referring URL + Referral Type,
Share -> Download Report (CSV or .xlsx).

Rows are one per product, per week (Monday start), per source. Grocery pickup items ("OPD") and items
Walmart left unnamed are grouped by category. Re-loading the same week updates rows (matched on Row Key),
so a re-sent export never double counts.

Usage:  RDN_DEALS_TOKEN=... python3 tools/load_walmart_sales.py <export.xlsx|csv> [--dry-run] [--limit N]
"""
import collections, csv, datetime as dt, json, os, sys, time, urllib.request

BASE = "bas_01M8SA5KVWGEH6SSEYPJMF240Q"   # "Sales" base (was Deal Shows)
TABLE = "tbl_01M8SBH3FG9QTVN3MXQCF19T9S"  # "Sales" table
MCP = "https://rundown.cooney.dev/mcp"


def read_rows(path):
    if path.lower().endswith(".csv"):
        with open(path, newline="", encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
        for r in rows:
            r["Action Date"] = dt.datetime.fromisoformat(str(r["Action Date"]).replace("/", "-")[:19])
            for k in ("Quantity", "Sale Amount", "Action Earnings"):
                r[k] = float(str(r[k] or 0).replace("$", "").replace(",", ""))
        return rows
    import openpyxl
    ws = openpyxl.load_workbook(path, read_only=True).worksheets[0]
    it = ws.iter_rows(values_only=True)
    head = next(it)
    return [dict(zip(head, r)) for r in it if r and r[0]]


def source(url):
    u = (url or "").lower()
    if "facebook" in u: return "Facebook"
    if "youtube" in u: return "YouTube"
    if "substack" in u: return "Substack"
    if "rossenreports.com" in u: return "Website"
    if not u.strip(): return "Direct"
    return "Other"


def tidy(s):
    s = " ".join(str(s or "").split())
    return s.title() if s.isupper() else s


def build(rows):
    agg = {}
    for r in rows:
        week = (r["Action Date"] - dt.timedelta(days=r["Action Date"].weekday())).date()
        src = source(r.get("Referring URL"))
        cat = tidy(r.get("Category") or r.get("Category List") or "Uncategorized")
        name = " ".join(str(r.get("Item Name") or "").split())
        sku = str(r.get("SKU") or "").strip()
        if name == "OPD":
            name, sku, cat = "Grocery pickup/delivery items", "OPD", "Grocery"
        elif not name:
            name, sku = f"Unnamed items - {cat}", f"UNNAMED-{cat.upper()}"
        subid = str(r.get("Sub Id 1") or r.get("SharedId") or "").strip()
        key = f"Walmart|{sku}|{week}|{src}"
        a = agg.setdefault(key, {"Product": name[:200], "Retailer": "Walmart", "SKU": sku, "Category": cat,
                                 "Source": src, "Sub ID": set(), "Week": str(week),
                                 "Items Sold": 0.0, "Sales": 0.0, "Earned": 0.0, "Row Key": key})
        a["Items Sold"] += float(r.get("Quantity") or 0)
        a["Sales"] += float(r.get("Sale Amount") or 0)
        a["Earned"] += float(r.get("Action Earnings") or 0)
        if subid: a["Sub ID"].add(subid)
    out = []
    for a in agg.values():
        a["Sub ID"] = ", ".join(sorted(a["Sub ID"]))
        a["Items Sold"] = int(round(a["Items Sold"]))
        a["Sales"], a["Earned"] = round(a["Sales"], 2), round(a["Earned"], 2)
        out.append(a)
    return sorted(out, key=lambda a: (a["Week"], -a["Earned"]))


def call(token, name, args):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                       "params": {"name": name, "arguments": args}}).encode()
    req = urllib.request.Request(MCP, body, {"Authorization": f"Bearer {token}",
                                             "Content-Type": "application/json",
                                             "Accept": "application/json, text/event-stream",
                                             "User-Agent": "rossen-sales-loader/1.0"})
    with urllib.request.urlopen(req, timeout=120) as resp:
        d = json.load(resp)
    res = d.get("result", {})
    txt = res.get("content", [{}])[0].get("text", "")
    if res.get("isError") or '"error"' in txt[:20]:
        raise RuntimeError(txt[:600])
    return json.loads(txt)


def main():
    path = sys.argv[1]
    dry = "--dry-run" in sys.argv
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
    recs = build(read_rows(path))
    if limit: recs = recs[:limit]
    tot = collections.Counter()
    for a in recs:
        tot["sales"] += a["Sales"]; tot["earned"] += a["Earned"]
    print(f"{len(recs)} rows, sales ${tot['sales']:,.2f}, earned ${tot['earned']:,.2f}")
    if dry:
        for a in recs[:5]: print(a)
        return
    token = os.environ["RDN_DEALS_TOKEN"]
    done = 0
    for i in range(0, len(recs), 50):
        batch = recs[i:i + 50]
        args = {"base": BASE, "table": TABLE, "records": [{"fields": f} for f in batch],
                "upsert_on": ["Row Key"], "idempotency_key": f"{batch[0]['Row Key']}|{len(batch)}|{i}"}
        for attempt in range(4):
            try:
                call(token, "create_records", args); break
            except RuntimeError as e:
                if "rate" in str(e).lower() and attempt < 3: time.sleep(5 * (attempt + 1)); continue
                raise
        done += len(batch)
        print(f"  loaded {done}/{len(recs)}")
        time.sleep(0.5)


if __name__ == "__main__":
    main()
