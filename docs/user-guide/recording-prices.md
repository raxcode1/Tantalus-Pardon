# Recording prices

Prices are the fuel of every plan. You can start recording them **today**, before the
importer exists: the CSV format below is fixed, and files you write now will import directly
once it is ready.

## What to record

| Source | Where the price comes from | Reliability | `source` value |
|---|---|---|---|
| Receipt | The price you actually paid | Highest, treated as verified | `receipt` |
| Shelf | A price label you saw in the store | High | `shelf` |
| Flyer | A printed or online advertisement, including a price you looked up by hand on the store's website | Medium | `flyer` |
| Crowdsourced | Someone else's report, e.g. Open Prices | Lowest | `crowdsourced` |

**Keep every receipt.** Receipts are the verified prices that the other sources are checked
against.

## The CSV format

One row per price observation, saved as **UTF-8** with commas between fields. Write dates as
`YYYY-MM-DD` and use a decimal **point** in prices (`1.29`, not `1,29`).

[:material-download: Download the empty template](../assets/prices_template.csv){ .md-button }

```csv
date,store,label,canonical_product,package_size,package_unit,pack_count,price,currency,quantity,source,is_promo
2026-12-01,Store A,"Own-brand semi-skimmed milk 1 L",milk_semi_skimmed_uht,1,L,1,0.95,EUR,2,receipt,false
2026-12-01,Store A,"Rolled oats 500 g",oats_rolled,500,g,1,1.29,EUR,1,receipt,false
2026-12-03,Store B,"Canned chickpeas 6x400 g",chickpeas_canned_drained,400,g,6,3.90,EUR,1,shelf,true
```

| Column | Required | What to write |
|---|---|---|
| `date` | Yes | Date of the receipt or of when you saw the price |
| `store` | Yes | Store name. Use the same spelling every time |
| `label` | Yes | Product name as printed on the receipt or label. Put it in quotes if it contains a comma |
| `canonical_product` | No | The product identifier, e.g. `oats_rolled`. Leave it empty if you're unsure: the row goes to a review queue instead of being lost |
| `package_size` | Yes | Size of **one** unit in the pack, e.g. `400` for a can in a 6-pack of 400 g cans |
| `package_unit` | Yes | `g`, `kg`, `ml`, `L` or `piece` |
| `pack_count` | No | Units in a multipack. Default `1`; `6` for a 6-pack |
| `price` | Yes | Price paid (or displayed) for the **whole pack** |
| `currency` | Yes | Currency code, e.g. `EUR`, `USD`. Use one currency throughout |
| `quantity` | Receipts | Number of packs bought |
| `source` | Yes | `receipt`, `shelf`, `flyer` or `crowdsourced` |
| `is_promo` | Yes | `true` if the price was a promotion, otherwise `false` |

### Examples of tricky cases

Multipack (6 cans of 400 g for 3.90)
:   `package_size=400`, `package_unit=g`, `pack_count=6`, `price=3.90`. The unit price works
    out to 3.90 ÷ 2.4 kg = 1.625 per kg.

Two of the same item on one receipt
:   One row with `quantity=2` and `price` set to the price of **one** pack.

Multi-buy offer ("3 for 2")
:   Until the importer adds dedicated support, record the price you effectively paid per pack
    (total paid ÷ packs received), set `quantity` to the number of packs and `is_promo=true`.

Loose produce sold by weight
:   Record the weight you bought as `package_size` with `pack_count=1`, and the amount you
    paid as `price`. For example, 1.25 kg of apples for 2.50: `1.25,kg,1,2.50`.

## Keep your files private

Your receipts reveal where you live and what you buy. Keep your CSV files **outside the
project folder**, or in `data/private/`, which git ignores. Never commit them.

## Importing into the app

!!! note "Planned, Week 1"
    You will import a CSV from the app. Every rejected row is listed in an **import report**
    with its line number and the reason, and nothing is dropped silently. Rows without a
    `canonical_product` go to the mapping review queue (see
    [Stores and products](stores-and-products.md)).
