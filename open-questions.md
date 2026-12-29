# Open questions

## Decisions for the new direction

The project owner took these decisions on 29 December 2026, after the [business analysis](reviews/2026-12-29-business-analysis.md).

| # | Question | Decision | Why |
|---|---|---|---|
| 34 | How may the market change a recommendation? | Two signs order the crops that suit a field equally well. [ADR-019](adr/ADR-019-market-signs.md) | A farmer can see why a crop stands where it does |
| 35 | May the app say "Buyers still look for it" and "More planted than usual"? | Yes, as facts with a source, and never "avoid" | "520 ha planned" alone does not say whether that is a lot |
| 36 | Which crops does the market part cover, and which buyers come first? | All nine, with the same rules. Traders who buy tomato at an economic centre are the first to ask | The platform must not depend on one crop. The price of tomato moves most within a year (`C-236`) |
| 37 | Where does the first chain end? | At a recorded sale that is paid outside CultivOS, without an identity check of the farmer | It proves the idea without a payment provider |
| 38 | What do buyers see? | The same totals as farmers, from the same moment. A name and phone number only after the farmer makes an offer | Buyers with better information could push prices down |
| 39 | Who is the pitch for first, and who pays? | The Department of Agrarian Development and farmer organisations. Who pays is decided after the pilot, see question 56 | They hold the tanks, the kanna meetings and the trust |
| 40 | May we use the public CROPIX figures now? | Yes, read-only, with source and date. Ask the Department of Agriculture before the pilot | They fill the screen before many farmers join. For the usual area of a district, see question 57 |
| 41 | In which order are the next slices built? | 1, 1b, 2, 3, 4, 5. [Roadmap](product/roadmap.md) | Real rules are small and ready. Slice 2 builds the workspaces that buyers need as well |
| 42 | Does a kanna decision limit the crops? | Yes, for paddy land under that tank. The decision also records the area for each crop. [Slice 2](product/slice-2.md#additions-2026-12-29) | Its rules bind every farmer there (`C-128`) |
| 43 | How do prices get in before a data owner agrees? | Open data up to September 2025 (`S-075`). After that, an administrator types in published prices each month, with source and date | It works at once, and no website is read automatically |
| 47 | Are crops compared by season or by month? | By harvest month for tomato, by season for the other eight. It is a [setting for each crop](product/how-it-decides.md#one-rule-for-every-crop) | Most tomato is planted over nine months of the year, most big onion within two (`C-237`) |
| 48 | What can a buyer enter? | A firm request, or a usual weekly amount that promises nothing. [Slice 3](product/slice-3.md#two-kinds-of-need) | Most vegetables reach the economic centres without an order (`C-211`) |
| 49 | Who sees a trader's usual amount? | Everyone sees the total of the market and the names of its traders, but no single amount | Traders keep their figures private, and farmers still know whom to ask |
| 50 | Is there one app or several? | One Flutter app for everyone, on Android and in a browser. The React portal is dropped. This also answers question 28. [ADR-021](adr/ADR-021-one-app-for-every-user.md) | The platform must be unified, and one developer keeps one code base |
| 51 | How do buyers sign in? | With an SMS code, like farmers. [ADR-020](adr/ADR-020-buyers-in-phase-1.md) | A harder sign-in could keep traders away |
| 52 | What does "one unified platform" mean? | The same rules for every crop, the same figures for every user, state figures on the same screens, and one app. [Overview](product/overview.md#what-operating-system-means-here) | The project owner asked for it |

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
| 29 | Who approves rule changes from harvest results? No role exists for an agronomist. | Slice 4 | Add an agronomist permission, not a new role |
| 30 | Can WSO2 change a user name, or should the CultivOS ID be the user name? | #31 | Test in #32; use the CultivOS ID if it cannot |
| 31 | Is `org.cultivos.app` the right application ID? It cannot change after a store release. | First store release | Use a domain the project owns |
| 32 | Can each identity provider use different sign-in steps for the two clients of the app, ask for the staff steps even after an SMS sign-in, and send a setup link? | Building officer endpoints | Test on Keycloak, then WSO2 |
| 33 | Where does a list of ARPA divisions come from, and which crops does an ARPA report? No full list was found. | Pilot | Ask in the ARPA survey |
| 25 | Will agrarian offices share crop estimates? | Slice 2 | Ask one office before building the screens |
| 44 | What does an agreed sale in CultivOS mean in law? | Slice 4 | A record, not a contract. Get legal advice before the pilot |
| 45 | Does the app need the short extra seasons between Maha and Yala? | After Slice 1b | Show planting windows first, and add a season only if farmers miss it |
| 46 | Who keeps the reference figures up to date after the launch? | Pilot | One named person, once a month |
| 53 | How long does each crop take from planting to harvest? | Slice 1b, change 8 | Found only for big onion: 85 to 100 days after transplanting. Ask the Department of Agriculture. Until then the farmer chooses the harvest month |
| 54 | Which economic centre and district start the pilot? | Pilot | Dambulla, the largest centre (`S-101`) |
| 55 | Will the Department of Agriculture share the planted areas of the present season, and areas by month for each district? The public figures end with Maha 2025/26 (`C-239`) and give months only for the whole country (`C-241`). | Minus sign with real figures; tomato by month | Ask together with question 40 |
| 56 | Who pays after the pilot? | After the pilot | A yearly fee for buyers; free for farmers and officers |
| 57 | May we use the tables of the District Statistical Handbooks? They give the usual area and yield of all nine crops for every district (`C-240`), but the site reserves all rights (`S-121`). | Market signs with real figures | Ask the Department of Census and Statistics, and name it beside every figure |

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
| 27 | Do officers use the portal or the mobile app? | The one app, on a phone or in a browser. Changed on 2026-12-29 by question 50. [ADR-021](adr/ADR-021-one-app-for-every-user.md) |

## Answered by the research of 2026-12-29

| # | Question | Answer |
|---|---|---|
| 9 | Is CROPIX access available? | Its catalogue marks 102 calls as public, and they need no key. Exchanging data still needs an agreement. [Roadmap](product/roadmap.md#state-data) |
| 14 | Are there verified rules for the nine crops? | Yes, for land, zone, season and water of all nine. A pH range for chilli and sesame is missing. [Slice 1b](product/slice-1b.md) |

The implementation plan cites a fuller "Comprehensive Technical & Product Specification". It was not available when these documents were written and should be compared with them when found.
