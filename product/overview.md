# Product overview

CultivOS gives farmers the bigger picture: what others are planting, what suits their land, likely prices and weather risk. It connects farmers, field officers, input suppliers and buyers in Sri Lanka. It covers the cycle from registering a field, through choosing and growing a crop, to selling the harvest.

## Problems it addresses

- Farmers choose crops from experience and talk with neighbours. They have only a rough idea of what is planted elsewhere (`C-021`), which contributes to gluts and price swings.
- Repeating the same crop harms soil and yield (`C-017`), but farmers have few records to plan rotation.
- Kanna meeting decisions do not reach everyone, because not all farmers attend (`C-020`).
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

## Field officers

The `FIELD_OFFICER` role has three types with different duties:

| Type | Duties | From |
|---|---|---|
| ARPA (Agricultural Research and Production Assistant) | Main contact for farmers; crop estimates, kanna decisions, field mapping | Slice 2 |
| Agriculture Instructor | Technical advice on crops, pests and soil | Slice 4 |
| Scheme officer | Water release dates in irrigation schemes | Slice 2, reading only |

## Constraints

- Most farm homes have at least one smartphone (`C-004`). A family member may use the app for the farmer, so screens must not assume the user is the farmer.
- Farmers use phones first. Many have weak connectivity. Phone is required; email is optional.
- Interfaces and messages support Sinhala (`si`), Tamil (`ta`) and English (`en`).
- Location is described by district, agrarian service area, and tank or scheme.
- The Flutter app must work offline and synchronise later. The React portal serves officers, traders and administrators.
