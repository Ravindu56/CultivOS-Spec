# Slice 1b: real crop rules

**Status:** Agreed, 2026-12-29. It is built next, after Slice 1. The API contract follows with the build.

Slice 1 works with invented rules. The knowledge repository now holds verified facts from the Department of Agriculture for all nine crops. This slice turns them into rules, so that an agronomist can check real advice. It changes the rule file, the field details, the crop screen and the plan form, and nothing else.

## Changes

| # | Change | Why |
|---|---|---|
| 1 | A rule keeps zone, season, land and water together as one combination | The Department recommends combinations, not single conditions (`C-028`). Separate lists would allow 246 combinations instead of 84, such as rain-fed maize in Yala |
| 2 | For paddy land, ask "Does this field drain well?": yes, no, not sure | On paddy land, crops other than paddy need well-drained soil (`C-030`) |
| 3 | Ask for the main water source of Maha and of Yala | One field can have scheme water in one season and only rain in the other |
| 4 | Paddy uses a soil pH of 4.5 to 7.5 | These are the official limits for lime (`C-191`). The usual 5.5 to 7.0 would mark down about two thirds of the sampled paddy soils (`C-039`) |
| 5 | Another crop on paddy land shows whom to ask for permission | Written permission is needed (`C-132`). For one season the kanna meeting agrees and the ARPA approves (`C-133`) |
| 6 | Show the planting window of each crop | Real planting does not follow the season months. Most big onion goes in during June and July (`C-072`), and a quarter of the green gram from July to September (`C-051`) |
| 7 | Suggest the climatic zone and the usual soil pH from the place | A digital zone map and a list by GN division exist (`C-086`, `C-087`) |
| 8 | A plan holds the planting month and the harvest month | Buyers need months, and tomato is [compared by month](how-it-decides.md#one-rule-for-every-crop). Starting now means that figures exist when Slice 3 comes |

Change 7 starts only after the Department agrees that its map may be reused. Until then the farmer chooses the zone, as today.

## Rules

- A crop is possible only when one of its combinations matches the field in the chosen season.
- "Not sure" about drainage keeps the other crops, with the note "Check that this field drains well".
- "No" removes every crop except paddy from paddy land.
- The water source of the chosen season counts. If only one was given, it is used for both seasons.
- The permission note names the form (DAD/OP/SC) and the ARPA. Major schemes also need the irrigation department (`C-137`). The circular does not cover Mahaweli areas (`C-138`), so the app says there "Ask the Mahaweli office".
- A planting window is information. It does not remove a crop.
- The suggested zone and pH are marked as suggestions. The farmer can change the zone. A suggested pH never replaces a missing soil test in the rating.
- The form asks the planting month for every crop, so it is the same everywhere. The farmer can skip it. Such a plan counts for the season, but not for a month.
- The harvest month is the month in which most of the harvest is expected. Tomato is picked over several weeks.
- The app fills in the harvest month when the growing time of the crop is known, and the farmer can change it. Otherwise the farmer chooses it.
- Chilli and sesame have no confirmed pH range, so they reach medium at most.
- `testData` is false with these rules. Until an agronomist has checked them, the app shows "From official guidance. Not yet checked by an agronomist".

## API changes

All are optional, so an app from Slice 1 keeps working:

- Field: `drainsWell` and `yalaWaterSource`.
- Crop result: `plantingWindow` and `conditions`, such as `PERMISSION_NEEDED`.
- Plan: `plantingMonth` and `harvestMonth`.

## Acceptance tests

| ID | Test |
|---|---|
| S1B-1 | For every combination of zone, season, land and water, the result holds exactly the crops that the knowledge export allows |
| S1B-2 | Rain-fed maize in Yala is not recommended |
| S1B-3 | Paddy land that does not drain well gets paddy only. "Not sure" keeps the other crops with a note |
| S1B-4 | A field with scheme water in Maha and rain in Yala gets different crops in the two seasons |
| S1B-5 | Paddy with a soil pH of 5.0 stays high. A pH of 4.2 lowers it by one level |
| S1B-6 | Maize on paddy land shows the permission note, in three languages |
| S1B-7 | Every crop shows its planting window and the source |
| S1B-8 | A suggested zone can be changed, and the farmer's choice is used |
| S1B-9 | The service refuses a rule file that cites a claim below `verified` |
| S1B-10 | A field saved in Slice 1 still gets a result without new answers |
| S1B-11 | A plan without months is saved and counts in the season total |
| S1B-12 | With a known growing time the harvest month is filled in, and the farmer can change it. A harvest month before the planting month is refused |

## Before the pilot

- An agronomist checks all 84 combinations and gives a pH range for chilli and sesame.
- The Department of Agrarian Development confirms the permission note. It rests on one circular and a court judgment.

## Not included

The short extra seasons between Maha and Yala ([question 45](../open-questions.md#later)), amounts of fertiliser, varieties, and crops beyond the nine.
