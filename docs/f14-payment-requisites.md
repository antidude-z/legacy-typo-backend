# F14 payment request configuration and approval

The active payment report is XLS, not the archived inactive payment PDF.
Legal/bank values are report-specific configuration, not arbitrary bill-payer
catalog data: the legacy form uses two institutional treasury parties.

## Configure locally, then approve before rollout

An authorized report-settings operator opens **Шаблоны документов → Заявка на
оплату → Редактировать** and fills both parties' fields. Settings are stored in
the existing `report_params` table; no schema migration or automatic archived-bank
seed is used. Existing signatory parameters are unchanged.

For each `recipient_` and `payer_` prefix, configure these aliases:

| Suffix | Meaning |
|---|---|
| organization | Full organization name |
| beneficiary | Treasury recipient / payer name |
| personal_account | Personal account (л/с) |
| inn | INN |
| kpp | KPP |
| bank | Full bank name |
| bik | BIK |
| unified_treasury_account | Unified treasury account |
| treasury_account | Treasury account |
| address | Postal/legal address |

Values are plain text, including leading zeros and intentional newlines, limited
to 2000 characters per field. All 20 fields are submitted together by the settings
form. Saving twice updates existing active aliases; deleted parameters are not
revived. Duplicate active requisite aliases require operator reconciliation and
block saving/export rather than silently selecting an arbitrary bank account.
The existing scoped parameter editor also supports edits of individual values.

Missing/deleted/empty values are shown as `НЕ ЗАПОЛНЕНО`; an incomplete report is
prominently marked `НЕ ДЛЯ ОПЛАТЫ` and requires accounting review. A complete
configuration is **not proof of approval**. No test or application flag substitutes
for the accounting owner's independent confirmation of current bank data.

## Human rollout gate (not completed by the agent)

1. Obtain current organization, bank, account, tax and address details from the
   accounting owner; do not assume the archived template is current.
2. Verify both parties, all five signatory titles/names, bill date/number,
   department/customer, quantities, unit prices and total in a sample XLS.
3. Open and physically print using staff's office software. Confirm long names and
   addresses are fully readable and signatures fit. Spreadsheet paper/scaling
   settings remain F15, not established by cell-content tests.
4. Record approver, date and approved artifact/revision in the operational release
   record before using the report for payment. No production data was configured
   or approved during local F14 development.

## Repeatable local evidence

From the backend repository:

```text
.venv\Scripts\python.exe -W error -m unittest tests.test_payment_requisites tests.test_reports tests.test_report_golden_data tests.test_review_report_authorization -q
.venv\Scripts\python.exe -m scripts.qa.browser_local_qa f14-payment-requisites --reporter=line
```

These use guarded disposable SQLite and synthetic requisites. Browser acceptance
covers saving/reopening all fields and preserving input on forced validation
failure. Backend acceptance checks real-session settings authorization, no-write
reads/denials, GET/POST workbook text, missing/deleted/duplicate requisites,
leading-zero/multiline values, and existing financial/signatory regressions.