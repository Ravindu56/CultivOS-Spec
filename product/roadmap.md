# Roadmap

CultivOS is a portfolio project first and a pilot second. Until the pilot gate is passed, it uses invented data only. Phases run in order and have no dates.

## Phase 1: Season planning

Services: identity, field, ai-crop, cultivation. Farmers use the Flutter app. Officers use the web portal from Slice 2.

| Slice | Result |
|---|---|
| [1. Plan a season](slice-1.md) | A farmer draws a field, sees suitable crops and what others are planting, and shares a plan |
| [2. Officer tools](slice-2.md) | The web portal starts with its officer workspace. An ARPA adds crop estimates and kanna decisions, and farmers under that tank get a notice |
| 3. Prices and weather | Farmers see market prices and seasonal weather risk for each crop |
| 4. Harvest and learning | Farmers record harvest, price and problems, and reviewed results improve the advice |
| 5. Growing season and offline | Farmers track cultivation tasks and can use the app without a connection |

Slice 3 starts only when usable data sources are confirmed.

Phase 1 is done when one season can be followed from plan to harvest result, with an officer taking part.

## Phase 2: Market and maps

Marketplace with provider payments, farmer verification, map layers and the seed catalogue. The web portal gains workspaces for buyers and suppliers, and officer verification.

Done when a verified farmer's listing can be found, ordered and paid for in the provider's test environment.

## Phase 3: Intelligence

Trained models, reporting and administration. CROPIX integration is optional and depends on access. No other feature may rely on it.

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

The gate can be passed after any slice whose features the pilot needs.
