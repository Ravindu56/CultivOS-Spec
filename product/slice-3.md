# Slice 3: market signs

**Status:** Agreed, 2026-12-29 ([decisions](../open-questions.md#decisions-for-the-new-direction)). The technical design and the API contract follow.

Buyers say before the season what they need. A farmer sees this beside suitability and the plans of others, and can link a plan to a buyer. It covers all nine crops with [the same rules](how-it-decides.md#one-rule-for-every-crop). Buyers have their own [workspace](../design/web-portals.md#buyer-workspace) in the app. The logic is in [How it decides](how-it-decides.md#question-3-will-somebody-buy-it).

It replaces the earlier "Prices and weather" slice. Prices alone say too little about the harvest: for tomato, today's price was about 40% off three months later (`C-224`).

## Flow

1. **Set up a buyer:** a super admin checks a company, a farmer organisation or a trader's stall and gives a person the trader or retailer role.
2. **State a need:** the buyer makes a firm request for one season, or a trader gives the usual weekly amount for each month.
3. **Compare crops:** the farmer sees market signs beside suitability, and opens a crop to see who asks for it.
4. **Plan and link:** when sharing a plan, the farmer can link it to one request. Linking is optional and binds nobody.
5. **Follow the need:** the next day, buyer and farmers see how much of the request is covered by plans.

## Rules

### Buyers

- Buyers are set up by a super admin, not by themselves. Collectors, millers, feed makers, shops and farmer organisations that sell for their members can all be buyers.
- They sign in with an SMS code, like farmers ([ADR-020](../adr/ADR-020-buyers-in-phase-1.md)).
- A buyer sees only their own requests. Another buyer's request returns 404.

### Two kinds of need

| | Firm request | Usual amount |
|---|---|---|
| For | Supermarkets, feed makers, sauce makers, millers, and any trader who wants to commit | Traders who buy without an order |
| Holds | Crop, amount, districts, months, quality, price terms | Crop, market, tonnes a week in each month |
| Confirmed | Every 30 days | Once a season |
| Farmers see | The name of the buyer, the amount and how much is covered | The total of the market and the names of its traders, never a single amount |
| Takes linked plans | Yes | No |
| Market sign | Can give a plus | None |

A market total appears when at least three traders gave an amount for that crop and month. With two, each could work out the other's figure. The total and the list of names are renewed only after three new or changed amounts. Otherwise a new name beside a higher total would show what that trader takes.

### Firm requests

- A request has a crop, a season, an amount in tonnes, one or more districts, the delivery months, the quality in plain words, and price terms: a fixed price, the price of the day, or "to be agreed".
- It can be entered up to six months before the season. Until the planting window of the crop opens, the buyer can change it freely. After that the amount can only go up.
- A buyer can withdraw a request but must give a reason. Every linked farmer gets a notice.
- The buyer confirms the request every 30 days. If not, it is paused and gives no sign.
- Farmers see the name of the buyer. A buyer who does not want that cannot use requests.
- An amount above double the usual harvest of the chosen districts must be confirmed.

### Linking a plan

- A farmer can link a plan to one open request for the same crop, season and district. The link can be changed or removed at any time.
- The expected harvest of the plan counts towards the request, using the middle of the usual yield.
- A request takes no new links after plans cover 120% of it.
- The app says: "This tells the buyer how much is planned. It is not a contract, and the buyer does not see who you are."

### What is shown about a request

| Linked plans cover | Shown to farmers and to the buyer |
|---|---|
| Fewer than five farmers | "Few plans so far" |
| Under 50% | "Less than half is covered by plans" |
| 50% to under 90% | "More than half is covered by plans" |
| 90% or more | "Covered by plans" |

These are steps and not figures, so that nobody can work out one farmer's harvest by comparing two days. A small request can be covered by fewer than five farmers. It then closes, which shows that somebody plans enough, but not who.

### By season or by month

- Plans, estimates, usual areas and requests are compared for the same season. For a crop compared by month, now only tomato, they are compared for the same harvest month.
- The usual area of a district is public for a season (`C-240`). For a month, only figures for the whole country were found (`C-241`). Until a district has its own, the minus sign of tomato compares the season and stands beside every month. The screen says "compared for the whole season". The plus sign works by month from the start.
- Monthly figures can come from the Department of Agriculture ([question 55](../open-questions.md#later)), or from officers' estimates of earlier seasons, which hold the planting month from Slice 2 on. The growing time of the crop turns planting months into harvest months.
- In the list, such a crop shows a sign only when all its harvest months have the same one. Otherwise it says "Depends on the month". Its own screen shows every month.
- The rule of five farmers applies to each month. If a hidden month could be worked out from the season total and the other months, one more figure is hidden.
- The period is a setting of the crop, not a part of the code.

### Market signs

- Signs are worked out every night after the [planting totals](slice-1.md#planting-plans-and-totals), for each crop, season and district.
- They use only totals that may be shown. A hidden total gives no sign.
- With fewer than five linked farmers, a request counts as open until it takes no more plans, because its coverage is hidden.
- Signs order crops inside one suitability level, as described in [How it decides](how-it-decides.md#5-the-order). They never remove a crop.
- If market data cannot be read, the recommendation still arrives, in the order of Slice 1, and says that the market part is missing.

### Reference data

- An administrator enters or imports usual areas and yields, price ranges, cost and return, national need and target, import and price rules, and the season outlook.
- Each entry has a source, a date, a district or "country", and a unit.
- The usual area is the average of the same season in the last three years, from one source. The District Statistical Handbooks serve all nine crops and all 25 districts (`C-240`). They need permission before real use ([question 57](../open-questions.md#later)). Sources differ widely: for big onion in Yala 2025 three of them give 1,121 to 2,861 hectares (`C-093`).
- An import compares each yield with the usual one of the country and asks for a check when it is far off. Some handbook tables give kilograms under the heading tonnes (`C-242`).
- CROPIX figures are read-only and carry the name "CROPIX" and their date. They end with Maha 2025/26 (`C-239`) and show the whole country, so they serve as background.
- Prices come from open data up to September 2025 (`S-075`). After that an administrator types in published prices once a month.
- Nothing is collected automatically from a website whose owner has not agreed.

### Prices and other notes

- The price is a range for the harvest months of earlier years, with farm gate or retail named. The screen says "Not a forecast".
- The usual cost and return per acre appear only when a study exists for the crop, season and district.
- Import and price rules are one sentence with a date, such as "A state committee sets the maize price (March 2026)".

### What each person sees

| Information | Farmer | Officer | Buyer |
|---|---|---|---|
| Planting totals and market signs | Yes | Yes | Yes, from the same moment |
| Requests of buyers in the district | Yes, with name | Yes, with name | Own only |
| Usual amounts of traders | Market total and names | Market total and names | Own amount, market total and names |
| Plans of one farmer | Own only | No | No |
| Name or phone number of a farmer | – | No | No. This comes in Slice 4, after the farmer agrees |

## Before real farmers see it

1. **Replay:** work out the signs for at least two past seasons from public figures, and compare them with the prices that followed. Write down how often each sign was right, next to "the same as last year". A sign that is not better stays as information and does not change the order. A first test for tomato points the right way but is weak (`C-238`).
2. **Real figures for each crop:** permission to use the usual areas of the pilot district, prices that may be used, and at least one buyer who has agreed to enter real needs. A crop without them says "Market not known". Traders of tomato at an economic centre are asked first.
3. **Legal advice** on requests, links and price terms.

Until then the slice uses invented buyers and figures, with the test data banner.

## Acceptance tests

| ID | Test |
|---|---|
| S3-1 | A super admin sets up a buyer with an organisation and two districts; the buyer sees only the buyer workspace |
| S3-2 | A farmer in a chosen district sees a new request; a farmer in another district does not |
| S3-3 | A buyer gets 404 for another buyer's request |
| S3-4 | A buyer gets no farmer's name, phone number, field or single plan from any endpoint |
| S3-5 | Four linked farmers show "Few plans so far"; a fifth changes the step after the next night |
| S3-6 | Changing, unlinking or withdrawing a plan changes the coverage after the next night |
| S3-7 | A request covered at 120% refuses a new link and gives no plus. The plan can still be shared |
| S3-8 | After the planting window opens, a smaller amount is refused and a larger one accepted |
| S3-9 | Withdrawing a request needs a reason and gives one notice to each linked farmer |
| S3-10 | A request that was not confirmed for 30 days gives no sign |
| S3-11 | A plus moves a crop to the front of its suitability level, a minus to the end, and both leave it in the middle |
| S3-12 | No sign moves a crop above one that suits better, and none hides a crop |
| S3-13 | The [example](how-it-decides.md#6-example) returns exactly the ranks shown there |
| S3-14 | Without requests and usual areas, the order is the same as in Slice 1 and the app shows "Market not known" |
| S3-15 | With marketplace-service down, the recommendation arrives and names the missing part |
| S3-16 | A higher price last season does not change the order |
| S3-17 | A reference figure without a source or a date is refused. A yield in kilograms instead of tonnes asks for a check |
| S3-18 | Farmer, officer and buyer see the same total for one district and crop on the same day |
| S3-19 | No screen says "avoid", "best" or "guaranteed", in three languages |
| S3-20 | One command replays the signs of past seasons and prints how often each was right |
| S3-21 | Two traders of a market give no total. A third makes it appear, and nobody but its owner sees a single amount |
| S3-22 | A usual amount gives no sign and takes no linked plan |
| S3-23 | Tomato with a minus for July and a plus for September says "Depends on the month" in the list and shows both on its own screen |
| S3-24 | Changing the period of a crop from season to month needs only a setting |
| S3-25 | A trader signs in with an SMS code, sees only the buyer workspace and gets 403 from every officer endpoint |
| S3-26 | After a market total is shown, a fourth trader changes neither the total nor the names. Two more new or changed amounts renew both |
| S3-27 | Without usual areas by month, the minus sign of tomato says "compared for the whole season" |
| S3-28 | A hidden month cannot be worked out from the season total and the other months |

## Demo data

The [demo data](demo-data.md) gains three invented buyers with five requests, four traders with usual amounts at one market, and usual areas for the nine crops, so that every sign appears once.

## Not included

Offers, agreed sales and contact details (Slice 4), payment and verification (Phase 2), price forecasts, transport, storage, credit, and buyers who register themselves.
