# Authentication and authorisation

## Target

WSO2 Identity Server signs users in and issues tokens ([ADR-001](../adr/ADR-001-wso2-identity-server.md)). Every service is an OAuth2 resource server. It validates tokens with cached public keys and does not call the identity provider for each request.

Today identity-service still issues its own tokens. Issues #30 and #31 in the code repository replace that.

## Access token contract

| Claim | Meaning |
|---|---|
| `iss` | Configured issuer |
| `sub` | Identity provider's user ID; used only by identity-service |
| `cultivos_id` | CultivOS user ID, a UUID; every service uses this |
| `roles` | Role constants from the [product overview](../product/overview.md), for example `FARMER` |
| `preferred_language` | `en`, `si` or `ta` |
| `phone` | E.164 number, `+94` followed by nine digits |
| `azp` | Client that asked for the token; staff endpoints accept only the staff client |
| `exp`, `iat` | Expiry and issue time |

- Tokens are RS256-signed JWTs. Opaque access tokens are not allowed, because each would need a call to the identity provider.
- Services check signature, issuer, expiry and audience. Every service expects the audience `cultivos-api`, so one service can pass a farmer's token to another. #30 configures it.
- Tokens do not carry field IDs. The list grows and becomes stale, so field-service checks ownership in its own data.
- Region is not in the contract. Add it only when a service needs it for authorisation.

## Sign-in

Farmers sign in with their phone number and an SMS code. There is no password. [Slice 1](../product/slice-1.md#sign-in) has the rules. Buyers sign in the same way ([ADR-020](../adr/ADR-020-buyers-in-phase-1.md)). Staff also need a password and an authenticator code to open the officer or administration workspace ([ADR-016](../adr/ADR-016-staff-sign-in.md), [ADR-021](../adr/ADR-021-one-app-for-every-user.md)). The app uses a separate client of the identity provider for each kind of sign-in.

## User IDs

Services identify a user by `cultivos_id`, never by `sub`, phone or email. identity-service links `sub` to the local profile with a unique constraint. [ADR-009](../adr/ADR-009-user-identifiers.md) defines all identifiers.

Today `sub` holds the local user UUID. #31 moves that value to `cultivos_id`.

## Registration

identity-service saves the user locally, creates the account in the identity provider through SCIM2, then publishes `user.registered`. An interrupted registration resumes, so repeating it never creates a second user. The [Slice 1 design](slice-1-design.md#registration) has the steps.

Self-registration creates a farmer. Only a super admin can grant the field officer, regional manager or super admin role, and each grant is recorded.

The first super admin is created during setup, not through the API.

## Lost phone or changed number

The phone number is the only way to sign in, so losing it can mean losing the account.

| Situation | What happens |
|---|---|
| Lost phone, same number | Get a replacement SIM from the operator, then sign in on the new phone. The old phone stays signed in for up to 30 days unless its session is ended |
| New number, old number still works | Prove both numbers: sign in again with the old one, then enter a code sent to the new one |
| New number, old number lost | An officer checks the person face to face. A super admin then moves the account and gives a reason |
| Operator gives an old number to someone else | That person could sign in to the previous owner's account. See the rules below |

Rules for moving an account:

- The CultivOS ID and number stay the same, so fields and plans are kept. Only the sign-in number changes.
- The CultivOS number is not proof of identity.
- All sessions end, and a message goes to both numbers.
- If the new number already has an account, stop. Accounts are never merged.
- Every move is recorded: who asked, who checked, who approved, when and why. Two different staff members are needed.
- After 12 months without a sign-in, an SMS code alone is not enough. The person is checked as for a lost number, so a reissued number does not open an old account.

**Slice 1** only explains this on the sign-in help screen. Test users can be reset. The moves are built before the pilot, because they need staff accounts and a real SMS provider.

**Both identity providers must allow the change.** Keycloak refuses to change a user name through SCIM by default. With the realm setting `editUsernameAllowed` on, the change works (tested on 26.8.2). WSO2 is not tested. If its user names cannot change, use the CultivOS ID as the user name and the phone as a separate sign-in attribute. #32 must settle this before #31 stores phone numbers as user names.
