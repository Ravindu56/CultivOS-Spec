# Screens for officers, buyers and administrators

**Status:** Draft, 2026-12-28; changed 2026-12-29. Shared rules are in [UI and UX design](README.md).

## One app, a workspace for each user

These screens are part of the one Flutter app ([ADR-021](../adr/ADR-021-one-app-for-every-user.md)). They run in a browser and on Android, and share the account, components and languages with the [farmer screens](mobile-app.md). A user sees only the workspaces their roles allow. Someone with two roles can switch between them.

| Workspace | Role | Main job | Needed from |
|---|---|---|---|
| Officer | `FIELD_OFFICER` | Crop estimates, kanna decisions, later verification | Slice 2 |
| Buyer | `TRADER`, `RETAILER`, later `CONSUMER` | State needs before the season, later find and order produce | Slice 3; orders in Phase 2 |
| Supplier | `SUPPLIER` | Seed catalogue and requests | Phase 2 |
| Region | `REGIONAL_MANAGER` | Progress and production in a region | Phase 3 |
| Administration | `SUPER_ADMIN` | Users, roles, officer areas, buyers, reference data | Slice 2 for officer areas; Slice 3 for buyers and reference data; the rest in Phase 3 |

Slice 2 adds the Officer workspace and the officer areas page. The other workspaces follow in the phases above.

The Officer, Region and Administration workspaces ask for the [staff sign-in](../product/slice-2.md#staff-sign-in). Buyers sign in with an SMS code, like farmers.

## Layout

| Width | Layout | For |
|---|---|---|
| Under 600 px | One column, menu button, tables become cards | Officers in the field, consumers |
| 600 to 1023 px | Narrow icon menu with labels, one column | Tablets |
| 1024 px and over | Side menu, list with a detail panel | Office work |

Officer and Buyer workspaces must be fully usable on a phone. Region and Administration are designed for a computer but must still work on a phone.

```
+------------------------------------------------------------+
| CultivOS   Officer v                  සිංහල v   A. Officer v |
+-------------+----------------------------------------------+
| Overview    |  Page title                    [Main action] |
| Estimates   |  Area: Agrarian area A v    Maha 2026/27 v   |
| Kanna       |                                              |
| Fields      |  Content                                     |
| Help        |                                              |
+-------------+----------------------------------------------+
```

The chosen area and season stay the same while moving between pages. They are in the page address, so a page can be bookmarked. No personal data goes in the address.

## Officer workspace, Slice 2

An officer sees only assigned areas. If none are assigned, say "No areas assigned yet. Contact the administrator."

**Overview** answers "what needs doing?" It lists tanks without a kanna record this season, crops without an estimate and estimates older than 30 days. Each item links to the form.

**Crop estimates** use one table for an area and season, so an officer can enter all crops in one go:

```
+--------------------------------------------------------------+
| Crop estimates          ARPA division 1 v    Maha 2026/27 v  |
|--------------------------------------------------------------|
| Crop        Your estimate (ha)   Farmer plans*   Updated     |
| Paddy       [ 420 ]              310 ha          12 Dec 2026 |
| Maize       [  95 ]              96 ha           12 Dec 2026 |
| Sesame      [     ]              Too few to show -           |
|--------------------------------------------------------------|
| Leave a crop empty if it is not known. Enter 0 only if none  |
| is planted.                                [ Save estimates ]|
+--------------------------------------------------------------+
```

- *Farmer plans cover the whole agrarian area, because they are not counted by division. The heading must say so.
- Empty means unknown and is never saved as zero.
- The two columns are never added or compared as right and wrong. They measure different things.
- If another officer changed the same row, show both values and ask which to keep. Until then nothing is saved.
- Keyboard: Enter moves down, Tab moves across, and an area can be pasted from a spreadsheet column.

**Kanna decision** is a short form for one tank or scheme:

```
+--------------------------------------------------------------+
| < Kanna decision: Tank A, Maha 2026/27                       |
| Meeting date       [ 05 Oct 2026 ]                           |
| First water date   [ 20 Oct 2026 ]                           |
| Last water date    [ 15 Feb 2027 ]                           |
| Agreed crops       [x] Paddy  [ ] Maize  [ ] Green gram ...  |
| Note to farmers    [______________________________] 0/300    |
|                                                              |
| Preview: සිංහල | தமிழ் | English                              |
|                          [Save draft]  [ Review and send ]   |
+--------------------------------------------------------------+
```

- "Review and send" shows the exact message in each language and how many farmers will get it. If fewer than five, it says "fewer than five".
- The note is sent as written. Say which languages are missing, because the system does not translate it.
- A sent notice cannot be recalled. A correction is sent as a new notice marked "Changed", with the old one kept.
- Only assigned ARPAs can edit and send. Scheme officers can read the decision.

**Fields** lists fields in assigned areas, with a map and a table. The officer can view but not edit, and sees no owner details. A farmer's planting plan is not shown, because plans are shared only as totals.

## Officer workspace, Phase 2

- **Verification:** a queue, oldest first. Show the details beside the check list. "Reject" needs a reason, which the farmer sees in their language. The identity number is hidden until "Show" is pressed, and each view is recorded.
- **Listings and seed items:** the same queue and decision pattern.

## Buyer workspace

### Requests, Slice 3

Agreed on 2026-12-29 ([ADR-020](../adr/ADR-020-buyers-in-phase-1.md)). Many traders will use a phone, so the form must work with one hand.

```
+--------------------------------------------------------------+
| My requests                        Maha 2027/28 v    [ New ] |
|--------------------------------------------------------------|
| Crop    Amount     Districts   Delivery     Covered by plans |
| Maize   2,000 t    A, B        Feb to Mar   Less than half   |
| Maize     300 t    C           March        Few plans so far |
|--------------------------------------------------------------|
| "Covered" means that farmers plan to offer this harvest. It  |
| is not a contract.                        [ Confirm needs ]  |
+--------------------------------------------------------------+
```

- The form has one page: crop, amount, districts, months, quality in plain words, price terms.
- Before saving, show the request as farmers will see it, in three languages.
- The same page shows planting totals and market signs, with the same figures that farmers see.
- "Withdraw" asks for a reason and says how it reaches the farmers.
- A buyer sees no farmer, no field and no request of another buyer.

### Usual amounts, Slice 3

For traders who buy without an order.

```
+--------------------------------------------------------------+
| My usual amounts          Market A v    Yala 2028 v [ Save ] |
|--------------------------------------------------------------|
| Tonnes a week     Jun      Jul      Aug      Sep             |
| Tomato           [ 4 ]    [ 6 ]    [ 5 ]    [ 5 ]            |
| Green gram       [   ]    [   ]    [ 1 ]    [ 1 ]            |
|--------------------------------------------------------------|
| Farmers see the total of all traders at Market A and your    |
| name, not your amounts. This is no promise to buy.           |
+--------------------------------------------------------------+
```

- An empty box means "not said", and zero means "nothing". They are never mixed up.
- "Copy from last season" fills the table, so that a trader needs one minute.
- Until three traders have given an amount, the page says "The market total appears when three traders have answered".
- After saving, the page says "Your amount is counted when the total is next renewed", because a new total waits for three changes.

### Orders, Phase 2

```
+--------------------------------------------------------------+
| [ Search crop or variety        ]   District v   Price v     |
|--------------------------------------------------------------|
| [photo] Maize, variety A       | [photo] Big onion           |
| Rs. 120 per kg                 | Rs. 260 per kg              |
| 800 kg available               | 350 kg available            |
| District A                     | District B                  |
| Harvested 10 Jan 2027          | Harvested 14 Jan 2027       |
| Verified farmer                | Verified farmer             |
+--------------------------------------------------------------+
```

- Browsing works without signing in. Ordering needs an account.
- Show the unit price, amount, district and harvest date on every listing. Never show the exact field position.
- "Verified farmer" links to a sentence that says what was checked and what was not.
- Before paying, show the item, amount, total and any fee. Payment happens on the provider's own page.
- Order status uses plain steps: ordered, paid, ready, received. If a payment result is unclear, say "Checking payment" and tell the buyer not to pay again.
- Do not use countdowns, false scarcity or preselected extras.

## Supplier workspace, Phase 2

- **Catalogue:** items marked draft, waiting, approved or rejected, with the reason for a rejection.
- **Requests:** submitted, approved, dispatched, received. Each row has one button for its next step.

## Region workspace, Phase 3

- Start with figures by crop and agrarian area, each with source and date. The same "Too few to show" rule applies to managers.
- Farmer plans, officer estimates and harvest results are separate columns with a chart for each.
- Every chart has a table view and a CSV download. The download follows the same hiding rule.
- Show officer progress as work remaining by area, not as a ranking of people.

## Administration workspace

- **Officer areas, Slice 2:** find a user, give an officer type, and choose areas. Warn when an area has no officer.
- **Buyers, Slice 3:** set up a person with an organisation, type and districts, after noting what was checked.
- **Reference data, Slice 3:** a table for each kind of figure, with source, date and district. Import from a CSV file shows a preview with changed rows first. A row without source or date cannot be saved.
- **Users and roles, Phase 3:** search by CultivOS number or full phone number. The list partly hides phone numbers.
- Granting a role or suspending a user needs a reason and shows the effect first: "This person can use the app for up to 15 more minutes." Each action is recorded and can be viewed.
- An administrator cannot remove their own administrator role.
- Administrators sign in with a second factor before the pilot.

## Tables and forms

- Tables: sort, filter, 25 rows a page, numbers aligned right with the unit in the heading. Filters show as removable labels.
- Forms: one column, labels above inputs, optional inputs marked "(optional)". Warn before leaving with unsaved changes.
- After saving, stay on the page and confirm in words. Do not use messages that vanish before they can be read.
- On a shared office computer, sign out after 30 minutes without activity and keep the unsaved form for the same user. Test whether this is too short.

## Checks before release

- Each workspace tested at 360, 768 and 1280 px, in three languages and at 200% zoom.
- Main tasks completed with the keyboard alone and with a screen reader.
- A user who opens a page outside their role or area sees "Not found", and the API refuses it too. Hiding a menu item is not access control.
- Three officers complete an estimate and a kanna decision without help.
