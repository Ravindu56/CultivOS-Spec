# Business analysis, 2026-12-29

> The project owner answered the open questions on 29 December 2026. [Decisions](#decisions) lists where the answer differs from the proposal. The specs follow the answers.

## Conclusion

CultivOS should coordinate the time before planting, and follow the crop to the sale. That is the gap we found between state systems, which set targets and count what is already planted, and market apps, which trade the harvest. The product keeps its base: shared plans, officers and clear privacy rules. New are buyers who state their needs early, market signs in the recommendation, and one record from plan to sale. The marketplace with payment stays in Phase 2.

The analysis used the finished research (114 sources, 235 claims), the specs, the code and two older planning pages. No farmer, officer or buyer was asked for it.

## The request

The project owner asked for four things: a pitch that says which specific problem CultivOS covers beside state and company services; a clear explanation of how it analyses data, including data from the ground; a recommendation that also looks at the market; and a product that works as an operating system for the supply chain. Everything below is our proposal for that.

## The problem and its causes

**Problem:** farmers plant without knowing what others plant or what buyers need. Some crops flood the market while others run short, and the farmer carries the loss.

| Cause | Evidence | Can CultivOS change it? |
|---|---|---|
| Nobody adds up plans before planting | Farmers judge by talking with neighbours (`C-014`, `C-021`). The state forecast starts with planted areas (`C-235`) | Yes, with shared plans and kanna decisions |
| Needs of buyers do not reach farmers | `C-203`, `C-209`, `C-211`. Supermarkets tell their own farmers (`C-212`) | Yes, if buyers take part |
| Farmers copy last season's best-paid crop | `C-161` | Partly, by showing plans and needs beside it |
| Targets above the need | The paddy target for 2026 is 36% above it (`C-214`) | Only by showing it |
| Imports, levies and price rules | `C-218`, `C-219`, `C-221` | No, only by showing them |
| Weather | `C-164` | No |

## Who is involved

| Group | Wants | Worries | What they get |
|---|---|---|---|
| Farmer | A crop that grows and sells | Data misuse, risky advice (`C-169`), another app | Three answers on one screen, and no plan shown to others |
| Farmer organisation | Better prices, orderly kanna meetings | Extra work | Totals for its tank, and a way to sell together |
| ARPA | Fewer visits and forms | Double entry in state systems | One form for the kanna decision; the message reaches everyone |
| Agriculture Instructor | Advice that is followed | Wrong rules under the state's name | Rules with sources, open for correction |
| Buyer | Reliable supply | Farmers who sell elsewhere (`C-227`) | A view of planned supply before the season |
| Collector | To keep the trade | To be cut out | A place as a buyer |
| State | Early figures, fewer repeated systems (`C-121`) | A rival register | Totals to share, and no second register |

Wants and worries without a claim ID are our assumptions.

## Today and with CultivOS

| Step | Today | With CultivOS |
|---|---|---|
| Choose | Experience, neighbours, last season's price | Suitability, totals and market signs, then the farmer's choice |
| Agree | Kanna meeting, printed form, some absent | The same meeting; its decision reaches everyone |
| Announce a need | A supermarket or company tells its own farmers | Any checked buyer states a need for a district |
| Estimate | Officers estimate after planting | Plans before planting, estimates during the season, both labelled |
| Sell | To whoever comes, or to the economic centre without an order | An offer to a buyer who asked, or the old way |
| Learn | Memory | Harvest, price and problems of each field |

## Options

| | A. Better advice | B. Coordinate from plan to sale | C. Marketplace first |
|---|---|---|---|
| Idea | Add prices and weather to the crop advice | Join plans, kanna decisions and buyers' needs, end at the agreed sale | Listings, payment and delivery as the core |
| Solves the problem | Partly; buyers stay outside | Yes, if both sides take part | Late; planting is over |
| Beside other services | Many exist | Not found elsewhere | Several exist, and growers in one study saw little reason to change (`C-233`) |
| Work for one developer | Small | Medium: one service earlier, two new slices | Large: payment, verification, disputes |
| Main risk | One more advice app | Too few buyers or farmers | Money, trust and transport |

**Proposed: B.** It keeps everything that is built, and A is part of it. C stays possible in Phase 2 on the same record.

## Decisions

The project owner chose B. Most [answers](../open-questions.md#decisions-for-the-new-direction) follow the proposal. These differ or are new:

| Topic | Proposed | Decided |
|---|---|---|
| Crops of the market part | Maize first | All nine, with the same rules. Traders of tomato are the first buyers to ask |
| Period | Season | Harvest month for tomato, season for the others |
| What a buyer enters | A firm request | Also a usual weekly amount, for traders who never order ahead |
| Clients | An app for farmers and a web portal for the others | One app for everyone |
| Sign-in of buyers | Password and authenticator code | SMS code |
| Who pays | Buyers, a yearly fee after the pilot | Decided after the pilot |

## What changes

| Before | After | Where |
|---|---|---|
| "The bigger picture for farmers" | An operating system for the farm supply chain, with a clear border | [Overview](../product/overview.md), [Positioning](../product/positioning.md) |
| The logic is spread over slice documents | One document from data to decision | [How it decides](../product/how-it-decides.md) |
| Numbers without a reading (ADR-012) | Two market signs that order equally suitable crops | [ADR-019](../adr/ADR-019-market-signs.md) |
| Slice 3: prices and weather | Slice 3: buyers' needs and market signs; prices and weather as notes | [Slice 3](../product/slice-3.md) |
| Slice 4: harvest and learning | Slice 4: harvest and sale | [Roadmap](../product/roadmap.md#slice-4-harvest-and-sale) |
| An app for farmers and a React portal for the others | One Flutter app with a workspace for each user | [ADR-021](../adr/ADR-021-one-app-for-every-user.md) |
| Invented rules until sources exist | Slice 1b with official guidance for nine crops | [Slice 1b](../product/slice-1b.md) |
| Kanna decision: dates and crops | Also area and variety age, and it limits the crops | [Slice 2](../product/slice-2.md#additions-2026-12-29) |
| Buyers and marketplace-service in Phase 2 | The market module and invited buyers in Slice 3 | [ADR-020](../adr/ADR-020-buyers-in-phase-1.md) |

Unchanged: five services and their technology, the privacy rules, no customer money, invented data until the pilot gate.

## From need to requirement

| Need | Requirements | Tests |
|---|---|---|
| Know what may be grown here | AIC-13 to AIC-16, FLD-14 to FLD-16 | S1B-1 to S1B-10, S2-23 |
| See the right month, not only the season | AIC-19, CUL-15 | S1B-11, S1B-12, S2-25, S3-23, S3-24 |
| Know what others plant | CUL-1, CUL-7, CUL-8, CUL-11 | S1-13 to S1-15, S1-22, S2-21, S2-22 |
| Know what buyers need | MKT-6, MKT-13, IDN-13, PRF-6 | S3-1 to S3-4, S3-8 to S3-10, S3-21, S3-22, S3-25 |
| Get one clear answer with reasons | AIC-17, AIC-18, MKT-8 | S3-11 to S3-16, S3-19 |
| Trust the figures | MKT-7, MKT-10 | S3-17, S3-20 |
| Be treated fairly beside buyers | MKT-9, CUL-12 | S3-3 to S3-7, S3-18 |
| Sell to somebody known | CUL-13, CUL-14, MKT-11, MKT-12 | With Slice 4 |
| Do better next season | CUL-10, AIC-12 | With Slice 4 |

## How to tell that it works

Measure from the first pilot season. Targets are set with the pilot partners.

| Question | Measure |
|---|---|
| Is there enough data? | Share of the farmers under a tank who share a plan; coverage of the usual area |
| Does it change decisions? | Share of farmers who change the crop or its area after they see the totals and signs |
| Do buyers take part? | Tonnes asked before the season; share of requests that are confirmed every month |
| Does the chain hold? | Share of linked plans that end in a sale to that buyer |
| Do farmers gain? | Price received, beside the average of the district in the same week |
| Are the signs right? | Share of correct signs, beside "the same as last year" |
| Does it do harm? | Share of new plans that go to one crop; complaints |

## Risks

| Risk | Answer |
|---|---|
| Few farmers join, so totals say little | Start with one tank and its farmer organisation. Show coverage. Use state figures as a reference |
| Farmers and buyers join in different places | Choose the pilot district together with the first buyer. The model shows no gain when needs and farmers do not match |
| No buyer enters a need | Find one buyer before building for real use. Plans and kanna decisions are useful without buyers |
| Buyers use the totals to lower prices | Same figures at the same time for everyone; price terms are visible to farmers |
| A buyer asks and then does not buy | The amount cannot fall after planting starts; the page shows what was really bought |
| Everybody follows the same sign | Signs change every night, and requests close when covered |
| The state builds the same for service centres | Talk to the Department early, use the national codes, offer the data |
| Wrong reference areas | One source for each series, always named; replay before use |
| State figures for the present season are not public (`C-239`), nor areas by month for a district (`C-241`) | Use the handbooks for the usual area (`C-240`). Ask the Department of Agriculture for the rest |
| One app has to serve a weak phone and an office computer | Test the officer screens in a browser early; load each workspace separately |
| Scope grows | A feature must create, move or read the season record or a buyer request |

## Assumptions to test

1. Farmers share plans in return for totals (`C-023`, one interview).
2. Buyers know their need three to six months ahead and will say so. No source was found.
3. An ARPA can record the area for each crop after a kanna meeting.
4. Farmers read "Buyers still look for it" as a fact and not as a promise.

The survey forms in the knowledge repository cover 1 and 3 in part. There is no form for buyers yet. Five short talks with a feed maker, a collector, a miller, a supermarket buyer and a trader at an economic centre would test 2.

## Limits

- Most claims have one source. The most detailed study of farm trade is from 2013.
- The market signs were not replayed on past seasons. A first test with 28 months of prices points the right way for tomato but is weak (`C-238`). Maize, groundnut, big onion and sesame have no open prices at all.
- The model behind ADR-019 uses assumed behaviour.
- Two older planning pages outside this repository still describe 12 services. They were not changed.
