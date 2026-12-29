# Roadmap

CultivOS is a portfolio project first and a pilot second. Until the pilot gate is passed, it uses invented data only. Phases run in order and have no dates.

The project owner agreed to this order on 29 December 2026 ([decisions](../open-questions.md#decisions-for-the-new-direction)).

## Phase 1: From plan to sale

One complete chain on a small scale, with the same rules for all nine crops: a farmer plans, an officer adds the local picture, a buyer states a need, and the harvest is sold. Everyone uses [one app](../adr/ADR-021-one-app-for-every-user.md), on Android or in a browser.

| Slice | Result | Status |
|---|---|---|
| [1. Plan a season](slice-1.md) | A farmer draws a field, sees suitable crops and what others are planting, and shares a plan | Services built with test rules; app and sign-in open |
| [1b. Real crop rules](slice-1b.md) | Advice from official guidance: right combinations, permission notes and planting windows. A plan gets a planting month | Agreed, next |
| [2. Officer tools](slice-2.md) | An ARPA adds crop estimates and kanna decisions, and farmers under that tank get a notice | Agreed |
| [3. Market signs](slice-3.md) | Buyers state needs before the season, and traders their usual amounts. Farmers see them beside suitability and can link a plan | Agreed; technical design open |
| [4. Harvest and sale](#slice-4-harvest-and-sale) | A farmer offers the harvest to a buyer, both record the agreed sale, and results improve the advice | Outline |
| 5. Growing season and offline | Farmers track cultivation tasks and can use the app without a connection | Outline |

Phase 1 is done when one season can be followed from plan to agreed sale and harvest result, with an officer and a buyer taking part.

### Slice 4: Harvest and sale

1. The farmer confirms the expected amount and week of the harvest.
2. The farmer offers it to a buyer: the one linked in the plan, or a trader from the list of a market. Only then does the buyer see the farmer's name and phone number.
3. The buyer accepts or declines before a time that the farmer sets, because some crops spoil quickly. Both see the same record: crop, amount, price terms, place and week.
4. They meet, weigh and pay as they do today. CultivOS handles no money.
5. The farmer records the harvest, the price received and any problems.
6. A buyer's page shows how much of earlier requests was really bought.
7. Results update the usual yields. The [comparison](how-it-decides.md#8-learning) of signs and results is published.

An offer needs no identity check, because buyer and farmer meet. Paid orders in Phase 2 do.

## Phase 2: Market and maps

Paid orders through a licensed provider, farmer verification, listings that any buyer can search, map layers and the seed catalogue. The buyer workspace gains ordering, and suppliers get a workspace.

Done when a verified farmer's listing can be found, ordered and paid for in the provider's test environment.

## Phase 3: Intelligence

Trained models, reporting and administration. Exchanging data with state systems such as CROPIX is optional and depends on an agreement.

## State data

CROPIX offers public figures without a key. CultivOS may import them as reference data from Slice 3, with source and date. No feature may stop working when CROPIX is unavailable, and calls that return registered farmers are never used.

The public CROPIX figures end with Maha 2025/26 (`C-239`), and give months only for the whole country (`C-241`). Current figures need an agreement with the Department of Agriculture. The usual area of a district comes from the District Statistical Handbooks, which cover all nine crops and all 25 districts (`C-240`). Reuse needs the consent of the Department of Census and Statistics.

## Pilot gate

All of these must be true before collecting any real farmer data:

- [ ] Personal data design reviewed against the Personal Data Protection Act
- [ ] Farmers can give consent, and export or delete their data
- [ ] Farmers in at least one dry zone area have tried the app and confirmed that shared plans are useful
- [ ] Crop advice reviewed by an agronomist
- [ ] SMS provider chosen, with delivery tested on Sri Lankan networks
- [ ] Sinhala and Tamil text reviewed by native speakers
- [ ] Backups restored successfully in a test
- [ ] A lost phone, changed number and reissued number each handled correctly in a test
- [ ] App updates and crash reports work as [specified](../architecture/mobile-release.md)
- [ ] Security review done, with no serious findings open
- [ ] Default credentials replaced and secrets stored securely
- [ ] A named person handles support and incidents

If the pilot uses market signs, these must be true as well:

- [ ] At least one buyer has agreed to enter real needs before the season
- [ ] The signs were replayed on two past seasons, and the result is written down
- [ ] The owners of the price and area figures have agreed to their use
- [ ] A lawyer has checked requests, offers and agreed sales

The gate can be passed after any slice whose features the pilot needs.
