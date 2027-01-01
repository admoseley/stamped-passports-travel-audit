<!-- Maintainer: keep this resource aligned with SKILL.md and the two output templates. Bracketed template fields are intentionally filled per trip. -->

# Fee classification and reconciliation

Keep independent fields for obligation, inclusion, certainty and payment timing. A required local tax can be both mandatory and paid locally; "paid locally" does not mean optional.

| Dimension | Values |
|---|---|
| Obligation | mandatory / optional / discretionary |
| Inclusion | package / standalone / excluded / unknown |
| Certainty | confirmed / quoted / estimated / unknown |
| Payment | prepaid / due before travel / paid locally / unknown |

Each line needs ID, description, supplier, amount (null if unknown), currency, unit basis, quantity, party coverage, taxes/fees, extended total, package parent if included, source and checked date, quote expiry, refund terms and status. Zero is only an evidenced free/included amount, never a substitute for unknown. Package child amounts may be informational but never summed again.

For one currency: known mandatory total = package base + mandatory standalone known amounts. State how much is quoted versus estimated. An all-in total is only defensible when every mandatory cost is known and comparable. Otherwise show "known mandatory subtotal + unresolved mandatory costs". Optional selections and discretionary allowances stay separate; show an alternative selected total only with its selections clear. Deposits/balances are payment stages, not additional trip costs.

Do not add amounts across currencies. Show separate currency subtotals or a dated FX conversion with rate source, rounding and card/FX assumptions, labeling the result an estimate. Reconcile old to revised totals with additions/removals. Include baggage, seat selection if required, resort/destination taxes, transfer gaps, gratuity/service charges, excursion transport and insurance as applicable. Never assume all-inclusive covers every restaurant, premium drink, room service, spa, local tax or tip.

Fictional teaching example, not a live quote: package 3,000.00 USD + activity 200.00 USD = 3,200.00 USD for the stated party. A missing hotel-to-meeting-point transfer keeps the final trip cost unresolved. These invented amounts establish no supplier or property inclusions.
