# identity-service

Port 8081. Modules: identity, profile, admin. See [authentication](../architecture/authentication.md).

| ID | Requirement | Status |
|---|---|---|
| IDN-1 | Store users, the eight roles and their assignments | Built |
| IDN-2 | Register a user with a unique `+94` phone number; return 409 for a duplicate | Built |
| IDN-3 | Create the user and role in the identity provider through SCIM2 | Planned, #31 |
| IDN-4 | Validate tokens from the configured issuer; return 401 for an invalid token and 403 for a wrong role | Planned, #31 |
| IDN-5 | Hold no signing keys or passwords after #31 | Planned, #31 |
| IDN-6 | Publish `user.registered` | Planned, #19 |
| IDN-8 | Accept registration without an email | Planned, #31 |
| IDN-9 | Give each user a CultivOS number for documents | Slice 1 |
| IDN-10 | Let only a super admin grant staff roles, with an audit record | Planned |
| IDN-7 | Let farmers sign in with a one-time code by SMS and no password | Slice 1, starts with #32 |
| PRF-1 | Store preferred language | Built |
| PRF-5 | Let a user change their name, language and email | Slice 1 |
| IDN-11 | Let a super admin move an account to a new phone number after checking the person, with a record | Before the pilot |
| PRF-2 | Track verification as unverified, pending, verified or rejected; an officer decides using the NIC | Phase 2 |
| PRF-4 | Store the NIC encrypted and detect duplicates | Phase 2 |
| IDN-12 | Require a password and an authenticator code for the officer and administration workspaces, also when the person is already signed in with an SMS code | Slice 2 |
| PRF-3 | Record the officer type and assign officers to ARPA divisions, tanks or schemes | Slice 2 |
| IDN-13 | Let a super admin set up a buyer after checking the organisation; buyers sign in with an SMS code | Slice 3 |
| PRF-6 | Keep the organisation, type, market and districts of a buyer | Slice 3 |
| ADM-1 | Let a super admin manage and suspend users from an administration screen | Phase 3 |

An unverified farmer can add fields, get recommendations and share plans. Orders that are paid through CultivOS require verification. The offers of Slice 4 do not, because buyer and farmer meet and pay outside CultivOS.
