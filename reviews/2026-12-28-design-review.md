# Design review, 2026-12-28

> The questions this review raised were answered the same day. See [open questions](../open-questions.md) for the outcomes.

## Conclusion

The core choices suit the product: a code monorepo, PostgreSQL with PostGIS, standard OAuth2 tokens and a separate Python AI service. The main problem was scope. Twelve services and three WSO2 products were planned for one developer, while one service existed. The design now has five services, and later-phase products wait until a feature needs them.

This review covered the code, decision records, issues, two Notion pages and the implementation plan. Nothing was load-tested, and WSO2 Identity Server was not run.

## Decisions

| Decision | Verdict | Reason |
|---|---|---|
| Code monorepo | Keep | Suits one developer and shared contracts |
| 12 microservices | Changed to five | [ADR-006](../adr/ADR-006-five-deployable-services.md) |
| WSO2 Identity Server | Keep | Fits the identity needs. It is heavy, so the Keycloak profile in ADR-001 must exist; it does not yet |
| WSO2 API Manager | Wait | No external API needs it. Let spike #34 measure its cost first |
| WSO2 Micro Integrator | Wait | No use before CROPIX access |
| Kafka | Keep, use lightly | Suits cross-service events. Calls inside a service do not need it |
| OpenSearch | Wait | Start with PostgreSQL search. Check Sinhala and Tamil support before adopting |
| MLflow and Triton | Wait | FastAPI can serve a Random Forest directly |
| MongoDB, Spark, Elasticsearch | Not used | In the old plan only; PostgreSQL covers current needs |
| Field IDs in tokens | Rejected | They become stale and make tokens grow |
| Vector clocks for offline sync | Rejected | A version number detects the same conflicts more simply |

## Problems found

| # | Problem | Action |
|---|---|---|
| 1 | Farmers have no email, but email is mandatory in the schema and registration | Open question 1 |
| 2 | Token `sub` changes meaning when WSO2 issues tokens | Open question 2 |
| 3 | Login ignores `users.status`, so a suspended user can still sign in | Enforce in the identity provider in #30 and #31 |
| 4 | Unknown users are checked against a cost-10 BCrypt hash, while real passwords use cost 12. The timing difference can reveal whether an account exists | Removed with local login in #31; fix sooner if login is deployed |
| 5 | Refresh tokens cannot be revoked and are not rotated | Replaced by #31 |
| 6 | Issue #33 asks for PostGIS 16-3.4, but the compose file uses 17-3.5 | Use 17-3.5 |
| 7 | Sources disagree on Phase 1 scope, event names and object storage | Settled in these specs, with storage proposed in ADR-008 |
| 8 | ADR-002 describes a gateway scaffold that does not exist | Correction added |
| 9 | Phases 1 and 2 have the same due date | Open question 3 |
| 10 | Two records were numbered 1 | Monorepo record is now ADR-000 |

## Order of work

1. Finish #30, including the Keycloak profile.
2. Complete #31 and #33.
3. Build the [first slice](../product/roadmap.md#phase-1-from-plan-to-sale) through field-service, ai-crop-service and cultivation-service.
