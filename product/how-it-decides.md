# How CultivOS decides

How data from the field and the market becomes a list of crops with reasons. The rules for suitability are in [Slice 1](slice-1.md#recommendations) and [Slice 1b](slice-1b.md). The market part is [Slice 3](slice-3.md) and decided in [ADR-019](../adr/ADR-019-market-signs.md).

CultivOS follows written rules. It does not use a trained model, so every result can be explained and repeated.

```mermaid
flowchart LR
  G[Ground data] --> C[Checks]
  R[Reference data] --> C
  B[Buyers' requests] --> C
  C --> F[Figures for each area]
  F --> Q1[1 May it be grown here?]
  Q1 --> Q2[2 How well does it suit?]
  Q2 --> Q3[3 Will somebody buy it?]
  Q3 --> Q4[4 What can go wrong?]
  Q4 --> L[Crops in order, with reasons]
  L --> D[The farmer decides and shares a plan]
  D --> G
```

## 1. The data

**Ground data** comes from people in the field. It is the part that other systems do not have.

| Data | From | When | Slice |
|---|---|---|---|
| Field boundary, land, drainage, water in each season | Farmer | Once, then on change | 1 and 1b |
| Soil test | Farmer | When there is one | 1 |
| Crops of past seasons | Farmer | Once, then each season | 1 |
| Planting plan; planting and harvest month | Farmer | Before the season | 1; months from 1b |
| Kanna decision, with the area for each crop | ARPA | After the meeting | 2 |
| Crop estimate for a division | ARPA | During the season | 2 |
| Firm request: crop, amount, districts, months, quality | Buyer | Before the season | 3 |
| Usual weekly amount for each month | Trader | Once a season | 3 |
| Harvest, price received, problems | Farmer | After the harvest | 4 |

**Reference data** comes from published sources. An administrator enters or imports it, always with its source and date.

| Data | Possible source | Used for |
|---|---|---|
| Crop rules | Department of Agriculture, through the knowledge repository | Questions 1 and 2 |
| Usual area and yield by district and season | District Statistical Handbooks, all nine crops (`C-240`) | Coverage, expected harvest, question 3 |
| Usual area by month, for the whole country only | CROPIX public figures (`C-241`) | Background for crops compared by month |
| National need and target | Crop Production Programme; printed for paddy only so far (`C-214`) | Question 3 |
| Usual price range for each month | Open data up to September 2025 (`S-075`), then published prices typed in each month | Information only |
| Usual cost and return | Cost studies | Information only |
| Import and price rules | Gazettes, Cabinet decisions | Information only |
| Season outlook | Department of Meteorology | Question 4 |

These figures show what is usual, not what is planted now. The public CROPIX figures end with Maha 2025/26 (`C-239`), the handbooks read so far with Yala 2024.

## 2. The checks

| Check | Rule |
|---|---|
| Possible | A plan fits the field. A figure far from the usual one, more than double or less than half, has to be confirmed by the person who enters it |
| Fresh | An estimate is marked old after 30 days. A buyer confirms a request every 30 days, or it is paused |
| Counted once | Farmers are counted, not fields. Plans, estimates and official areas are never added together, because the same land can be in all of them |
| Private | A figure from fewer than five farmers is hidden, also when it could be worked out from others |
| Honest | Each figure keeps its source and date. Without both it cannot be saved |

## 3. The figures

| Figure | How it is worked out |
|---|---|
| Planned area | Sum of shared plans for a tank, agrarian area, district and country |
| Usual area | Average of the same season, or the same months, in the last three years, from one source |
| Coverage | Planned area of a district divided by its usual area. It says how much of the picture the plans show |
| Expected harvest | Planned area times the lowest and the highest usual yield of the last three years. Always a range |
| Covered need | Expected harvest of the plans that farmers linked to a buyer's request, divided by the amount asked. Shown in steps, not as a figure |
| Market total | Sum of the usual weekly amounts of the traders at one market. Shown from three traders on, and renewed only after three new or changed amounts |

The state forecast uses the same idea, area times average yield (`C-235`), but starts after planting.

### One rule for every crop

All nine crops use the same data, figures, questions and screens. They differ only in settings:

| Setting | What it does | Today |
|---|---|---|
| Period | Compares plans and needs by season or by harvest month | Month for tomato, season for the other eight |
| Growing time | Leads from the planting month to the harvest month | Missing for most crops ([question 53](../open-questions.md#later)); the farmer chooses the month |
| Usual yield | Turns hectares into tonnes | By district and season, from one source |

A crop is compared by month when it spoils and is planted through most of the year. Tomato needs nine months of the year to reach 80% of its planting, and its dearest month costs almost five times the cheapest (`C-236`, `C-237`). Big onion needs two months and maize three, so a season says enough for them.

The usual area of a district is public for a season (`C-240`). For a month, only figures for the whole country were found (`C-241`). Until a district has its own, the minus sign of tomato compares the season, and the screen says so. The plus sign works by month from the start, because requests and plans hold the harvest month.

Another crop needs verified growing facts and these settings. It needs no new screen.

## 4. The four questions

### Question 1: may it be grown here?

A crop leaves the list when the guidance does not give this combination of land, zone, season and water, or when the kanna meeting agreed on other crops for this paddy land. The app shows such a crop under "Not possible here", with the reason.

Some crops stay but need a step first. Growing another crop on paddy land needs written permission (`C-132`), so the app says whom to ask.

### Question 2: how well does it suit?

High, medium or low, from soil pH and rotation. A missing pH limits the rating to medium. Everything that is missing is named.

### Question 3: will somebody buy it?

Two market signs, each a fact with its source:

| Sign | Shown as | When |
|---|---|---|
| Plus | "Buyers still look for it" | A buyer who collects in this district made a firm request for the crop, and linked plans cover less than 90% of the amount |
| Minus | "More planted than usual" | One of these is more than 20% above the usual area of the district: the farmers' plans, the officers' estimate or the official area |
| Minus | "More planned than the country needs" | The state prints a national need, and its own target or forecast is more than 20% above it |
| Mixed | "Depends on the month" | The crop is compared by month, and its harvest months have different signs. The crop screen shows each month |
| None | "No market sign" | The data is there, and nothing above applies |
| None | "Market not known" | There is no request and no usual area to compare with |

A shortage alone is not a plus. Imports fill it, and the levy can change (`C-219`, `C-220`, `C-221`). Only a buyer who asks counts.

The usual amount of a trader gives no sign either. It counts the supply of all farmers, while CultivOS knows the plans of only some, so the comparison would always show a shortage. The farmer sees the market total and the names of the traders as information.

The 90% and 20% are starting values. A first test points the right way but is weak: tomato was cheaper two to three months after planting far above usual (`C-238`). The [replay](slice-3.md#before-real-farmers-see-it) checks them for each crop.

### Question 4: what can go wrong?

Notes, without a rating: the water dates of the kanna decision, the season outlook, and pests once verified rules exist. They do not change the order.

## 5. The order

1. Crops are grouped by suitability. High comes first.
2. Inside a group, a crop with a plus comes first and a crop with a minus comes last. A crop with both, with no sign, or with a sign that depends on the month stays in the middle.
3. Crops with the same place share a rank and are listed in a fixed order.

The market never lifts a crop above one that suits the field better. It never hides a crop.

**Price does not change the order.** For tomato, neither the price at planting nor last year's price shows the price at harvest; both were about 40% off (`C-224`). Farmers who copy last season's best-paid crop cause the next surplus (`C-161`). The same crop can also earn well in one district and lose money in another (`C-226`). The app shows the usual price as a range from earlier years, and the usual cost and return where a study for the district exists.

## 6. Example

All figures are invented. The crop rules are real.

A farmer in District A has 2 acres (0.81 ha) of highland in the dry zone, watered by rain, with a soil pH of 6.6. Sesame was grown last season. The farmer looks at Maha.

| Crop | 1 Possible? | 2 Suits | 3 Market in District A | Rank |
|---|---|---|---|---|
| Maize | Yes | Well | **Plus:** buyers asked for 2,000 t, linked plans cover about a third | 1 |
| Green gram | Yes | Well | **Plus and minus:** buyers still look for it; plans show 520 ha, usual is 400 ha | 2 |
| Groundnut | Yes | Well | No sign: plans show 90 ha, 11% of the usual area | 2 |
| Cowpea | Yes | Well | **Minus:** estimate 390 ha, usual is 300 ha; no buyer has asked | 3 |
| Chilli | Yes | Partly: no pH range is known | Not known | 4 |
| Sesame | Yes | Partly: grown last season, and no pH range is known | Not known | 4 |
| Paddy, big onion, tomato | No: other land, season or water | | | – |

What the farmer reads for maize:

> - **Maize suits this field well.** It suits dry zone highland in Maha with rain. The soil pH is in the best range.
> - **Buyers still look for it.** Two buyers who collect in District A asked for 2,000 tonnes in February and March. Less than half is covered by plans.
> - **This field** could give about 2.3 to 3.2 tonnes, from the usual yields of the last three years.
> - **Watch:** less rain than usual is expected from December (season outlook, 1 October).
> - **Not known:** the buyers' final price. They pay the price of the day.

The farmer can choose any crop on the list. A plan for maize can be linked to one of the buyers.

### Example by month

All figures are invented, and the example assumes that the district has usual areas by month. Another farmer has irrigated paddy land that drains well, in the intermediate zone, and looks at tomato for Yala.

| Harvest month | Officers' estimate | Usual area | Sign |
|---|---|---|---|
| July | 130 ha | 100 ha | **Minus:** more planted than usual |
| August | 85 ha | 90 ha | No sign |
| September | 45 ha | 60 ha | **Plus:** a sauce maker asked for 200 t, linked plans cover less than half |

In the list, tomato says "Depends on the month" and stays in the middle of its group. Its own screen shows the three months, so the farmer can plant later instead of changing the crop. Below them stands: "Traders at Market A usually take 90 tonnes a week in August", with the names of the traders.

## 7. Keeping everybody from moving to the same crop

A warning can create the next surplus, because everybody moves to the same alternative. Four things limit that:

- The plus goes away when linked plans cover the need. Signs are worked out again every night.
- A request stops taking plans when they cover 120% of it. Some crops fail, so a little more than the need is useful.
- The app shows every suitable crop with its facts, never one winner.
- For a crop compared by month, a farmer can move to another month instead of another crop.
- We measure it: the share of new plans in a district that goes to one crop.

A [small model](../architecture/checks/market_signs.py) compares the choices. All behaviour in it is assumed.

| Farmers who follow the app | Nobody adds up the plans | One warning before the season | Signs that change every night |
|---|---|---|---|
| 10% | 65% | 73% | 59% |
| 30% | 65% | 88% | 46% |
| 60% | 65% | 110% | 28% |

The figures are the area planted wrongly, as a share of the need. A single warning makes it worse. Signs help, but with few farmers they change little.

The gain also shrinks when farmers all decide within three days (28% becomes 42%), and when buyers ask for more than the farmers in CultivOS can supply. With 30% of farmers and buyers who state the whole need, the signs change nothing. So buyers and farmers have to join in the same district.

## 8. Learning

After the harvest, CultivOS compares what it said with what happened:

| Question | Compared with |
|---|---|
| Was the harvest inside the expected range? | Harvest recorded by the farmer |
| Did crops with a plus sell, and to the buyer who asked? | Agreed sales |
| Did crops with a minus bring a lower price? | Usual price range |
| Would "the same as last year" have been as good? | The figures of last season |

The results update the usual yields. A change to a crop rule needs an agronomist's approval (AIC-12). A sign that is not better than "the same as last year" loses its effect on the order and stays as information.

## Principles

1. The farmer decides. The app gives facts and reasons, and never says "avoid", "best" or "guaranteed".
2. Farmers, officers and buyers see the same totals at the same time.
3. An unknown is shown as unknown. It never moves a crop.
4. Every number can be followed back to its source.
