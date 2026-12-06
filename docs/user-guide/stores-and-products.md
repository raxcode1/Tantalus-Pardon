# Stores and products

!!! note "Planned, Week 1"
    This page describes how the feature will work. It will be updated with screenshots and
    exact steps when the feature is released.

## Stores

For each store you will enter a display name, its approximate location and the inputs for
its **visit cost**: what one round trip to that store costs you, in money.

$$
\text{visit cost} = 2 \times \text{distance (km)} \times \text{cost per km} + \text{value of time per hour} \times \text{hours spent}
$$

Set the visit cost to about zero for a store you pass anyway, for example on the way to work.
The plan only adds a store when its savings outweigh its visit cost.

!!! tip "Value of time"
    If you don't want to put a price on your time, set it to `0`. The plan then counts only
    travel costs. Many households find that a realistic value of time changes the plan a lot.

## Products and listings

The same product appears under different names and package sizes in different stores. The
app keeps two levels:

- A **canonical product**: "Rolled oats", base unit kg.
- **Listings**: "Store A, Rolled oats 500 g", "Store B, Oat flakes 1 kg", and so on.

Every listing belongs to exactly one canonical product. When an import contains a label the
app hasn't seen before, it appears in the **mapping review queue**. The app suggests likely
matches, and **you confirm each one**. Nothing is matched automatically without your approval.

## Nutrition data

Each canonical product needs nutrition values per 100 g (energy, protein, fat, saturated fat,
sugars, fibre, sodium). These come from USDA FoodData Central or Open Food Facts, or you can
enter them yourself from the package label.
