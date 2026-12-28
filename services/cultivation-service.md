# cultivation-service

Port 8084. Modules: cultivation, notification, resource. No code yet.

| ID | Requirement | Phase |
|---|---|---|
| CUL-1 | Create a draft cultivation plan when a farmer accepts a recommendation | 1 |
| CUL-2 | Track the stage: soil preparation, seeding, germination, vegetative growth, flowering, fruit development, harvest ready, harvested | 1 |
| CUL-3 | Generate tasks from a template for each crop | 1 |
| CUL-4 | Let an assigned officer issue instructions to a farmer | 1 |
| CUL-5 | Accept offline task updates and detect conflicts with a version number | 1 |
| NOT-1 | Send push notifications, with SMS for urgent messages | 1 |
| NOT-2 | Use the recipient's preferred language | 1 |
| NOT-3 | Record delivery status and retry failures without sending duplicates | 1 |
| RES-1 | Maintain a seed catalogue with supplier submission and officer approval | 2 |
| RES-2 | Track seed requests: submitted, approved, dispatched, received | 2 |

CUL-1 differs from the plan, which creates a cultivation plan for every recommendation. Waiting for the farmer's choice avoids unwanted drafts.

Notification serves every other service, so it is the first module to split out if its load or release pace differs.
