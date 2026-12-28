# Roadmap

CultivOS is a portfolio project first and a pilot second. Until the pilot gate is passed, it uses test data only. Phases run in order and have no dates.

## Phase 1: Core

Services: identity, field, ai-crop, cultivation.

**[Slice 1](slice-1.md)**, using the Flutter app while online:

1. A farmer registers with a phone number and signs in with an SMS code.
2. The farmer draws a field and can add soil values.
3. The farmer sees recommended crops with the reasons.

Slice 1 is done when these steps work in the app against the development stack, with tokens from WSO2 Identity Server, and every Slice 1 acceptance test passes.

**Slice 2:** cultivation plans, officer instructions and notifications.

**Slice 3:** offline use and synchronisation.

Phase 1 is done when a farmer and an assigned officer can follow one crop from recommendation to harvest.

## Phase 2: Market and maps

Marketplace with provider payments, farmer verification, map layers and the seed catalogue. The React portal for officers and buyers starts here.

Done when a verified farmer's listing can be found, ordered and paid for in the provider's test environment.

## Phase 3: Intelligence

Trained models, reporting and administration. CROPIX integration is optional and depends on access. No other feature may rely on it.

## Pilot gate

All of these must be true before collecting any real farmer data:

- [ ] Personal data design reviewed against the Personal Data Protection Act
- [ ] Farmers can give consent, and export or delete their data
- [ ] Crop advice reviewed by an agronomist
- [ ] SMS provider chosen, with delivery tested on Sri Lankan networks
- [ ] Sinhala and Tamil text reviewed by native speakers
- [ ] Backups restored successfully in a test
- [ ] Security review done, with no serious findings open
- [ ] Default credentials replaced and secrets stored securely
- [ ] A named person handles support and incidents

The gate can be passed after any phase whose features the pilot needs.
