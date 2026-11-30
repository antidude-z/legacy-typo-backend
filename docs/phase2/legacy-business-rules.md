# Phase 2: rules established from archived PHP

Source is the read-only workspace `legacy/` directory; no PHP runtime executed.

| Boundary | Source | Established rule | Limit |
|---|---|---|---|
| Effective prices | `legacy/app/Price.php`, `scopeActual` | Filter date <= request date and threshold <= quantity; order threshold descending then date descending | Legacy has no third key. User explicitly approved highest price-row ID as final tie-breaker on 2026-11-30 (SC06-D01); implemented after the two legacy priorities. |
| Currency rates | `legacy/app/Rate.php`, `Price::inCurrency` | Current conversion rate; price effective date does not select historical conversion rate | Persisted migrated calculations remain RUB-only; no mixed-unit snapshots. |
| Payments | `legacy/app/Http/Controllers/PaymentController.php`, store/update | Signed amount assigned directly; no cap at bill amount, no automatic paid/closed/filed change | Signed adjustment is migration compatibility, not an invented banking refund workflow. Backend rejects malformed/nonfinite/excess precision values. |
| Payroll margin | `legacy/app/Http/Controllers/PayrollController.php`, edit/create | `(sale - materials - works - contractors) * percent / 100`, no nonnegative clamp | Existing F10 correction intentionally avoids legacy update's contractor omission and repeated compilation-material duplication. Negative commissions are preserved. |
| Paid payroll reopening | same controller, update; `legacy/resources/views/payrolls/edit.blade.php` | Status selector/save remain usable when paid; money inputs disabled. Update changes status even when previously paid, ignores salary/percent edits until draft | Rework requires existing explicit payroll-edit permission. Only deliberate status transition permits later draft refresh; reads/exports do not reopen. Additional approval/audit policy cannot be inferred from PHP. |
| Eligibility | PayrollController edit/create | Manager match; live order and bill; paid+closed+filed; globally unassigned orders, including backlog | No date-only exclusion; paid snapshots are not silently reconciled. |
| Historical editing | OrderController update and BlankController update | Archived paths save full forms and contain no equivalent new scalar validation contract | Preserve unchanged imported values; validate changed/new values. This is preservation hardening, not permission to create new malformed records. |
| Deleted parents | legacy Eloquent SoftDeletes and child controllers; migrated security contract | Child cannot bypass parent context; dedicated domain and lifecycle gates remain authoritative | Security containment intentionally stronger than authentication-only legacy handlers. |

## Not derivable from archived code

- A deterministic winner for exact price date/threshold ties cannot be inferred
  from PHP. This gap was resolved separately by explicit user approval on
  2026-11-30: highest price-row ID wins. SQL access order was not used as policy.
- Approval of current banking requisites, physical printing, production TLS,
  deployed staff inventory or operational engine conversion/recovery.
- A requirement for irreversible paid payroll, separate reopening approvers, or
  a particular new audit workflow. The archived service explicitly permits status
  reopening; the current edit grant controls this migration behavior.

These distinctions must remain explicit in scenario reports; local passing tests
do not authorize business policy changes or production cutover.