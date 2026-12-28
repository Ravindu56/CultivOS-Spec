# marketplace-service

Port 8085. Modules: market, payment. Phase 2. No code yet.

| ID | Requirement |
|---|---|
| MKT-1 | Let a verified farmer list harvested produce at a fixed price |
| MKT-2 | Let an officer verify a listing before it is published |
| MKT-3 | Search listings by crop, variety, price and district |
| MKT-4 | Place an order and publish `order.placed` |
| MKT-5 | Support auctions and negotiated prices after fixed-price sales work |
| PAY-1 | Take payment through a licensed provider; PayHere is the first candidate |
| PAY-2 | Keep an append-only record of payment status and provider references |
| PAY-3 | Handle repeated provider callbacks without recording a payment twice |
| PAY-4 | Publish `payment.completed` |

CultivOS never holds customer money. The wallet and escrow are out of scope under [ADR-010](../adr/ADR-010-licensed-payment-provider.md).
