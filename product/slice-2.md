# Slice 2: officer tools

An ARPA enters crop estimates and sends a kanna decision, and every farmer under that tank gets a notice. Officers use the [officer workspace](../design/web-portals.md#officer-workspace-slice-2) of the app, on a phone or in a browser. Farmers get a Notices tab. Slice 2 builds on [Slice 1](slice-1.md). The technical side is in the [Slice 2 design](../architecture/slice-2-design.md).

Officer needs come from one interview (`S-001`) and the project owner's choices. The survey of ARPAs may change them, mainly the estimate form and the kanna form. ARPAs count paddy field by field (`C-112`); for other crops, Agriculture Instructors often make their own estimates (`C-111`). The survey has to show which crops an ARPA can really report.

## Flow

1. **Set up an officer:** a super admin gives a person the officer role, a type and areas. The officer gets a link to set a password and an authenticator app.
2. **Estimate crops:** the ARPA enters hectares for each crop in their division and season.
3. **Record a kanna decision:** the ARPA enters the dates, agreed crops and a note for one tank or scheme, checks the preview and sends it.
4. **Farmers are told:** each farmer with a field under that tank gets a notice in the app and a push alert.
5. **Farmers compare:** the season screen shows officer estimates beside farmer plans.

## Rules

### Areas and officers

- A new area level, the **ARPA division**, sits inside an agrarian service area. Slice 2 uses invented divisions until a real list is found.
- An ARPA is given divisions, tanks and schemes. A scheme officer is given schemes and can only read in Slice 2. Instructors get tools in Slice 4.
- Several officers can share an area. An area with no officer is shown to the super admin.
- An officer sees and changes only assigned areas. Anything else returns 404.
- When an area is removed, access ends within one minute. Records the officer made stay.

### Staff sign-in

- The officer and administration workspaces ask for a password and a code from an authenticator app. Farmers keep using SMS codes ([ADR-016](../adr/ADR-016-staff-sign-in.md), [ADR-021](../adr/ADR-021-one-app-for-every-user.md)).
- A person who is both farmer and officer has one account. Officer tools work only after the staff sign-in, never with the SMS sign-in alone.
- A lost authenticator is reset by a super admin after checking the person. The reset is recorded.

### Crop estimates

- One figure for each division, season and crop, in hectares with at most one decimal. All ARPAs of a division share it.
- Empty means not known. Zero means none is planted. They are never mixed up.
- The crops are the nine from Slice 1.
- Farmers never see a single division's estimate. They see sums for the agrarian area, district and country, when at least two divisions have an estimate for that crop. The screen says how many divisions are included, for example "from 3 of 8 divisions".
- Estimates and farmer plans are never added together or compared as right and wrong. The same land may be in both.
- The app marks an estimate as old after 30 days, but still uses it.

### Kanna decisions

- One current decision for each tank or scheme and season. It has a meeting date, first and last water dates, agreed crops and a note. Only the meeting date is required, because not every meeting settles everything.
- The last water date cannot be before the first.
- An assigned ARPA can save a draft and send it alone. Before sending, the app shows the message in each language.
- A sent decision cannot be deleted or recalled. A correction is a new revision with a reason. Farmers get a new notice marked "Changed", and old revisions stay visible to officers.
- The note is sent as written and is not translated. The officer can write it in one, two or three languages. A farmer whose language is missing sees the original, marked with its language.
- At most five sends a day for one tank or scheme, to limit damage from a mistake or a stolen account.
- CultivOS shares the decision. It does not run the meeting.

### Notices

- The notice goes to every farmer who has a field under the tank or scheme when it is sent, once for each farmer.
- A farmer who adds a field later sees the current decision on the field and season screens, but gets no notice.
- Notices stay in the app for one year. A push alert only says that there is a new notice; the content is read in the app.
- If push alerts are off or fail, the notice is still in the app.
- SMS is built with a mock sender. No real SMS is sent before the [pilot gate](roadmap.md#pilot-gate).

### What officers can see about farmers

- An ARPA sees the fields in assigned areas: boundary, land, water, zone and size. The owner's name and phone number, the field's name (it can contain a person's name), tenure, soil values, crop history and plans are not shown.
- The app tells farmers this before they save a field: "Agrarian officers for this area can see this field's boundary and details, but not its plans."
- Opening a field is recorded.
- The number of farmers who get a notice is shown only when it is five or more.

## Acceptance tests

| ID | Test |
|---|---|
| S2-1 | A super admin makes a user an ARPA with two divisions; that person sets up a password and authenticator, and sees only those divisions |
| S2-2 | An officer who signed in only with an SMS code gets 403 from every officer endpoint |
| S2-3 | An officer gets 404 for a division, tank or field outside their areas |
| S2-4 | Access to a removed area ends within one minute, and the officer's earlier records remain |
| S2-5 | Saving estimates with one crop empty and one at zero returns them unchanged |
| S2-6 | Two officers change the same estimate; the second gets a 409 and sees both values |
| S2-7 | A crop with an estimate from one division shows no sum; a second division makes it appear with "2 of" the total number of divisions |
| S2-8 | Estimates never change planting totals, and planting totals never change estimates |
| S2-9 | Sending a decision gives one notice to a farmer with two fields under the tank, and none to a farmer under another tank |
| S2-10 | Pressing send twice, or repeating the request, creates one notice for each farmer |
| S2-11 | A correction needs a reason, sends a notice marked "Changed" and keeps the first revision |
| S2-12 | The notice appears in the farmer's language; a note in another language is shown and labelled |
| S2-13 | With the push service down, sending succeeds, the notice is in the app, and the alert arrives later |
| S2-14 | The push message contains no place, crop, name or note |
| S2-15 | A farmer who adds a field after sending sees the decision on that field |
| S2-16 | A sixth send in one day for one tank returns 429 |
| S2-17 | An officer's field view has no owner, field name, tenure, soil, history or plan data |
| S2-18 | Granting, changing and removing an officer are recorded with who, when and why |
| S2-19 | After sign-out, the phone gets no more push alerts for that account |
| S2-20 | Main officer tasks work at 360 px wide, by keyboard alone, and in three languages |

Use invented people, areas and decisions only.

## Additions, 2026-12-29

The project owner agreed to these ([questions 42, 47 and 50](../open-questions.md#decisions-for-the-new-direction)). The official form of a kanna meeting holds more than Slice 2 records (`C-123`, `C-127`), and the meeting's rules bind every farmer in the area (`C-128`).

- A decision can hold the area and the age of the variety for each agreed crop. Both are optional. This gives planned areas before planting.
- A decision can also belong to a rain-fed tract, because these need a meeting too (`C-125`). A tract is chosen in the same list as a tank or scheme.
- After a decision is sent, crops that the meeting did not agree on move to "Not possible here" for paddy land under that tank, scheme or tract. The reason names the meeting and its date.
- Highland is not affected. A decision that names no crop changes nothing.
- For a crop [compared by month](how-it-decides.md#one-rule-for-every-crop), now only tomato, an estimate has one figure for each planting month.

| ID | Test |
|---|---|
| S2-21 | The area and variety age of each agreed crop are saved, sent and shown to farmers |
| S2-22 | A decision for a rain-fed tract reaches the farmers with fields in it |
| S2-23 | After a decision for paddy only, a paddy field under the tank gets paddy only, with the reason; highland beside it keeps its crops |
| S2-24 | A correction that adds green gram brings it back in the next recommendation |
| S2-25 | Tomato estimates for two planting months are saved and shown separately, and add up to the season |
| S2-26 | A person who is already signed in with an SMS code still has to enter the password and the authenticator code to open the officer workspace |

The technical design and the API contract get these additions before Slice 2 is built.

## Not included

Farmer verification, instructions to a single farmer, officers changing a farmer's field, real SMS, fertiliser and seed distribution, *shramadana*, technical advice, prices, weather, and reports for regional managers.
