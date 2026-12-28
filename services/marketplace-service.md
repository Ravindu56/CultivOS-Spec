# marketplace-service

Port 8085. Modules: market, payment. Phase 2. No code yet.

| ID | Requirement |
|---|---|
| MKT-1 | Let a farmer list harvested produce at a fixed price |
| MKT-2 | Let an officer verify a listing before it is published |
| MKT-3 | Search listings by crop, variety, price and district |
| MKT-4 | Place an order and publish `order.placed` |
| MKT-5 | Support auctions and negotiated prices after fixed-price sales work |
| PAY-1 | Take payment through a licensed provider; PayHere and eZ Cash are candidates |
| PAY-2 | Keep a double-entry ledger that is only ever appended to |
| PAY-3 | Handle repeated provider callbacks without charging or crediting twice |
| PAY-4 | Publish `payment.completed` |

The plan includes a stored-value wallet and escrow. Holding customer funds may need approval from the Central Bank of Sri Lanka. Do not build either before getting legal advice.
