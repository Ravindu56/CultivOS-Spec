# Architecture

## Services

CultivOS has five deployable services ([ADR-006](../adr/ADR-006-five-deployable-services.md)). Each contains modules that match a business area.

| Service | Port | Modules | Database | Stack | Phase |
|---|---|---|---|---|---|
| [identity-service](../services/identity-service.md) | 8081 | identity, profile, admin | `cultivos_identity` | Spring Boot | 1; admin 3 |
| [field-service](../services/field-service.md) | 8082 | registry, gis | `cultivos_field` | Spring Boot, PostGIS | 1; gis 2 |
| [ai-crop-service](../services/ai-crop-service.md) | 8083 | recommendation | `cultivos_ai_crop` | FastAPI | 1 |
| [cultivation-service](../services/cultivation-service.md) | 8084 | cultivation, notification, resource | `cultivos_cultivation` | Spring Boot | 1; resource 2 |
| [marketplace-service](../services/marketplace-service.md) | 8085 | market, payment | `cultivos_marketplace` | Spring Boot | market from [Slice 3](../adr/ADR-020-buyers-in-phase-1.md); payment 2 |

Reporting has no service yet. Its placement is decided in Phase 3, when its data needs are known.

### How they share one season

The services meet in two shared objects ([ADR-018](../adr/ADR-018-season-record.md)):

```mermaid
flowchart LR
  F[field-service<br/>the field] --> A
  A[ai-crop-service<br/>suitability, order, reasons] --> C
  C[cultivation-service<br/>season record: plan, planted, harvested, sold] -->|area totals, covered need| M
  M[marketplace-service<br/>buyer requests, reference data, market signs] -->|signs| A
```

A plan stays in cultivation-service until the farmer makes an offer. The other services see totals and steps.

## Repositories

| Repository | Content |
|---|---|
| `CultivOS` | Backend services and infrastructure |
| `CultivOS-Mobile` | The one app for every user, for Android and browsers ([ADR-021](../adr/ADR-021-one-app-for-every-user.md)) |
| `CultivOS-Knowledge` (private) | Field notes, sources and farming facts |
| `CultivOS-Spec` | Specifications, API contracts and decision records |

## Rules

1. A service never reads another service's database. It uses an API or an event.
2. Each module has its own PostgreSQL schema and calls other modules only through their public interface. An automated architecture test must enforce this once a service has two modules.
3. Services validate tokens locally against a configurable issuer. They contain no code specific to WSO2 or Keycloak.
4. A gateway contains no business logic.
5. Fallback products are switched by configuration, never by forked code.
6. Schema changes use Flyway, or Alembic in ai-crop-service. Hibernate only validates.

## Technology

| Layer | Choice | When | Fallback |
|---|---|---|---|
| Identity | WSO2 Identity Server 7.1.0 | Phase 1 | Keycloak 26.8.x, also used for daily development |
| Services | Java 21, Spring Boot, Maven | Phase 1 | None |
| AI | Python 3.11, FastAPI, scikit-learn | Phase 1 | None |
| Data | PostgreSQL 17 with PostGIS 3.5, Redis 7 | Phase 1 | None |
| Object storage | S3-compatible; see [ADR-008](../adr/ADR-008-rustfs-object-storage.md) | Phase 1 | Any S3 store |
| Events | Kafka 4.3 in KRaft mode | Phase 1 | None |
| Telemetry | OpenTelemetry, Prometheus, Grafana | Phase 1 | Jaeger for traces |
| Gateway | WSO2 API Manager 4.5.0 | Phase 2, after spike #34 | APISIX or Spring Cloud Gateway |
| Maps | GeoServer | Phase 2 | QGIS Server |
| Search | OpenSearch 3.x | Phase 2, when PostgreSQL search is not enough | PostgreSQL full-text search |
| Government integration | WSO2 Micro Integrator 4.4.0 | Optional in Phase 3, only if data is exchanged with state systems | Apache Camel |
| Model tracking and serving | MLflow, Triton | Phase 3, when a model needs them | Serve in FastAPI |
| Edge proxy | NGINX on port 8000 | Phase 1 | Replaced by the gateway |
| Client | Flutter, for Android and browsers | Phase 1 onwards | None |
| Deployment | Docker Compose on a laptop now; Kubernetes, Helm and Argo CD later | Hosting before the pilot | None |

The older implementation plan also names Gradle, MongoDB, Zookeeper, Elasticsearch, the ELK stack and Spark. They are not part of the stack. Flexible data uses PostgreSQL `JSONB`.
