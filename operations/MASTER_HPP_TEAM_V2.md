# Master HPP, Agency Economics & Team Controls V2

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
- Insurance.
- Other per-person costs.

### Price-floor formula (operator model)

`Price floor per guest = (direct HPP + contingency + CAC + overhead allocation) / (guest count × (1 − payment fee − target contribution margin))`

Contribution after cost is sales less direct HPP, contingency, payment fee, CAC and overhead allocation. It is not the same as net profit.

### Agency model — separate economics

If a BPW is the seller of record, Ujung Sumatra must not record the gross package value as its own revenue merely because it generated the lead or helped coordinate. Ujung's income is the written agency commission/fee, less its service cost, CAC and allocated overhead. Use the **Agency Economics** worksheet separately from operator costing.

## Model input control

- Blank means unknown.
- Zero means a component is included by a supplier or deliberately not applicable.
- Every manual input has a source/quote date/validity and responsible owner outside the spreadsheet.
- Do not use public competitor price as supplier cost.
- Do not add flight, ferry, meals or accommodation twice when a resort/ground operator's rate already includes them.
- For remote destinations, reserve and cancellation exposure should be reviewed against actual supplier terms, weather, ferry/flight risk and backup availability.

## Core team and responsibility

| Role | Work |
|---|---|
| Obik — owner/operations/back office/system | Business decisions, legal partner path, seller of record, sales, CRM, quotation/HPP, cash control, AI/system operation, partner terms, release gates and service recovery. |
| Datok — professional surf guide / trip lead | Surf assessment, surf safety briefing, route/spot coordination, headcount, guide coordination, guest experience, incident escalation and post-trip report. |
| Assistant guide | Guest handling, count, equipment, shore-side support and logistics as briefed. |
| Driver | Vehicle, passenger/board loading, route and transfer timing. |
| Cleaner | Housekeeping only if not included by the stay. |
| Helper | Luggage, gear, supplies, loading/unloading and setup. |

For scuba, boat navigation and fishing, a qualified technical provider retains command over their activity. Datok can be overall trip lead but cannot substitute for an appropriately qualified instructor/skipper/captain.

### RACI highlights
- Obik: accountable for commercial approval, quote, HPP, customer terms, payment and refunds.
- Datok: accountable for surfing technical decisions and overall field trip coordination.
- Skipper/dive professional/fishing captain: accountable for technical activity safety within their scope.
- Project crew: support only within briefing and demonstrated competence.

### Workload limit
Start with one complex trip at a time. If Obik is in the field, appoint a named back-office standby. Before running simultaneous departures, appoint an alternate trip lead and independent booking/payment control.

## Day-rate and labour-law control

UMP Aceh 2027 is reported at Rp4,197,134/month. The reference daily equivalents under PP 36/2021 Article 17 are approximately:
- Rp167,885/day for a six-day workweek (monthly minimum divided by 25).
- Rp199,864/day for a five-day workweek (monthly minimum divided by 21).

These are reference conversions only. The actual applicable monthly floor may be a higher UMK/UMSP/UMSK in the work location or applicable sector. Banda Aceh had a 2026 UMK of Rp4,162,965, above the 2026 UMP; the 2027 local decision must be checked before setting a 2027 rate.

PP 35/2021 Article 10 allows daily work agreements for variable work/time/volume paid by attendance, generally under 21 days in a month. Working 21 days or more in each of three consecutive months causes the daily agreement to cease and the employment relationship to become PKWTT by law. Article 11 requires a written daily agreement. Worker rights, THR, leave/rest, BPJS/social security and minimum wage obligations still require review.

Do not call a person a vendor just because payment is per project/day. Classify the actual relationship based on control, independence, integration, tools, schedule and business risk. Use HR/legal review and confirm local 2027 UMK/UMSP/UMSK.

## Labour record to complete for every project worker
- Name and actual work location.
- True relationship model / contract form.
- Workdays this month and consecutive months at 21+ days.
- Agreed rate, work week system and applicable local minimum wage.
- Written agreement or supplier contract reference.
- BPJS/THR/leave and incident/safety briefing review.
- Named supervisor and payment evidence.

The spreadsheet's **Labour Compliance** tab is a checklist; it does not make a legal determination.

## Release gates

Each product needs: legal seller-of-record, dated suppliers, room inventory, transport chain, activity specialist, technical safety/insurance/emergency, sourced HPP, customer terms, named crew and pre-trip/incident flow. A blank gate is HOLD.