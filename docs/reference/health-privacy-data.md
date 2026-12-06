# Health, privacy and data

## Health boundary

Tantalus-Pardon is **not** medical or dietetic advice.

- It uses only general, population-level guidance from WHO and FAO/WHO.
- It supports **adult household members only**, because WHO targets for children differ by
  age.
- It doesn't account for allergies, medical conditions, pregnancy, medication or any
  individual requirement.
- Rules apply to the whole planning period, because guidelines describe *habitual* intake.

Consult a qualified health professional for personal dietary decisions.

## Known limitations of the nutrition data

- **Free sugars aren't reported directly** in common nutrition databases. The app
  approximates them as the sugars in products tagged as free-sugar sources (sweets, sweetened
  drinks, juices, honey, syrups and sweetened products). This overestimates sugar for
  sweetened dairy, which errs on the safe side.
- **Fibre values** depend on the laboratory method and differ between databases. Each product
  uses one database consistently.
- **Trans fat isn't modelled**, because database coverage is poor. Its absence from a plan is
  not a health claim.

## Privacy

- All personal data (receipts, household composition, store locations) stays in a local file
  on your computer.
- There is no telemetry and no third-party analytics. Streamlit's usage statistics are switched off.
- The app listens only on your own computer. Your other devices reach it privately through
  Tailscale ([guide](../getting-started/other-devices.md)), and the data never leaves your computer.
- Only store locations are stored. Your own position is never tracked.
- Any public demo uses only fictional data and store names ("Store A").

## Data sources and attribution

| Source | Used for | License |
|---|---|---|
| Your own receipts and observations | Prices | Yours, kept local |
| [USDA FoodData Central](https://fdc.nal.usda.gov/) | Nutrition per 100 g | Public domain (CC0 1.0); credit to USDA |
| [Open Food Facts](https://world.openfoodfacts.org/) | Nutrition and barcodes | Open Database License (ODbL 1.0) |
| [Open Prices](https://prices.openfoodfacts.org/) *(optional)* | Crowdsourced prices | ODbL 1.0 |
| WHO / FAO publications | Nutrition rules | Cited in `config/guidelines.yaml` |

Screens that show Open Food Facts or Open Prices data display "© Open Food Facts
contributors".

The project does **not** collect data automatically from retailer websites (see
[ADR 004](../decisions/004-no-scraping.md)).
