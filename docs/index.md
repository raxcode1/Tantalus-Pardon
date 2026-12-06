# Tantalus-Pardon

**Turn scattered grocery prices into a lower-cost, explainable weekly shopping plan that still
meets general public-health dietary guidelines.**

You record the prices you see and pay at nearby stores. Tantalus-Pardon works out which
products to buy, in what quantities and at which stores, so that the week's food costs as
little as possible, including the cost of travelling to each store. It also shows *why* the
plan looks the way it does and how reliable it is.

!!! warning "Health disclaimer"
    Tantalus-Pardon is a budgeting and resource-management tool. It uses *general,
    population-level* dietary guidance, such as that of the World Health Organization (WHO),
    as constraints on cost optimization. It is **not** medical or dietetic advice. It does
    not account for allergies, medical conditions, pregnancy, medication, children's needs or
    any individual requirement. Consult a qualified health professional for personal dietary
    decisions. See [Health, privacy and data](reference/health-privacy-data.md).

!!! info "Project status: validation prototype, under construction"
    This is a 4-week prototype that tests whether the approach saves meaningful money for a
    realistic amount of data entry. Features arrive week by week. The table below always
    shows what you can use today.

## Feature status

| Feature | What it does for you | Status |
|---|---|---|
| Installation and app shell | Install and open the app | :material-check: Available |
| [Phone and other devices](getting-started/other-devices.md) | Open the app from any of your devices, privately, through Tailscale | :material-check: Available |
| [Recording prices](user-guide/recording-prices.md) | Keep your receipts in a CSV file that the importer will read | :material-check: Available (CSV format and template) |
| [Stores and products](user-guide/stores-and-products.md) | Register stores, map store labels to products | Planned, Week 1 |
| [Price import](user-guide/recording-prices.md#importing-into-the-app) | Import CSV files with a report of every rejected row | Planned, Week 1 |
| [Shopping plan](user-guide/shopping-plan.md) | Lowest-cost basket that meets nutrition constraints, grouped by store | Planned, Week 2 |
| [Uncertainty](user-guide/uncertainty.md) | Price freshness, data reliability and the likely range of the plan's cost | Planned, Week 3 |
| [Spending analytics](user-guide/spending-analytics.md) | Your own inflation rate, overpayments, spending by category | Planned, Week 4 |

## Where to start

<div class="grid cards" markdown>

- **New here?** Read [Installation](getting-started/installation.md), then
  [First run](getting-started/first-run.md).
- **On your phone?** See [Use it from your phone and other devices](getting-started/other-devices.md).
- **Want to help the experiment?** Start [recording prices](user-guide/recording-prices.md)
  today. Real receipts are the most valuable input.
- **Developer?** See [Contributing](development/contributing.md) and the full design
  specification in the [README on GitHub](https://github.com/raxcode1/Tantalus-Pardon#readme).

</div>

## How it works, in one picture

```mermaid
flowchart LR
    R["Your receipts and<br/>price notes (CSV)"] --> I["Import and<br/>normalize"]
    N["Nutrition data<br/>(USDA, Open Food Facts)"] --> I
    I --> D[("Local database")]
    D --> P["Optimize the<br/>weekly basket"]
    G["Dietary guidelines<br/>(WHO)"] --> P
    P --> U["Check uncertainty"]
    P --> L["Shopping list<br/>by store"]
    D --> A["Spending analytics"]
```

All your data stays on your own computer. Nothing is sent anywhere unless you choose to use an
online data source.
