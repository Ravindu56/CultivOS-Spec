# Product overview

CultivOS is an operating system for the farm supply chain in Sri Lanka. It joins farmers, field officers and buyers around one shared record of each crop, from the plan to the sale. Before a season starts, it shows a farmer three things together: what the land can grow, what others are planting and what buyers still need. Every figure shows where it comes from. The farmer decides.

The project owner agreed to this direction on 29 December 2026 ([decisions](../open-questions.md#decisions-for-the-new-direction)).

| Read next | Content |
|---|---|
| [Positioning](positioning.md) | The problem, other services and the pitch |
| [How it decides](how-it-decides.md) | Data, checks, figures and the order of crops |
| [Roadmap](roadmap.md) | What is built, and when |

## The problem

Farmers decide what to plant before anyone has added up the plans or asked the buyers. Some crops then flood the market while others run short.

- Farmers choose from experience and talk with neighbours. They have only a rough idea of what is planted elsewhere (`C-021`).
- Buyers' needs do not reach most farmers (`C-203`, `C-209`). Most vegetables arrive at the economic centres without an order (`C-211`).
- In 2026 rice sold below the control price after two large harvests (`C-215`), while the Maha maize harvest covered less than half of a year's need (`C-216`).
- Kanna meeting decisions do not reach everyone, because not all farmers attend (`C-020`).
- Repeating the same crop harms soil and yield (`C-017`), but farmers have few records to plan rotation.
- Field officers lack a shared record of farmers, fields and progress. Areas of crops other than paddy are mostly estimates (`C-113`).

## What "operating system" means here

| Part | In CultivOS |
|---|---|
| One shared record | The season record: one field, one crop, one season. It moves from planned to planted, harvested and sold |
| One app | Farmers, officers and buyers each have their own workspace in the same app and see the same figures |
| One set of rules | All nine crops go through the same steps and screens. Crops differ only in [settings](how-it-decides.md#one-rule-for-every-crop) |
| Each step feeds the next | Plans become area totals, totals meet buyers' requests, and harvest results improve the next advice |
| Other systems stay | State registers and market apps keep their job. CultivOS shows public state figures beside its own, with their source, and can pass totals on |

It does not mean that CultivOS does everything. [Positioning](positioning.md#what-cultivos-does-not-do) lists what stays outside.

## Stage

CultivOS is built and shown with test data first. A pilot with real farmers follows only after the [pilot gate](roadmap.md#pilot-gate).

## Users

| Role | Constant | Main use | From |
|---|---|---|---|
| Farmer | `FARMER` | Register fields, choose a crop, share a plan, offer the harvest | Slice 1 |
| Field officer | `FIELD_OFFICER` | Estimate crops, record kanna decisions, support farmers in assigned areas | Slice 2 |
| Trader | `TRADER` | State needs before the season and buy. Collectors, millers and feed makers use this role | Slice 3 |
| Retailer | `RETAILER` | State needs for shops and buy for resale | Slice 3 |
| Supplier | `SUPPLIER` | Offer seeds and other inputs | Phase 2 |
| Consumer | `CONSUMER` | Buy directly from farmers | Phase 2 |
| Regional manager | `REGIONAL_MANAGER` | Oversee officers, inputs and production in a region | Phase 3 |
| Super admin | `SUPER_ADMIN` | Operate the platform, set up officers and buyers, keep the reference data | Slice 2 |

## Field officers

The `FIELD_OFFICER` role has three types with different duties:

| Type | Duties | From |
|---|---|---|
| ARPA (Agricultural Research and Production Assistant) | Main contact for farmers; crop estimates, kanna decisions, field mapping | Slice 2 |
| Agriculture Instructor | Technical advice on crops, pests and soil | Slice 4 |
| Scheme officer | Water release dates in irrigation schemes | Slice 2, reading only |

## Constraints

- Most farm homes have at least one smartphone (`C-004`). A family member may use the app for the farmer, so screens must not assume the user is the farmer.
- About a quarter of surveyed paddy farmers have no smartphone (`C-105`). Officers and farmer organisations must be able to help them take part.
- Farmers use phones first. Many have weak connectivity. Phone is required; email is optional.
- Interfaces and messages support Sinhala (`si`), Tamil (`ta`) and English (`en`).
- Location is described by district, agrarian service area, and tank or scheme.
- One Flutter app serves every user, on Android and in a browser ([ADR-021](../adr/ADR-021-one-app-for-every-user.md)). On Android it must work offline and synchronise later.
