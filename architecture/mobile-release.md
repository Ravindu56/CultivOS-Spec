# Mobile app releases

How `CultivOS-Mobile` is built, signed, updated and watched. Installed apps stay in use after the server changes, so old versions need rules ([ADR-011](../adr/ADR-011-separate-mobile-repository.md)).

## Builds

| Build | Connects to | Signed with | Given to |
|---|---|---|---|
| Debug | `http://localhost` through `adb reverse` | Debug key | The developer |
| Release | One HTTPS address, set at build time | Upload key | Nobody until a hosted environment exists |
| Browser version | The address it is served from, under `/app/` | Not signed | Anyone without the Android app, mainly officers and buyers |

- Only debug builds may use plain HTTP, and only to `localhost`.
- The browser version is released together with the services. A reload always gives the newest one, so the update rules below are only for Android.
- The proposed application ID is `org.cultivos.app`. It cannot change after the first store release, so confirm it before then. Debug builds add `.debug`, so both can be installed. The identity provider needs a redirect address for each.
- The map key and server address are build settings, never committed. Anyone can extract them from an app, so the map key must be limited at the provider.

## Versions

- Versions follow `major.minor.patch`. The Android version code goes up by one with every release build.
- Each release records the commit of `CultivOS-Spec` its API client was generated from.
- A released version stays supported for at least six months, so nobody is forced to update during a season. A serious security fault is the only exception.

## Asking for an update

At start and once a day, the app reads a small public file, `/app-version.json`, from the edge proxy:

```json
{"minimum": "1.2.0", "latest": "1.4.0"}
```

| Installed version | App shows |
|---|---|
| `latest` or newer | Nothing |
| Older than `latest` | A note that can be closed; shown at most once a week |
| Older than `minimum` | "Update CultivOS to continue", with a button to the store. Unsent input is kept |
| File cannot be read | Nothing; the app works as usual |

Raising `minimum` stops people from using the app, so it needs a reason in the pull request and at least 14 days' notice through `latest`, except for a security fault.

## Continuous integration

| When | Runs |
|---|---|
| Pull request | Format, analysis, tests, missing translations, debug build |
| Version tag | The same, then a signed release build, kept as a private build result |

Signing secrets are available only to version tags, never to pull requests.

## Signing keys

- Use Google Play App Signing, so Google holds the app signing key and a lost upload key can be replaced.
- Keep the upload key and its password in GitHub's protected environment secrets, with one encrypted copy elsewhere. Never commit them.

## Crash reports

- Slice 1 has no crash reporting service. The developer reads logs from the connected phone.
- Before the pilot, choose a service and ask the farmer for consent.
- A report may hold the app version, phone model, Android version, screen name and stack trace. It must not hold names, phone numbers, coordinates, tokens or typed text.

## Before the first store release

- [ ] A hosted environment with HTTPS exists
- [ ] The [pilot gate](../product/roadmap.md#pilot-gate) is passed
- [ ] The application ID is confirmed
- [ ] The store's rules on data safety, location use and developer verification are checked and met
- [ ] A test release was installed over an older version without losing an unfinished field
