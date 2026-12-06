# Shopping plan

!!! note "Planned, Week 2"
    This page describes how the feature will work. It will be updated with screenshots and
    exact steps when the feature is released.

## What the plan gives you

For the chosen period (7 days by default) and your household, the app finds the **lowest
total cost** (products plus store visits) that meets the nutrition rules. You get:

- a **shopping list grouped by store**, with the number of packages of each item;
- the **product cost**, the **visit cost** and the total;
- a **nutrition summary** comparing the basket with each rule;
- the **rules that drive the cost**, and roughly how much it would save to relax each one.

## Settings you control

| Setting | Default | Meaning |
|---|---|---|
| Household members | — | Adults only, each with a daily energy target (fallback 2,000 kcal) |
| Horizon | 7 days | How many days the plan covers |
| Maximum stores | — | The most stores you are willing to visit |
| Budget | none | Optional spending cap |

## The default nutrition rules

Applied to the whole period rather than to each day, because guidelines describe habitual
intake.

| Rule | Default |
|---|---|
| Energy | Your household's target, ±10% |
| Free sugars | Under 10% of energy |
| Salt | Under 5 g per person per day |
| Fruit and vegetables | At least 400 g per person per day (potatoes and other starchy roots don't count) |
| Fibre | At least 25 g per person per day |
| Total fat | At most 30% of energy |
| Saturated fat | Under 10% of energy |
| Protein | 10–15% of energy |
| Variety | No single product supplies more than 25% of energy |

See [Health, privacy and data](../reference/health-privacy-data.md) for the sources and the
known limitations.

## When no plan is possible

If the rules can't all be met with the products you have recorded, the app says **which
rules can't be met** instead of failing silently. Usually the fix is to record prices for a
few more products, such as more vegetables or high-fibre foods.

## Save the plan before shopping

During the validation experiment, **save every plan before you shop**. The experiment
compares saved plans with what you actually bought.
