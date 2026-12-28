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
| `exp`, `iat` | Expiry and issue time |

- Tokens are RS256-signed JWTs. Opaque access tokens are not allowed, because each would need a call to the identity provider.
- Services check signature, issuer, expiry and audience. Every service expects the audience `cultivos-api`, so ai-crop-service can pass a farmer's token to field-service. #30 configures it.
- Tokens do not carry field IDs. The list grows and becomes stale, so field-service checks ownership in its own data.
- Region is not in the contract. Add it only when a service needs it for authorisation.

## Sign-in

Farmers sign in with their phone number and an SMS code. There is no password. [Slice 1](../product/slice-1.md#sign-in) has the rules. Staff sign-in is decided before Slice 2, and administrators need a second factor before the pilot.

## User IDs

Services identify a user by `cultivos_id`, never by `sub`, phone or email. identity-service links `sub` to the local profile with a unique constraint. [ADR-009](../adr/ADR-009-user-identifiers.md) defines all identifiers.

Today `sub` holds the local user UUID. #31 moves that value to `cultivos_id`.

## Registration

1. identity-service validates the request. Phone is required and email is optional. It then creates the CultivOS user ID.
2. It creates the user in the identity provider through SCIM2, including that ID, and assigns the role.
3. It stores the local profile and publishes `user.registered`.

If step 3 fails after step 2, the service must remove the remote user or finish the profile on retry. Repeating a request must not create a second user.

Self-registration creates a farmer. Only a super admin can grant the field officer, regional manager or super admin role, and each grant is recorded.

The first super admin is created during setup, not through the API.
