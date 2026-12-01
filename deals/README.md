# Sales tracking (Walmart / Amazon affiliate)

Where it lives: Rundown, base **Sales**, table **Sales** (`bas_01M8SA5KVWGEH6SSEYPJMF240Q` / `tbl_01M8SBH3FG9QTVN3MXQCF19T9S`).
One row per product, per week (Monday start), per source. Fields: Product, Retailer, SKU, Category, Source
(YouTube / Facebook / Substack / Website / Direct / Other), Sub ID, Show, Week, Items Sold, Sales, Earned, Row Key.
Views: By Category, By Source.

## Weekly update
1. Producer exports Walmart Creator **Reports → Advanced Action Listing** (Show → Order SKU Info, Referring URL,
   Referral Type; Share → Download Report → CSV/Excel).
2. Save it untouched in `deals/raw/YYYY-MM-DD/`.
3. `RDN_DEALS_TOKEN=… python3 -I tools/load_walmart_sales.py <file> --dry-run`, then without `--dry-run`.
   Rows match on Row Key, so overlapping or re-sent exports update instead of double counting.
4. Check the loaded totals match the export; tell the producer the week's top categories and sources.

Notes: grocery pickup items ("OPD") and items Walmart leaves unnamed are grouped per category.
Most orders show "Pending" until Walmart approves them; re-load later weeks to pick up changes.
Amazon: not set up yet (needs the Associates login; Earnings report by tracking ID).
Tokens live in environment secrets, never in the repo. Rundown API: use IDs, not names; no filter/sort for
table-scoped tokens, so pull the table and filter locally.
