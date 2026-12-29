# Mobile app UX

**Status:** Draft, 2026-12-28; changed 2026-12-29. The farmer workspace of the [one app](../adr/ADR-021-one-app-for-every-user.md), mainly on Android. The [other workspaces](web-portals.md) have their own document. Shared rules are in [UI and UX design](README.md). Technical choices are in [mobile app architecture](../architecture/mobile-app.md). Screen numbers match that document.

## Structure

Three tabs at the bottom, each with an icon and label:

| Tab | Holds | Answers |
|---|---|---|
| Fields | My fields, field, draw, details | "What land is recorded?" |
| Season | Compare crops, crop, plan | "What suits it, and what are others planting?" |
| Profile | CultivOS number, language, help, sign out | "Who is signed in?" |

The app opens on Season once a field exists, otherwise on Fields. Slice 2 adds a Notices tab. No more than five tabs, ever.

```mermaid
flowchart LR
  L[1 Language] --> W[2 Welcome]
  W -->|New| R[3 Register] --> S[Sign in with SMS code]
  W -->|Has account| S
  S --> F[4 My fields]
  F -->|Add| D[5 Draw] --> T[6 Details] --> H[7 Field]
  H -->|Compare crops| C[8 Season] --> O[9 Crop] --> P[10 Plan]
  P --> C
```

## First use

```
+--------------------------+   +--------------------------+
| 1  CultivOS              |   | 3  < Register            |
|                          |   |                          |
|  [ සිංහල              ]  |   |  Full name               |
|  [ தமிழ்               ]  |   |  [____________________]  |
|  [ English            ]  |   |  Phone number            |
|                          |   |  +94 [_______________]   |
|                          |   |  Email (optional)        |
|                          |   |  [____________________]  |
|                          |   |  A code will be sent by  |
|                          |   |  SMS. No password.       |
|                          |   |  [      Register      ]  |
+--------------------------+   +--------------------------+
```

- Accept phone numbers typed as `07...`, `7...` or `+94...`, with or without spaces, and show the result as `+94`.
- If the number is already registered, offer "Sign in" with the number kept.
- If registration is interrupted, keep the details. "Try again" continues the same registration.
- The sign-in page belongs to the identity provider and opens in the browser. Its colours, logo and three languages must match the app. #32 must check that WSO2 allows this.
- The code field accepts a pasted or auto-filled code. "Send again" appears after 60 seconds.

## Adding a field

```
+--------------------------+   +--------------------------+
| 5  < Draw the field      |   | 6  < Field details       |
| +----------------------+ |   |  Name  [______________]  |
| |   satellite image    | |   |  Land                    |
| |      o------o        | |   |  [Paddy land] [Highland] |
| |     /        \       | |   |  Main water source       |
| |    o----------o      | |   |  [Rain] [Major scheme]   |
| |        (+) aim       | |   |  [Tank/anicut] [Well/    |
| +----------------------+ |   |   pump]                  |
|  About 1.2 acres         |   |  Climatic zone           |
|  (0.49 ha)               |   |  [Wet][Middle][Dry]      |
|  [Undo] [My position]    |   |  Area  [Choose...     >] |
|  [    Add corner      ]  |   |  + Size and tenure       |
|  [       Next         ]  |   |    (optional)            |
|                          |   |  [     Save field     ]  |
+--------------------------+   +--------------------------+
```

Drawing is the hardest task, so it gets the most care:

1. The map opens at the phone's position if allowed, otherwise at a searched town or area.
2. The farmer moves the map under a fixed aim mark and presses "Add corner". This is easier than tapping small points with a thumb. Tapping the map also works.
3. The line closes by itself from the third corner, and the area updates.
4. Hold and drag a corner to move it. "Undo" steps back one action at a time.
5. If lines cross, mark the crossing and say "The lines cross here. Move a corner." "Next" stays off.
6. A short picture guide appears the first time and stays available under "Help".

If the app closes, the unfinished field stays on the phone, and My fields shows "Continue drawing".

After saving, offer crop history: "What was grown in recent seasons? This checks rotation." The farmer can skip it. Soil values are only offered from the field screen, because few farmers have them.

## Comparing crops

This is the main screen. It puts suitability beside what others plan.

```
+--------------------------+   +--------------------------+
| 8  Tank field        v   |   | 9  < Maize               |
|  Maha 2026/27        v   |   |  Suits partly            |
| [! Test data: do not    ]|   |                          |
| [  use for decisions    ]|   |  Why                     |
|  Others in: [Tank     v] |   |  + Suits highland        |
|  34 farmers shared plans |   |  + Suits the dry zone    |
|                          |   |  - Maize was grown last  |
|  Paddy       Suits well  |   |    season                |
|  ########### 41 ha       |   |  ? No soil values        |
|                          |   |    [Add soil values]     |
|  Maize       Suits partly|   |                          |
|  ###### 22 ha            |   |  Others plan to plant    |
|                          |   |  Tank          22 ha     |
|  Sesame      Suits partly|   |  Agrarian area 96 ha     |
|  Too few to show         |   |  District     410 ha     |
|                          |   |  Country    5,200 ha     |
|  Not suited to this      |   |  Farmer plans, updated   |
|  field (4)           >   |   |  28 December 2026        |
|                          |   |  Sources             >   |
|  Farmer plans, updated   |   |                          |
|  28 December 2026        |   |  [   Plan this crop   ]  |
+--------------------------+   +--------------------------+
```

All figures are invented.

- Order crops by suitability, as the API returns them. Do not order by how much others plant, because that would look like a recommendation. [Slice 3](#slice-3-screens) adds market signs that order crops inside one suitability level.
- "Not suited" lists the crops the rules removed, with their area totals. A farmer may still want the figures or may choose to plant one.
- If the field has no tank, start with the agrarian area.
- If nobody has shared plans, say "No plans shared in this area yet" and offer the next larger area.
- If fewer than five farmers have shared plans, say so without giving the number.
- If soil or crop history is missing, show one note above the list with a button to add it.
- If totals load but recommendations fail, show the totals and "Suitability could not be loaded. Try again". The reverse works the same way.
- Describe results as "based on farming guidelines", never as AI.

## Sharing a plan

```
+--------------------------+
| 10 < Plan: maize         |
|  Tank field, Maha 2026/27|
|  How much of the field?  |
|  [All][Half][Quarter]    |
|  [Other amount]          |
|  0.6 acres (0.24 ha)     |
|  0.6 acres still free    |
|                          |
|  Other farmers see only  |
|  area totals, never this |
|  plan.                   |
|  [     Share plan     ]  |
+--------------------------+
```

- After sharing: "Plan shared. Area totals update tomorrow." This prevents the farmer from thinking it failed.
- "All" means the area still free. When nothing is free, say which plans use the field.
- Changing and withdrawing are on the same screen. Withdrawing asks for confirmation.
- A plan that no longer fits shows a notice on the Season tab and on the field: "The field is now smaller. Check this plan."

## Units

- Show acres first and hectares second. Totals use hectares, as officers do. Usability tests decide whether totals also need acres.
- Show bushels or seed weight exactly as the farmer entered them. Do not convert them.

## Deleting a field

List what goes with it: "This deletes Tank field, its 2 plans, crop history and soil values. It cannot be undone." The buttons are "Delete field" and "Keep field".

## Profile and help

- Language changes at once. If saving to the account fails, the app keeps the new language and saves it later.
- Name and email have one "Save" button. The phone number is shown with "How to change this number".
- The sign-in screen links to "Lost phone or changed number", because someone with this problem cannot reach the profile.
- When an update is required, one screen says so, names what is kept and has one button, "Update".

## Later slices

| Slice | Added | Main UX point |
|---|---|---|
| 1b | Drainage, water source for each season, permission note, planting window; planting month in a plan | Ask the month with one tap and let the farmer skip it |
| 2 | Notices tab; current kanna decision on the field and season screens; officer estimates beside plans | See [Slice 2 screens](#slice-2-screens) |
| 3 | Market signs beside suitability; buyers' requests; usual amounts of traders; link a plan to a request | See [Slice 3 screens](#slice-3-screens) |
| 4 | Offer the harvest, agree on a sale, record amount, price and problems | Say before the offer that the buyer will see the name and phone number. Three short questions with one button to skip each |
| 5 | Tasks and offline use | Show "Saved on this phone" and "Sent". If two changes conflict, show both and let the farmer choose |
| Phase 2 | Verification and selling | Explain why the identity number is needed before asking for it |

## Slice 2 screens

```
+--------------------------+   +--------------------------+
| 12 Notices               |   | 13 < Kanna decision      |
|                          |   |  Tank A, Maha 2026/27    |
|  * Kanna decision        |   |  [Changed]               |
|    Tank A    [Changed]   |   |                          |
|    28 December 2026      |   |  First water  20 October |
|                          |   |  Last water  15 February |
|    Kanna decision        |   |  Agreed crops  Paddy     |
|    Tank A                |   |                          |
|    5 October 2026        |   |  Note (in Sinhala)       |
|                          |   |  "..."                   |
|                          |   |                          |
|                          |   |  From the agrarian       |
|                          |   |  officer, 28 December    |
+--------------------------+   +--------------------------+
```

- A new notice has a dot and bold text, not colour alone. The tab shows the number of unread notices.
- Dates that were not decided say "Not decided". They are never left blank.
- Ask for permission to send alerts when the first field with a tank is saved: "Get an alert when water dates are decided?" Do not ask at first start.
- On screens 8 and 9, estimates appear under the plan bar: "Officer estimate: 420 ha, from 3 of 8 divisions". If no sum exists, leave the line out.
- Before saving a field, say what agrarian officers can see.

## Slice 3 screens

Agreed on 2026-12-29 ([ADR-019](../adr/ADR-019-market-signs.md)). The same screens serve all nine crops. All figures are invented.

```
+--------------------------+   +--------------------------+
| 8  Road field        v   |   | 9  < Maize               |
|  Maha 2027/28        v   |   |  Suits well              |
| [! Test data: do not    ]|   |  + Buyers still look     |
| [  use for decisions    ]|   |    for it                |
|                          |   |                          |
|  Maize        Suits well |   |  Buyers in District A    |
|  + Buyers still look     |   |  2 asked for 2,000 t,    |
|    for it                |   |  February and March      |
|                          |   |  Less than half is       |
|  Groundnut    Suits well |   |  covered by plans        |
|  No market sign          |   |  [    See requests    ]  |
|                          |   |                          |
|  Cowpea       Suits well |   |  Planting                |
|  - More planted than     |   |  Officers: 1,900 ha      |
|    usual                 |   |  Usual:    2,000 ha      |
|                          |   |  Plans cover 11%         |
|  Chilli     Suits partly |   |                          |
|  Market not known        |   |  Price at harvest,       |
|                          |   |  last 3 years            |
|  Not possible here (3) > |   |  Rs. 110 to 160 per kg   |
|                          |   |  Not a forecast          |
+--------------------------+   +--------------------------+
```

For a crop that is [compared by month](../product/how-it-decides.md#one-rule-for-every-crop), the crop screen lists its harvest months:

```
+--------------------------+   +--------------------------+
| 9  < Tomato              |   | 14 < Traders             |
|  Suits well              |   |  Market A, August        |
|  Depends on the month    |   |                          |
|                          |   |  Together they usually   |
|  Harvest in              |   |  take 90 tonnes of       |
|  July                    |   |  tomato a week.          |
|  - More planted than     |   |                          |
|    usual                 |   |  Trader A                |
|                          |   |  Trader B                |
|  August                  |   |  Trader C                |
|  No market sign          |   |  Trader D                |
|                          |   |                          |
|  September               |   |  This is no promise to   |
|  + Buyers still look     |   |  buy. Nobody sees how    |
|    for it                |   |  much one trader takes.  |
|                          |   |                          |
|  [ Traders near here  >] |   |                          |
|  [   Plan this crop    ] |   |                          |
+--------------------------+   +--------------------------+
```

- The list shows at most two signs for a crop. Figures are on the crop screen.
- Every figure opens its source, date and area. "Usual" says which years it covers.
- "Market not known" is shown in full. It never looks like a bad sign.
- After "Share plan", the app asks once: "Tell a buyer about this harvest?" It lists the open requests for the crop and district, and "Not now". The farmer can add a link later.
- Beside a request: "This is not a contract. The buyer sees only how much is planned."
- If a linked request is withdrawn, the notice gives the buyer's reason and a button to choose another one.

## Checks before release

- Every screen reviewed in three languages at normal and 200% text size, on a phone 360 dp wide.
- Every screen state in the shared list reviewed.
- Draw, compare and share tried outdoors in sunlight, on a slow connection.
- All six [usability tasks](README.md#usability-tests) pass.
