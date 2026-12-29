# Demo data

Invented data that makes Slice 1 worth showing. Without it, almost every total says "Too few to show", because a crop needs five farmers.

## Rules

- Everything is invented: areas, farmers, fields and plans. Names of areas look invented, such as "Tank A".
- Background farmers have an ID only. They have no name, phone number or sign-in account, because totals do not need them.
- Field boundaries lie inside a large reservoir, so none matches a real person's land. The person giving the demo draws the main field live.
- The same command always creates the same data, so tests can check exact results.
- IDs start with `d0000000-`, so demo data can be recognised and removed.

## Content

| Item | Amount |
|---|---|
| Districts | 2 |
| Agrarian areas | 4, two in each district |
| Tanks and schemes | 8, two in each agrarian area |
| Background farmers | 120 |
| Fields | 160; most farmers have one, some have two or three |
| Seasons | Four, so that the current and the next one are always among them |

Areas are the same invented list that field-service loads.

## Situations it must show

All are in the Yala season that the totals cover, because the test rules allow sesame only in Yala. That is the next one, or the current one from April to August.

| # | Situation | Where |
|---|---|---|
| D1 | One crop planned by most farmers | Tank A: paddy, 25 farmers |
| D2 | Exactly five farmers, so a figure appears | Tank A: maize |
| D3 | Four farmers, so "Too few to show" | Tank A: sesame |
| D4 | A demo farmer's plan takes D3 from four to five after the next totals run | Tank A: sesame |
| D5 | Fewer than five farmers have shared any plan | Tank H |
| D6 | An area hidden to protect another area's small group | Tank C: green gram. Its nine farmers are hidden, because Tank D beside it has only three |
| D7 | A crop hidden for a tank but visible for the district | District A: sesame |
| D8 | A farmer with several fields counts once | Tank B: 15 farmers with 27 fields. Groundnut has six fields but four farmers, so it is hidden |

D2 and D4 may be hidden if showing them would reveal a small group nearby. Choose the other areas' numbers so that they are not.

The main farmer is the `FARMER` test user in Keycloak. That user starts without fields, so the demo can begin with drawing one.

## How it works

A script in the code repository, `tools/demo-data`, does three things:

1. `load` writes the fields to field-service's database, and the field copies and plans to cultivation-service's database, then runs the totals job.
2. `check` compares the totals with the table above. For D4 it adds a fifth farmer, runs the job, and takes the farmer away again.
3. `remove` deletes the demo rows only, then runs the totals job again.

Writing directly to the databases breaks the rule that only a service touches its own tables. It is allowed for this script only: 160 fields through the API would need 120 accounts and would hit the request limits. A test in each service checks that the script still matches the tables.

The script runs only against `localhost`. `load` and `check` refuse to run if a database holds fields that belong to neither demo nor test users. `remove` always works, because it deletes only demo rows.

## Five-minute demo

Delete the test farmer's field from the last demo first, and run `load` again.

1. Sign in as the test farmer, in Sinhala.
2. Draw a highland field in the dry zone under Tank A, and add last season's crop.
3. Compare crops for the next Yala season. Point out paddy (D1) and "Too few to show" for sesame (D3).
4. Share a sesame plan and run the totals job.
5. Return to the season screen. Sesame now shows a figure (D4).
6. Switch to the district and the country, then to Tamil.
