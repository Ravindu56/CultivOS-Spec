# Authentication and authorisation

## Target

WSO2 Identity Server signs users in and issues tokens ([ADR-001](../adr/ADR-001-wso2-identity-server.md)). Every service is an OAuth2 resource server. It validates tokens with cached public keys and does not call the identity provider for each request.

Today identity-service still issues its own tokens. Issues #30 and #31 in the code repository replace that.

## Access token contract

| Claim | Meaning |
|---|---|
| `iss` | Configured issuer |
| `sub` | Identity provider's user ID |
| `roles` | Role constants from the [product overview](../product/overview.md), for example `FARMER` |
| `preferred_language` | `en`, `si` or `ta` |
| `phone` | E.164 number, `+94` followed by nine digits |
| `exp`, `iat` | Expiry and issue time |

- Tokens are RS256-signed JWTs. Opaque access tokens are not allowed, because each would need a call to the identity provider.
- Services check signature, issuer, expiry and audience. The audience value is set during #30.
- Tokens do not carry field IDs. The list grows and becomes stale, so field-service checks ownership in its own data.
- Region is not in the contract. Add it only when a service needs it for authorisation.

## User ID mapping

`sub` is currently the local user UUID. After #31 it comes from the identity provider. identity-service must store that ID against its local profile, with a unique constraint. Whether other services store `sub` or the CultivOS user ID is an [open question](../open-questions.md).

## Registration

1. identity-service validates the request.
2. It creates the user in the identity provider through SCIM2 and assigns the role.
3. It stores the local profile and publishes `user.registered`.

If step 3 fails after step 2, the service must remove the remote user or finish the profile on retry. Repeating a request must not create a second user.

Self-registration must never grant an officer, manager or administrator role.
