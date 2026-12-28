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
| IDN-7 | Let farmers sign in with a one-time code by SMS | Spike, #32 |
| PRF-1 | Store preferred language and GN division | Language built |
| PRF-2 | Track identity verification as pending, verified or rejected | Planned |
| PRF-3 | Assign field officers to GN divisions | Planned |
| ADM-1 | Let a super admin suspend a user and change roles, with an audit record | Phase 3 |
