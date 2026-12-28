# Open questions

## Tasks to settle during Slice 1

The specification is complete for Slice 1, but these depend on outside sources or a test.

| # | Task | Before | If it fails |
|---|---|---|---|
| 13 | Prove that WSO2 Identity Server 7.1.0 accepts an SMS code as the only sign-in step (#32) | Building the sign-in screen | Use phone and password |
| 14 | Find and verify rules for the nine crops, starting with the [Department of Agriculture leaflets](https://doa.gov.lk/naicc-publications-agriculture-leaflets) | Building the rule engine | Leave out crops without sources |
| 15 | Check MapTiler's images and terms for drawing fields ([mobile app](architecture/mobile-app.md#map-provider)) | Building the map screen | Try ArcGIS World Imagery |

The [OpenStreetMap tile policy](https://operations.osmfoundation.org/policies/tiles/) does not allow offline downloads from its public server, so offline use in Slice 5 needs another provider.

## Later

| # | Question | Needed for | Suggested answer |
|---|---|---|---|
| 5 | Which SMS provider? | Pilot gate | Compare providers in #32 |
| 10 | Which roles may people choose when they register themselves? | Phase 2 | Farmer and consumer freely; trader, retailer and supplier after approval |
| 11 | How do farmers receive money from the payment provider? | Phase 2 | Check PayHere's payout options first |
| 12 | Where will Sri Lankan crop training data come from? | Phase 3 models | Approach the Department of Agriculture |
| 16 | Where do the real lists of agrarian service areas, tanks and schemes come from, and their boundaries? | Slice 2 | Ask the Department of Agrarian Development; check HDX `cod-ab-lka` for administrative areas |
| 17 | Is there a digital climatic zone map? | Replacing the farmer's own choice | Ask the Natural Resources Management Centre about its [zone map](https://doa.gov.lk/nrmc-downloads/) |
| 22 | Which price and weather sources may be used, and how often do they update? | Slice 3 | Check HARTI for prices and the Department of Meteorology for forecasts |
| 23 | How many kilograms are in a bushel, and what area does a bushel of seed paddy cover? | Using bushels in calculations | Verify officially; it may differ by area |
| 24 | What if two farmers in a home share one phone number? | Pilot gate | One account for now, with all the household's fields |
| 28 | Do buyers use the web portal, the mobile app or both? | Phase 2 | Web portal first; it needs no installation |
| 29 | Who approves rule changes from harvest results? No role exists for an agronomist. | Slice 4 | Add an agronomist permission, not a new role |
| 30 | Can WSO2 change a user name, or should the CultivOS ID be the user name? | #31 | Test in #32; use the CultivOS ID if it cannot |
| 31 | Is `org.cultivos.app` the right application ID? It cannot change after a store release. | First store release | Use a domain the project owns |
| 32 | Can each identity provider use different sign-in steps for the app and the portal, and send a setup link? | Building officer endpoints | Test on Keycloak, then WSO2 |
| 33 | Where does a list of ARPA divisions come from, and do officers estimate by division? | Pilot | Ask in the ARPA survey |
| 25 | Will agrarian offices share crop estimates? | Slice 2 | Ask one office before building the screens |

## Resolved on 2026-12-28

| # | Question | Answer |
|---|---|---|
| 1 | Is email optional? | Yes. Phone is required. [ADR-009](adr/ADR-009-user-identifiers.md) |
| 2 | Which user ID do services store? | The CultivOS user ID, with a separate number for documents. [ADR-009](adr/ADR-009-user-identifiers.md) |
| 3 | What are the milestone dates? | None. Phases have exit criteria. [Roadmap](product/roadmap.md) |
| 4 | What powers the first recommendations? | Rules from published crop guidance, until local data is available. [ai-crop-service](services/ai-crop-service.md) |
| 6 | When must a farmer be verified? | Before selling. [identity-service](services/identity-service.md) |
| 7 | Is there a wallet or escrow? | No. [ADR-010](adr/ADR-010-licensed-payment-provider.md) |
| 8 | Who grants officer and manager roles? | Super admin only, for now. [Authentication](architecture/authentication.md) |
| 9 | Is CROPIX access available? | Not yet. Integration is optional in Phase 3. [Roadmap](product/roadmap.md) |
| 18 | How do farmers sign in? | With an SMS code and no password. [Slice 1](product/slice-1.md) |
| 19 | How is a field's position recorded? | The farmer draws the boundary. [Slice 1](product/slice-1.md) |
| 20 | Are soil values required? | No. The result says when they are missing. [Slice 1](product/slice-1.md) |
| 21 | Which crops come first? | Nine crops, including sesame. [Slice 1](product/slice-1.md) |
| 26 | What makes CultivOS most useful? | Showing the bigger picture of what is being planted. [ADR-012](adr/ADR-012-shared-planting-information.md) |
| 27 | Do officers use the portal or the mobile app? | The web portal, starting in Slice 2 and usable on phones. [Roadmap](product/roadmap.md) |

The implementation plan cites a fuller "Comprehensive Technical & Product Specification". It was not available when these documents were written and should be compared with them when found.
