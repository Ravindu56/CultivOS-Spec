# cultivation-service

Port 8084. Modules: cultivation, notification, resource. The Slice 1 part is built. [Slice 1](../product/slice-1.md) and the [API contract](../api/cultivation-service.yaml) cover CUL-1, CUL-6 and CUL-7. [Slice 2](../product/slice-2.md) covers CUL-8, CUL-9, CUL-11 and NOT-1 to NOT-4. Requirements from CUL-11 on were added on 29 December 2026.

| ID | Requirement | When |
|---|---|---|
| CUL-1 | Let a farmer share, change and withdraw a planting plan for a field and season | Slice 1 |
| CUL-6 | Record crops grown in past seasons | Slice 1 |
| CUL-7 | Show planting totals by tank or scheme, agrarian area, district and country, hiding groups under five farmers | Slice 1 |
| CUL-8 | Let an ARPA add crop estimates for an assigned division, shown separately from farmer plans | Slice 2 |
| CUL-9 | Let an assigned ARPA record, send and correct kanna decisions: dates, water release and agreed crops | Slice 2 |
| CUL-11 | Record the area for each agreed crop and the age of the variety in a kanna decision, also for a rain-fed tract | Slice 2 |
| CUL-15 | Keep the planting and harvest month of a plan, and total plans by harvest month for crops compared by month | Slice 1b; totals in Slice 3 |
| CUL-12 | Let a farmer link a plan to a buyer's request, and work out how much of each request is covered | Slice 3 |
| CUL-13 | Keep one season record for each field and crop: planned, planted, harvested, sold, withdrawn or lost | Slice 4; the plan of Slice 1 is its first state |
| CUL-14 | Let a farmer confirm the expected amount and week of the harvest | Slice 4 |
| CUL-10 | Record harvest amount, price received and problems faced | Slice 4 |
| CUL-2 | Track the stage: soil preparation, seeding, germination, vegetative growth, flowering, fruit development, harvest ready, harvested | Slice 5 |
| CUL-3 | Generate tasks from a template for each crop | Slice 5 |
| CUL-4 | Let an assigned officer issue instructions to a farmer | Slice 5 |
| CUL-5 | Accept offline task updates and detect conflicts with a version number | Slice 5 |
| NOT-1 | Keep notices in the app and send push alerts; SMS uses a mock sender until the pilot | Slice 2 |
| NOT-2 | Use the recipient's preferred language | Slice 2 |
| NOT-3 | Record delivery status and retry failures without sending duplicates | Slice 2 |
| NOT-4 | Send kanna decisions to every farmer with a field under that tank or scheme | Slice 2 |
| RES-1 | Maintain a seed catalogue with supplier submission and officer approval | Phase 2 |
| RES-2 | Track seed requests: submitted, approved, dispatched, received | Phase 2 |

A plan keeps a copy of the field's drawn area and area IDs, so totals do not need to read field-service. Events from field-service keep the copy current.

CultivOS shares kanna decisions. It does not run the meeting, take attendance or organise *shramadana*.

Notification serves every other service, so it is the first module to split out if its load or release pace differs.
