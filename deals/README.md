# Deals sales data — weekly update

Goal: give the deal-finder and the deals script writers (`dealseek-deal-bible`, `rossen-deals-script`)
a reference built from what actually sold through our Amazon and Walmart affiliate links, for a 55+ audience.

**The Rundown base "Deal Shows" is the system of record** (rundown.cooney.dev, MCP at `/mcp`).
Tables: Shows, Deals, Sponsors, Products, Weekly Sales, What Sells.
Token: `RDN_DEALS_TOKEN` in the environment secrets (read, create, update; no delete; Deal Shows only).
Never write a token into the repo. Wednesday Show has its own read-only token (`RDN_TOKEN`).

## Rundown API notes (learned 12/1/2026)
- Pass the base and tables by **ID** (`bas_…`, `tbl_…`), not by name: names come back 404/403 with table-scoped tokens.
- Filters, sorts and saved views are refused for table-scoped tokens. Pull the whole table (paginate,
  `limit` 100) and filter locally.
- Rate limit is about 20 calls per few seconds; batch writes.
- `update_records` needs the record's current `version`.
- The API can't create tables or fields; schema changes go through the Rundown UI (Claude in Chrome).

## Weekly routine (producer sends exports; Claude updates)

1. **Save raw files untouched** in `deals/raw/YYYY-MM-DD/` (date received) as a backup. Never edit them.
2. **Products:** match each item by Item ID (ASIN / Walmart item number). Create rows for new items;
   update Brand/Category if blank.
3. **Weekly Sales:** one row per product per week. Sales ID = `<Retailer>-<Item ID>-<Week Start YYYYMMDD>`.
   If that Sales ID exists, update it (a re-sent export must never double count); otherwise create it.
4. **Recompute Products totals:** Times Featured, Last Featured, Total Items Ordered, Total Commission,
   Verdict (Repeat / Maybe / Skip). Link Products ↔ Deals where the product was in a show.
5. **What Sells:** add or update findings: categories, brands and price bands that sell vs. only get clicks,
   the discount level where people buy, promo code vs. price drop, season, Amazon vs. Walmart, show position,
   proof lines on top sellers. Set Weeks of Data and Updated. Don't delete outdated findings: set Status = Retired.
6. **Report in chat**: rows created/updated, the 3–5 biggest takeaways, anything that reverses an earlier finding.
7. Commit the raw files with a message like `Deals data: week of 12/1`.

## Rules
- Affiliate data is private business data: Rundown and this repo only; don't send it to other services.
- Never record promo codes (matches the deals skills).
- Wiring What Sells into the deals skills is a skill change: propose it, wait for the producer's approval.
