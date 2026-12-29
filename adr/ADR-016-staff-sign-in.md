# ADR-016: Staff Sign-In

**Status:** Accepted, amended by [ADR-020](ADR-020-buyers-in-phase-1.md) and [ADR-021](ADR-021-one-app-for-every-user.md) · **Date:** 2026-12-28

## Context

Officers can message every farmer under a tank and see field boundaries. Farmers sign in with an SMS code only, and phone numbers can be stolen or reissued. One person can be both farmer and officer.

## Decision

- Staff sign in to the web portal with a password and a code from an authenticator app. This covers every role except farmer and buyers.
- One person has one account. The portal and the app are separate clients of the identity provider, each with its own sign-in steps.
- Staff endpoints accept only tokens issued to the portal client.
- The identity provider holds passwords and authenticator secrets. CultivOS services never see them.
- Staff must have an email address, used for the setup link. ARPAs have one, according to the project owner.

## Alternatives

- **SMS code only:** one stolen SIM would open an officer's account.
- **Password and SMS code:** costs money for each sign-in and can be tested only on WSO2.
- **Separate staff accounts:** clearer, but a phone number can belong to only one account.

## Consequences

- An officer who uses the farmer app cannot use officer tools there.
- Both identity providers must support different sign-in steps for each client. This is not tested yet.
- Lost authenticators need a reset process.
