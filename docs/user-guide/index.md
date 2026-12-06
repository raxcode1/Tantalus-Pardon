# User guide

## The weekly routine

Using Tantalus-Pardon is a weekly loop. Each step has its own page.

| Step | When | What you do | Page |
|---|---|---|---|
| 1. Record | After every shop | Add the receipt to your price CSV, and note any shelf or flyer prices you saw | [Recording prices](recording-prices.md) |
| 2. Import | Once a week | Import the CSV and confirm any new product mappings | [Recording prices](recording-prices.md#importing-into-the-app), [Stores and products](stores-and-products.md) |
| 3. Plan | Before shopping | Generate the week's plan and **save it** | [Shopping plan](shopping-plan.md) |
| 4. Check | Before shopping | Look at how fresh the prices are and the likely cost range | [Uncertainty](uncertainty.md) |
| 5. Shop | | Use the shopping list, grouped by store | [Shopping plan](shopping-plan.md) |
| 6. Review | Monthly | Your own inflation rate, overpayments, spending by category | [Spending analytics](spending-analytics.md) |

!!! tip "Time yourself"
    During the validation experiment, note how many minutes you spend on steps 1 and 2 each
    week. One of the project's questions is whether data entry takes **20 minutes a week or
    less** (hypothesis H3 in [Hypotheses](../hypotheses.md)).

## Key ideas

Store
:   A shop you buy from. Each store has a **visit cost**, the money-equivalent of travelling
    there and back. This lets the plan judge whether a cheaper price is worth an extra trip.

Canonical product
:   A store-independent product, for example "Milk, semi-skimmed, UHT".

Listing
:   One specific package of a canonical product at one store, for example "Store A, own-brand,
    1 L".

Unit price
:   Price per kg, per litre or per piece. It makes different package sizes, multipacks and
    offers comparable.

Constraint
:   A rule the plan must meet, such as "at least 400 g of fruit and vegetables per person per
    day". The default rules come from WHO guidance for adults.
