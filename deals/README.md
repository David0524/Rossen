# Deals sales data — weekly update

Goal: give the deal-finder and the deals script writers (`dealseek-deal-bible`, `rossen-deals-script`)
a reference built from what actually sold through our Amazon and Walmart affiliate links, for a 55+ audience.

## Weekly routine (producer sends exports; Claude updates)

1. **Save raw files untouched** in `deals/raw/YYYY-MM-DD/` (date received). Never edit or overwrite them.
2. **Merge into `deals/sales.csv`**: one row per product per period, columns
   `source, period_start, period_end, show_date, asin_or_item_id, product, brand, category,
   price, clicks, items_ordered, revenue, commission, returns`.
   Dedupe on source + item + period, so a re-sent export never double counts.
3. **Rebuild `deals/past_products.csv`**: every product we've featured, with total items ordered,
   commission, times featured, last show date and a verdict (repeat / maybe / skip).
4. **Refresh `deals/WHAT_SELLS.md`**: keep it to a few pages. Categories, brands and price bands
   that sell vs. only get clicks, the discount level where people start buying, promo code vs. price drop,
   seasonal patterns, Amazon vs. Walmart, what the top sellers' proof lines have in common.
   Note what changed this week at the top, and how many weeks of data it rests on.
5. **Tell the producer in chat**: what changed, the 3–5 biggest takeaways, anything that contradicts
   last week's reference.
6. Commit everything with a message like `Deals data: week of 12/1`.

## Rules
- Affiliate data is private business data: keep it in this repo; don't send it to outside services.
- Don't put promo codes anywhere, in data or reference (matches the deals skills).
- Wiring this into the deals skills is a skill change: propose it, and wait for the producer's approval.
- Once the Deal Shows base in Rundown has a token that covers it, it can be imported there too;
  `RDN_TOKEN` in the environment secrets, never in the repo.
