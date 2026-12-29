# ADR-019: Market Signs Beside Suitability

**Status:** Accepted · **Date:** 2026-12-29 · **Amends:** ADR-012

## Context

[ADR-012](ADR-012-shared-planting-information.md) shows numbers only and does not tell farmers to avoid a crop, because everybody could move to the same alternative. The project owner now wants the recommendation to look at the market as well.

Numbers alone are hard to read. "520 hectares planned" does not say whether that is a lot. On the other side, a price or a warning can mislead: for tomato, today's price was about 40% off at harvest (`C-224`), and farmers who copy last season's best-paid crop cause the next surplus (`C-161`).

## Decision

- A recommendation shows two **market signs**, each a fact with its source: a plus when buyers in the district still look for the crop, and a minus when more is planted than usual or more is planned than the country needs.
- Signs order crops only inside the same suitability level. They never lift a crop above one that suits better, and never hide a crop.
- An unknown market changes nothing.
- The price does not change the order. It is shown as a range of earlier years.
- A shortage alone gives no plus, because imports can fill it.
- Signs are worked out again every night, so a plus goes away once plans cover the need.
- The app never says "avoid", "best" or "guaranteed".
- The same rules and screens serve all nine crops. A setting for each crop says whether it is compared by season or by harvest month. At first only tomato is compared by month, because it is planted almost all year and its price moves most within a year (`C-236`, `C-237`).
- The usual weekly amount of a trader is information and gives no sign. It counts the supply of all farmers, while CultivOS knows the plans of only some. A comparison would show a shortage that does not exist.

The rest of ADR-012 stays: totals under five farmers are hidden, and estimates are never added to plans.

## Alternatives

- **Information only:** safest and closest to ADR-012, but the farmer has to combine all figures alone.
- **One score from suitability, market and price:** simple to show, but nobody can explain why a crop has 74 points, the weights would be invented, and a high price could lift a crop that suits the field badly.

## Consequences

- A small [model](../architecture/checks/market_signs.py) with assumed behaviour supports the choice. With 60% of farmers following, a single warning raised the wrongly planted area from 65% to 110% of the need, while signs that change every night lowered it to 28%. With 10% following, the signs changed little, and with 30% they changed nothing when buyers stated far more than those farmers could supply.
- The signs need a usual area for each crop and district, and buyers who state needs. Without them the app shows "Market not known". The District Statistical Handbooks hold the usual area of all nine crops by season (`C-240`), but no public source was found that has it by month; CROPIX gives months only for the whole country (`C-241`). Until then, the minus sign of tomato compares the season.
- A first test with public figures points the right way but is weak: tomato was cheaper two to three months after planting far above usual (`C-238`).
- The public CROPIX figures show what is usual, not what is planted now (`C-239`). Until the Department of Agriculture shares current ones, the minus sign depends on farmers' plans and officers' estimates.
- The limits of 20% and 90% are guesses. A replay of past seasons has to confirm them before real farmers see an order made with signs.
- Principle UX-1 in the design is reworded.
