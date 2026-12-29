# marketplace-service

Port 8085. Modules: market, payment. No code yet. The market module starts in [Slice 3](../product/slice-3.md) ([ADR-020](../adr/ADR-020-buyers-in-phase-1.md)). The payment module follows in Phase 2.

| ID | Requirement | When |
|---|---|---|
| MKT-6 | Let a buyer make a firm request before the season: crop, amount, districts, months, quality and price terms | Slice 3 |
| MKT-13 | Let a trader give a usual weekly amount for each crop, month and market. Show only the market total and the names, from three traders on, and renew both only after three new or changed amounts | Slice 3 |
| MKT-7 | Keep reference data with source and date: usual area and yield, prices, cost and return, national need, import and price rules, season outlook | Slice 3 |
| MKT-8 | Work out the market signs for each crop and district every night, by season or by harvest month as the crop's setting says | Slice 3 |
| MKT-9 | Show farmers, officers and buyers the same totals from the same moment | Slice 3 |
| MKT-10 | Replay the signs of past seasons and report how often each was right | Slice 3 |
| MKT-11 | Let a farmer offer a harvest to a buyer, and record the agreed sale without handling money | Slice 4 |
| MKT-12 | Show how much of earlier requests a buyer really bought | Slice 4 |
| MKT-1 | Let a verified farmer list harvested produce at a fixed price | Phase 2 |
| MKT-2 | Let an officer verify a listing before it is published | Phase 2 |
| MKT-3 | Search listings by crop, variety, price and district | Phase 2 |
| MKT-4 | Place an order and publish `order.placed` | Phase 2 |
| MKT-5 | Support auctions and negotiated prices after fixed-price sales work | Phase 2 |
| PAY-1 | Take payment through a licensed provider; PayHere is the first candidate | Phase 2 |
| PAY-2 | Keep an append-only record of payment status and provider references | Phase 2 |
| PAY-3 | Handle repeated provider callbacks without recording a payment twice | Phase 2 |
| PAY-4 | Publish `payment.completed` | Phase 2 |

## What it must not show

- The usual amount of a single trader, to anyone but that trader.

## What it must not hold

- A farmer's plan, field or CultivOS ID, before the farmer makes an offer. cultivation-service sends only how much of a request is covered.
- Customer money. The wallet and escrow are out of scope under [ADR-010](../adr/ADR-010-licensed-payment-provider.md).
