# Open questions

## Decisions for the new direction

The [business analysis](reviews/2026-12-29-business-analysis.md) of 29 December 2026 needs these decisions from the project owner. The specs are written with the proposed answer and marked "Proposed" until then.

| # | Question | Proposed answer | Why | Other options |
|---|---|---|---|---|
| 34 | How may the market change a recommendation? | Two signs order the crops that suit a field equally well | A farmer can see why a crop stands where it does | Show the market as information only; or one combined score |
| 35 | May the app say "Buyers still look for it" and "More planted than usual"? | Yes, as facts with a source, and never "avoid" | "520 ha planned" alone does not say whether that is a lot | Numbers only, as [ADR-012](adr/ADR-012-shared-planting-information.md) says today |
| 36 | Which real crop and buyers come first? | Maize, with feed makers and collectors | A year's need is more than twice the Maha harvest (`C-216`), the crop can be stored, and we expect few but large buyers. Against it: a committee sets the price (`C-218`) and Maize Stock exists (`C-231`) | Tomato with traders at the economic centres; green gram; big onion |
| 37 | Where does the first chain end? | At a recorded sale that is paid outside CultivOS, without an identity check of the farmer | It proves the idea without a payment provider | Stop at buyers' requests; or include payment and verification |
| 38 | What do buyers see? | The same totals as farmers, from the same moment. A name and phone number only after the farmer makes an offer | Buyers with better information could push prices down | Contact details as soon as a plan is linked |
| 39 | Who is the pitch for first, and who pays? | The Department of Agrarian Development and farmer organisations. Free for farmers and officers; buyers pay a yearly fee after the pilot | They hold the tanks, the kanna meetings and the trust | Buyers first; donors; a share of each sale; portfolio only |
| 40 | May we use the public CROPIX figures now? | Yes, read-only and as a reference. Ask the Department before the pilot | They fill the screen before many farmers join | Wait for a written agreement |
| 41 | In which order are the next slices built? | 1, 1b, 2, 3, 4, 5 | Real rules are small and ready. The portal and staff sign-in of Slice 2 are needed for buyers | 1b after 2; or 3 before 2, with the portal moved into 3 |
| 42 | Does a kanna decision limit the crops? | Yes, for paddy land under that tank. The decision also records the area for each crop | Its rules bind every farmer there (`C-128`) | Show a note beside the crop only |
| 43 | How do prices get in before a data owner agrees? | An administrator types in published prices with source and date | It works at once, and no website is read automatically | Wait for HARTI or the Central Bank; or use only the open data, which ends in September 2025 |

## Tasks to settle during Slice 1

The specification is complete for Slice 1, but these depend on outside sources or a test.

| # | Task | Before | If it fails |
|---|---|---|---|
| 13 | Prove that WSO2 Identity Server 7.1.0 accepts an SMS code as the only sign-in step (#32) | Building the sign-in screen | Use phone and password |
| 15 | Check MapTiler's images and terms for drawing fields ([mobile app](architecture/mobile-app.md#map-provider)) | Building the map screen | Try ArcGIS World Imagery |

The [OpenStreetMap tile policy](https://operations.osmfoundation.org/policies/tiles/) does not allow offline downloads from its public server, so offline use in Slice 5 needs another provider.

## Later

| # | Question | Needed for | Suggested answer |
|---|---|---|---|
| 5 | Which SMS provider? | Pilot gate | Compare providers in #32 |
| 10 | Which roles may people choose when they register themselves? | Phase 2 | Farmer and consumer freely; trader, retailer and supplier after approval |
| 11 | How do farmers receive money from the payment provider? | Phase 2 | Check PayHere's payout options first |
| 12 | Where will Sri Lankan crop training data come from? | Phase 3 models | From our own harvest records of Slice 4. No data set for all nine crops was found |
| 16 | May we reuse the public lists of service centres and schemes, and who gives us the list of small tanks? | Pilot | Boundaries (`C-179`), 565 service centres (`C-180`) and a register of 387 schemes (`S-066`) are public. The tank survey (`S-067`) is given on request. Ask the Department of Agrarian Development |
| 17 | May we reuse the digital climatic zone map? It exists (`C-086`). | Slice 1b, change 7 | Ask the Natural Resources Management Centre about its [zone map](https://doa.gov.lk/nrmc-downloads/) |
| 22 | Will HARTI or the Central Bank let us use their current prices? Open data covers rice, tomato, dried chilli, cowpea and green gram, and ends in September 2025 (`C-166`, `S-075`). | Pilot of Slice 3 | Write to both. Until then see question 43 |
| 23 | What area does a bushel of seed paddy cover? Official studies count 20.87 kg to a bushel of paddy (`C-174`). | Using bushels in calculations | No official area was found. Ask an ARPA |
| 24 | What if two farmers in a home share one phone number? | Pilot gate | One account for now, with all the household's fields |
| 28 | Do buyers use the web portal, the mobile app or both? | Slice 3 | Web portal first; it needs no installation and works on a phone |
| 29 | Who approves rule changes from harvest results? No role exists for an agronomist. | Slice 4 | Add an agronomist permission, not a new role |
| 30 | Can WSO2 change a user name, or should the CultivOS ID be the user name? | #31 | Test in #32; use the CultivOS ID if it cannot |
| 31 | Is `org.cultivos.app` the right application ID? It cannot change after a store release. | First store release | Use a domain the project owns |
| 32 | Can each identity provider use different sign-in steps for the app and the portal, and send a setup link? | Building officer endpoints | Test on Keycloak, then WSO2 |
| 33 | Where does a list of ARPA divisions come from, and which crops does an ARPA report? No full list was found. | Pilot | Ask in the ARPA survey |
| 25 | Will agrarian offices share crop estimates? | Slice 2 | Ask one office before building the screens |
| 44 | What does an agreed sale in CultivOS mean in law? | Slice 4 | A record, not a contract. Get legal advice before the pilot |
| 45 | Does the app need the short extra seasons between Maha and Yala? | After Slice 1b | Show planting windows first, and add a season only if farmers miss it |
| 46 | Who keeps the reference figures up to date after the launch? | Pilot | One named person, once a month |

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
| 9 | Is CROPIX access available? | Not on 28 December. Public calls were found a day later, see below |
| 18 | How do farmers sign in? | With an SMS code and no password. [Slice 1](product/slice-1.md) |
| 19 | How is a field's position recorded? | The farmer draws the boundary. [Slice 1](product/slice-1.md) |
| 20 | Are soil values required? | No. The result says when they are missing. [Slice 1](product/slice-1.md) |
| 21 | Which crops come first? | Nine crops, including sesame. [Slice 1](product/slice-1.md) |
| 26 | What makes CultivOS most useful? | Showing the bigger picture of what is being planted. [ADR-012](adr/ADR-012-shared-planting-information.md) |
| 27 | Do officers use the portal or the mobile app? | The web portal, starting in Slice 2 and usable on phones. [Roadmap](product/roadmap.md) |

## Answered by the research of 2026-12-29

| # | Question | Answer |
|---|---|---|
| 9 | Is CROPIX access available? | Its catalogue marks 102 calls as public, and they need no key. Exchanging data still needs an agreement. [Roadmap](product/roadmap.md#state-data) |
| 14 | Are there verified rules for the nine crops? | Yes, for land, zone, season and water of all nine. A pH range for chilli and sesame is missing. [Slice 1b](product/slice-1b.md) |

The implementation plan cites a fuller "Comprehensive Technical & Product Specification". It was not available when these documents were written and should be compared with them when found.
