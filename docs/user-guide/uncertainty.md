# Uncertainty and data reliability

!!! note "Planned, Week 3"
    This page describes how the feature will work. It will be updated with screenshots and
    exact steps when the feature is released.

Prices change, and the ones you recorded get older. A plan is only as good as its prices, so
the app is honest about how sure it is.

## Price freshness

Every price shows its **age**. Older prices are treated as less certain. A recent receipt is
the most trusted price.

## Data reliability per store

For each store, the app checks how often shelf and flyer prices agree with what you then
paid at the till. The result is shown as a percentage with a range. Until there is enough
evidence, it shows **"insufficient data"** instead of a misleading number.

!!! info "This is not a rating of the store"
    The reliability score measures how well *your recorded data* agrees with *your receipts*.
    It says nothing about how honest a business is.

## Cost range of the plan

The app simulates thousands of possible price outcomes and reports:

- **P10 / P50 / P90**: in 10% of cases the plan costs less than P10, half the time less than
  P50, and 90% of the time less than P90;
- the **chance of going over your budget**, if you set one.

## Comparing plans *(optional feature)*

The app can compare candidate plans, such as "one store only" against "the best combination
of stores", and recommend the one with the smallest worst-case regret: the most you could lose
compared with the plan that would have turned out best in hindsight.

## Stock-up advice *(optional feature)*

For non-perishable products on promotion, the app suggests whether to buy extra now and how
many units, taking shelf life, storage space and the time until the next likely promotion
into account.
