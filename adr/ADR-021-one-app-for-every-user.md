# ADR-021: One App for Every User

**Status:** Accepted · **Date:** 2026-12-29 · **Amends:** ADR-000, ADR-011, ADR-016

## Context

The design had a Flutter app for farmers and a React web portal for officers, buyers and administrators. The project owner wants one unified platform. Neither client has any code yet, so a change now costs only documents. One developer builds everything.

## Decision

- There is one client: a Flutter app that runs on Android and in a browser. The React portal is dropped.
- The app has a workspace for each kind of user: farmer, officer, buyer and administration. A person sees only the workspaces their roles allow and can switch between them.
- Farmers install the Android app, which works offline from Slice 5. Everyone else can use either version. The browser version needs a connection.
- All workspaces share the crops, market signs, figures, words and account.
- The code lives in `CultivOS-Mobile`. The code monorepo keeps the services and infrastructure.
- Everyone signs in with a phone number and an SMS code. The officer and administration workspaces also ask for the staff sign-in of [ADR-016](ADR-016-staff-sign-in.md): a password and a code from an authenticator app.
- The identity provider keeps two clients, one for each kind of sign-in, and the app uses both. Staff endpoints accept only tokens from the staff client. This rule of ADR-016 does not change.

## Alternatives

- **One React website for all:** nothing to install and light on a computer. Offline use and drawing a field on a weak phone are less reliable.
- **A Flutter app for all, and a React portal for desk work:** the best tool for each job, but two code bases for one developer.

## Consequences

- Screens, translations and API code are written once.
- In a browser, the first start is slower than on a normal website. Flutter is made for apps and [not for pages with much text](https://docs.flutter.dev/platform-integration/web/faq), so a public website would be separate.
- flutter_appauth does not run in a browser. The app uses [`oidc`](https://pub.dev/packages/oidc), which runs on Android and in browsers.
- In a browser, tokens stay in memory only, because flutter_secure_storage calls its browser storage [experimental](https://pub.dev/packages/flutter_secure_storage).
- Officer tools can now open on a phone, which is easily lost. The staff token is never stored, and a staff session ends after 30 minutes without activity.
- Both sign-ins now happen in the same browser. An earlier SMS sign-in must never replace the staff sign-in. This is tested before the first officer screen.
- Wide tables, such as reference data, need extra work in Flutter.
