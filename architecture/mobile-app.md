# Mobile app, Slice 1

One Flutter app serves every user, on Android and in a browser ([ADR-021](../adr/ADR-021-one-app-for-every-user.md)). Slice 1 builds the farmer workspace for Android; the [officer workspace](slice-2-design.md#officer-workspace-in-the-app) follows in Slice 2. The code lives in `CultivOS-Mobile`.

## Choices

| Need | Choice |
|---|---|
| Android versions | 8.0 (API 26) and later; tested on a phone with 3 GB of memory |
| State | Riverpod |
| Navigation | go_router |
| Sign-in | [`oidc`](https://pub.dev/packages/oidc), which runs on Android and in browsers: authorisation code with PKCE, on Android in the system browser |
| Token storage | Android: refresh token in flutter_secure_storage, access token in memory only. Browser: both in memory only |
| API client | Generated from the OpenAPI files, using dio |
| Map | flutter_map with raster satellite tiles; it runs in browsers too |
| Languages | ARB files for English, Sinhala and Tamil |

Code is grouped by feature: `auth`, `fields`, `season`, `plans`, later `officer`, `buyer` and `admin`. Each has screens, state and a repository. Screens never call the API client directly, so offline storage can be added behind the repositories in Slice 5.

## Screens

Layouts and wording are in the [mobile app UX](../design/mobile-app.md) draft.

| # | Screen | Notes |
|---|---|---|
| 1 | Language | First start only; can be changed later |
| 2 | Welcome | Register or sign in |
| 3 | Register | Name, phone, optional email |
| 4 | My fields | List, or a prompt to add the first field |
| 5 | Draw boundary | Tap corners, drag to move, undo, use my position; area updates while drawing |
| 6 | Field details | Name, land, water, zone, area lists, optional size and tenure |
| 7 | Field | Details, soil, crop history, edit, delete with a warning |
| 8 | Season | Suitable crops beside area totals, with a switch between areas |
| 9 | Crop | Reasons, sources and totals for one crop |
| 10 | Plan | Crop and area; share, change or withdraw |
| 11 | Profile | CultivOS number; change name, email and language; help; sign out |

## Behaviour

- Text is at least 16 sp and touch targets at least 48 dp. Icons always have a label.
- A failed request keeps the farmer's input and offers "try again". New fields and plans keep the same ID on each attempt.
- An unfinished field is saved on the phone until it is submitted or discarded.
- On a 401 the app refreshes the token once, then asks the farmer to sign in.
- A 409 for changed data shows the latest version and lets the farmer apply the change again.
- Test data shows a banner on every affected screen.

Builds, signing, updates and crash reports are in [mobile app releases](mobile-release.md).

## Map provider

The tile address and key are settings, so the provider can change without code changes. Start with MapTiler Cloud: its [terms](https://www.maptiler.com/terms/cloud/) limit the free plan to non-commercial use and to research and development, which fits the portfolio stage. When a monthly limit is reached, a free account's [maps are suspended](https://docs.maptiler.com/guides/account/sessions-vs-requests/) until the next month.

Confirm these before building screen 5:

- Small plots in the dry, wet and upcountry zones can be recognised in the images.
- The terms allow saving boundaries drawn over the images.
- The key can be limited to this app, because anyone can extract a key from an app.

ArcGIS World Imagery is the second candidate. The app does not store tiles for offline use, and it shows the provider's credit on the map.
