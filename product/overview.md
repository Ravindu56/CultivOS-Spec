# Product overview

CultivOS connects farmers, field officers, input suppliers and buyers in Sri Lanka. It covers the cycle from registering a field, through choosing and growing a crop, to selling the harvest.

## Problems it addresses

- Farmers choose crops without soil-based advice or a view of what others nearby are planting, which contributes to gluts.
- Field officers lack a shared record of farmers, fields and cultivation progress.
- Farmers have limited direct access to buyers.
- Planners lack timely production data by crop and district.

## Stage

CultivOS is built and shown with test data first. A pilot with real farmers follows only after the [pilot gate](roadmap.md#pilot-gate).

## Users

| Role | Constant | Main use |
|---|---|---|
| Farmer | `FARMER` | Register fields, get recommendations, track cultivation, sell produce |
| Field officer | `FIELD_OFFICER` | Support and verify farmers in assigned Grama Niladhari (GN) divisions |
| Regional manager | `REGIONAL_MANAGER` | Oversee officers, inputs and production in a region |
| Trader | `TRADER` | Buy produce, place bids |
| Retailer | `RETAILER` | Buy produce for resale |
| Consumer | `CONSUMER` | Buy directly from farmers |
| Supplier | `SUPPLIER` | Offer seeds and other inputs |
| Super admin | `SUPER_ADMIN` | Operate the platform |

## Constraints

- Farmers use phones first. Many have weak connectivity. Phone is required; email is optional.
- Interfaces and messages support Sinhala (`si`), Tamil (`ta`) and English (`en`).
- The GN division is the basic unit of location.
- The Flutter app must work offline and synchronise later. The React portal serves officers, traders and administrators.
