# Workflow Calibration & Automation Control — Own BPW V4

**Status: DESIGN READY FOR CONTROLLED IMPLEMENTATION.**  
No customer-facing email, booking, payment, refund, supplier acceptance or public price is executed autonomously.

## 1. Source-of-truth architecture

| Data domain | Canonical record | Unique ID | Owner |
|---|---|---|---|
| Legal entity / licences | Legal Evidence Register | LEG-YYYY-NNN | Obik |
| Product / itinerary | Product Master | SKU | Obik; Datok technical review |
| Supplier | Supplier Master | SUP-DEST-NNN | Obik |
| Supplier request | RFQ Queue | RFQ-DEST-NNN | Obik |
| Supplier offer | Quote Log | QTE-DEST-NNN | Obik |
| Customer lead | CRM | LEAD-YYYY-NNN | Obik |
| Customer booking | Booking Register | BK-YYYY-NNN | Obik |
| Customer invoice/payment | Finance ledger | INV / PAY IDs | Obik |
| Trip delivery | Trip Run Sheet | TRIP-YYYY-NNN | Datok field / Obik back office |
| Incident / near miss | Incident Register | INC-YYYY-NNN | Datok + Obik |
| Brand asset | Brand Asset Register | ASSET-ID + version + SHA256 | Obik custodian |

Do not use a phone number, customer name or supplier name as a record ID. Do not reuse the supplier quote ID as a customer quote ID.

## 2. Controlled workflow

LEAD → QUALIFIED → PRODUCT_MATCH → SUPPLIER_CHECK → COSTED → OWNER_PRICE_APPROVAL → CUSTOMER_QUOTE_SENT → CUSTOMER_ACCEPTED → CONTRACT/INVOICE → PAYMENT_RECONCILED → SUPPLIERS_CONFIRMED → PRETRIP_RELEASE → DELIVERED → FINANCE_CLOSE → REVIEW

A stage transition is allowed only when all required fields/evidence exist. Failed validation creates a visible BLOCKED reason; it must never silently advance.

### Approval boundaries
- AI may classify, draft, compare, calculate, remind, summarise and flag missing evidence.
- Obik approves CV legal representations, customer price, quote, contract, deposit, payment recipient, supplier acceptance, cancellation/refund and public claims.
- Datok approves surf technical readiness and field arrangements within his competence.
- The named skipper, dive instructor/centre or fishing captain makes the technical go/no-go for that activity.
- No AI or automation may override a technical no-go or release a trip with a FAIL/NOT VERIFIED legal or safety gate.

## 3. Mandatory validation

- Required fields cannot be blank when moving to the next status.
- Blank price/cost = UNKNOWN, never zero.
- Zero is allowed only when an item is deliberately included, waived or not applicable, with note and evidence.
- Quote validity and currency must be checked before customer pricing.
- Every inclusion maps to one supplier or internal source line; duplicate-inclusion detection is required.
- Every invoice uses the verified CV identity and designated CV payment account.
- Every supplier payment matches verified supplier identity, written confirmation, approved invoice/receipt and due date.
- Customer payment reconciles to Booking ID, invoice and bank/merchant reference.
- Customer and supplier cancellation/refund terms must be compatible; mismatch blocks payment acceptance.
- Activity category, guest ability/certification and date must match supplier scope.
- Brand asset references must resolve to an approved version; never auto-edit a locked master.

## 4. Reliability and anti-bug patterns

1. **Idempotency:** the same email, payment reference, quote PDF or webhook must not create duplicate records. Use message ID, transaction ID, SHA-256 and stable record IDs.
2. **Append-only audit log:** record who, what, when, old value, new value, reason, evidence link and approval ID. Correct errors by adding a correction entry, not silently overwriting original evidence.
3. **Expiry:** set review dates for quotes, licences, insurance, crew competence and vessel evidence; expired items become EXPIRED/HOLD.
4. **Conflict detection:** if supplier, date, amount, currency, capacity or inclusions differ between message, PDF and spreadsheet, mark CONFLICT and request human review.
5. **Retry policy:** retry transient read-only checks with bounded backoff. Never blindly retry send, payment, refund, booking, create or delete because duplicate side effects may occur.
6. **Human confirmation:** show recipient, amount, currency, trip, supplier, date and contractual consequence before a consequential action.
7. **Manual fallback:** keep RFQ templates, phone contact log, printed manifest, emergency sheet and manual cash reconciliation.
8. **Backups:** weekly export CRM, finance, supplier and evidence registers; encrypt, restrict access and test restore.
9. **Least privilege:** integrations use minimum read/write access. Never store API tokens or passwords in spreadsheets or public repositories.
10. **Privacy:** collect only necessary customer data; limit access and retention; use consent and secure retention/deletion procedures.

## 5. Daily and weekly calibration

### Daily
- Review overdue P0 tasks, customer-response SLA, quote expiry and blocked legal/safety items.
- Send no more than five supplier contacts in one batch.
- Keep drafts as drafts until explicitly approved.
- Reconcile payments only against bank/merchant evidence.
- End the day with three next actions and visible blockers.

### Weekly
- Reconcile customer advances, refunds, supplier advances and bank balance.
- Check open quotes and upcoming expiry.
- Check licence, insurance, supplier and crew-document expiry.
- Review funnel, conversion and trip contribution.
- Review incidents, near-misses and customer complaints.
- Check backups and one restore sample.
- Review OSS/legal changes and affected documents.

## 6. Automation acceptance tests

Before production use, verify:
- Duplicate supplier email does not create two quote records.
- Expired quote blocks customer quotation.
- Missing cost remains UNKNOWN and blocks price approval.
- Supplier price mismatch between email and PDF creates CONFLICT.
- Booking cannot progress with incompatible supplier/customer cancellation terms.
- Payment with wrong payee or booking ID blocks reconciliation.
- No invoice/deposit step advances while seller-of-record/legal gate is not PASS.
- Technical surf/marine no-go cannot be overridden by AI or sales.
- Expired insurance/permit/competence blocks trip release.
- Restore test reproduces last saved CRM, quote and booking registers.
- Brand master hash remains unchanged after poster/export work.
- Automation failure leaves a visible manual-fallback task and never reports success falsely.

## 7. First automation release

Automate only intake, reminders, missing-field checks, quote-comparison drafts, expiry alerts and post-trip reporting at first. Payment, refund, final booking, supplier acceptance, contract signature and publication remain human-approved until at least ten controlled cases pass with no critical error.
