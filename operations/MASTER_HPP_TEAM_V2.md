# Master HPP, Own-BPW Economics & Team Controls V2 — Historical Workbook Notes

> **Model update:** the chosen operating model is now the CV's own BPW under KBLI 2025 79121, not the earlier partner-BPW / agency-commission-only proposal. Use 04_FINANCE_HPP/OWN_BPW_CASHFLOW_REVENUE_MODEL_V4.md for customer cash, revenue recognition and seller-of-record rules. These HPP and team controls remain reusable.

## Cost model

All destinations use the same cost architecture, but each product has a separate route-cost sheet.

### Fixed cost per group
- Accommodation room rate × room count × nights.
- Ground transfer and local logistics.
- Boat charter × boat days/trips.
- Guide fee × guide days.
- Other confirmed group-level direct cost.
- Trip labour allocation.

### Variable cost per guest
- Ferry/air ticket.
- Board freight.
- Meals and drinking water.
- Activity/gear/tickets.
- Guest travel insurance.
- Other per-person costs.

### Price-floor formula

Price floor per guest = (direct HPP + contingency + CAC + overhead allocation) / (guest count × (1 − payment fee − target contribution margin)).

Contribution after cost is sales less direct HPP, contingency, payment fee, CAC and overhead allocation. It is not the same as net profit.

### Own-BPW economics

The CV is intended to contract with customers and sell its own package after legal release. Build source-linked HPP and calculate direct contribution after labour, guest insurance, contingency, payment fee, CAC, overhead and applicable tax. Customer advances and supplier advances are separate ledger items.

Gross-versus-net accounting presentation requires the accountant's principal-versus-agent assessment under the applicable PSAK, based on control of the promised service, fulfilment risk and pricing discretion. Do not use the old agency-commission-only assumption; do not automatically book gross package receipts without the accounting assessment.

## Model input control

- Blank means unknown.
- Zero means a component is included by a supplier or deliberately not applicable.
- Every manual input has a source/quote date/validity and responsible owner.
- Public competitor price is not supplier cost.
- Do not add flight, ferry, meals or accommodation twice if included in a supplier quote.
- For remote destinations, review cancellation and refund exposure against supplier terms, weather, ferry/flight risk and backups.

## Core team and responsibility

| Role | Work |
|---|---|
| Obik — owner/operations/back office/system | Business decisions, deed/OSS, contracts, seller of record, sales, CRM, quotation/HPP, cash control, AI/system, release gates and service recovery. |
| Datok — professional surf guide / trip lead | Surf assessment, safety briefing, spot coordination, headcount, guide coordination, guest experience and incident escalation. |
| Assistant guide | Guest handling, count, equipment, shore-side support and logistics as briefed. |
| Driver | Vehicle, passenger/board loading, route and transfer timing. |
| Cleaner | Housekeeping only if not included by the stay. |
| Helper | Luggage, gear, supplies, loading/unloading and setup. |

For scuba, boat navigation and fishing, a qualified technical provider retains command over their activity. Datok cannot substitute for an appropriately qualified instructor/skipper/captain.

### Workload limit
One complex trip at a time. If Obik is in the field, appoint a named back-office standby. Before simultaneous departures, appoint an alternate trip lead and independent booking/payment control.

## Labour-law control

Use current official 2027 provincial and local wage decisions for the actual work location. Do not rely on an old daily-rate conversion or classify a project worker as an independent vendor solely because payment is per day. The employment relationship, supervision, work pattern, worker rights, BPJS/THR, rest and local minimum wage require current HR/legal review.

## Release gates

Each product needs: verified CV legal status, dated suppliers, room inventory, transport chain, activity specialist, technical safety/insurance/emergency, sourced HPP, customer terms, named crew and pre-trip/incident flow. A blank gate is HOLD.
