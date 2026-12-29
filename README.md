# CultivOS specifications

Product and technical specifications for [CultivOS](https://github.com/Ravindu56/CultivOS), an open-source operating system for the farm supply chain in Sri Lanka. This repository says what to build and why. The code repository holds the services and infrastructure. The Flutter app for all users has its own repository. Field evidence is kept in the private `CultivOS-Knowledge` repository and cited by ID, such as `C-021`.

| Start here | Content |
|---|---|
| [Product overview](product/overview.md) | Purpose, problem, users |
| [Positioning](product/positioning.md) | The problem, other services, the pitch, what we do not do |
| [How it decides](product/how-it-decides.md) | From field and market data to a recommendation |
| [Roadmap](product/roadmap.md) | Phases, slices and pilot gate |
| [Slice 1](product/slice-1.md) | The first feature in detail, with acceptance tests |
| [Slice 1b](product/slice-1b.md) | Real crop rules; built next |
| [Slice 2](product/slice-2.md) | Officer tools, kanna decisions and notices |
| [Slice 3](product/slice-3.md) | Buyers' needs and market signs for all nine crops |
| [Demo data](product/demo-data.md) | Invented farmers and plans for demonstrations and tests |
| [Architecture](architecture/overview.md) | Five services, technology stack, rules |
| [Slice 1 design](architecture/slice-1-design.md) | How the services work together, failure handling, tests |
| [Slice 2 design](architecture/slice-2-design.md) | Staff access, estimates, notices, officer workspace |
| [Data model](architecture/data-model.md) | Tables for Slice 1 |
| [Mobile app](architecture/mobile-app.md) | App structure, screens, map |
| [Mobile app releases](architecture/mobile-release.md) | Builds, signing, updates, crash reports |
| [UI and UX design](design/README.md) | Shared design rules, [farmer screens](design/mobile-app.md) and [screens for officers, buyers and administrators](design/web-portals.md); draft |
| [Authentication](architecture/authentication.md) | Token contract, roles, registration |
| [Events](architecture/events.md) | Kafka topics and delivery rules |
| [Quality targets](architecture/quality.md) | Performance, testing, security, privacy |
| [Service specs](services/) | Requirements for each service |
| [API contracts](api/README.md) | OpenAPI files |
| [Decision records](adr/README.md) | Accepted and proposed decisions |
| [Business analysis, 2026-12-29](reviews/2026-12-29-business-analysis.md) | Why the product moves towards the supply chain |
| [Design review, 2026-12-28](reviews/2026-12-28-design-review.md) | Findings behind the restructure |
| [Open questions](open-questions.md) | Decisions taken, and questions still open |

## How to change a spec

1. Change the spec here before or alongside the code change.
2. Link the spec pull request from the code pull request.
3. Add a decision record when the change alters a service boundary, a technology or a cross-service contract.
4. Refer to requirements by ID, for example `FLD-3`. Never reuse an ID.

When sources disagree, an accepted decision record wins, then the other specs here, then GitHub issues.

## Licence

MIT, the same as the code repository. See [LICENSE](LICENSE).
