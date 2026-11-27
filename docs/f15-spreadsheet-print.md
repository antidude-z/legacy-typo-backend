# F15 spreadsheet printing contract

Active report spreadsheets are BIFF8 **XLS**, not XLSX. Unsupported historical
`kind=xlsx` definitions are not advertised as available and return 501 rather than
mislabeling XLS bytes. Use the supported XLS report definition; no catalog is
silently rewritten by a read/export. The settings screen has no file-kind editor.

## Print settings

Economy (including wide), design work-order and payment request use the saved
report's A3/A4 paper size and portrait/landscape orientation. Each sheet fits to
one page wide and unlimited pages high, matching the legacy controller. Margins
are 0.75 inch top/bottom and 0.5 inch left/right. Footer includes page/total pages.
The print area is A1:H(last populated row), including notes/totals/signatories.

Repeated rows are deliberately report-specific:

- Economy: report identity and order context (rows 1–4). Section-specific column
  headings remain in the content, since material/wide sections have different
  columns and repeating a first-section heading would be misleading.
- Design: document title (row 1); the later checklist has different columns from
  the production table, so no one table heading is repeated over all sections.
- Payment: the work-table column heading, located dynamically after the legal
  block. Long bills do not repeat all legal text or approval signatures on every
  continuation page.

Payroll export is not report-catalog-driven and has no saved Report paper or
orientation setting. This change does not invent a payroll settings contract.

## Implementation boundary

`app/spreadsheet_print.py` contains the shared settings and a narrow xlwt subclass.
xlwt exposes paper/scaling properties but not print-area/repeating-row names.
The subclass adds BIFF8 built-in sheet-local `Print_Area` and `Print_Titles` NAME
records to its existing internal Link Table before offsets are calculated. It
does not patch installed packages, change cell values, add external links, or
post-process compound-file offsets. Its private xlwt integration is intentional
and must be revalidated on any xlwt upgrade.

Tests use xlrd to evaluate those names, including multiple sheets and repeated
save, and independently parse emitted SETUP, WSBOOL and margin records. They
check all A3/A4 × portrait/landscape combinations across the four report variants,
including a long payment fixture. Route tests save settings and inspect the next
export rather than only invoking the helper.

## Required staff acceptance (not completed automatically)

Open representative short/long economy, wide, design and payment XLS files in
the office software actually used by staff. Change A3 landscape to A4 portrait
in report settings and export again. Check print preview honors paper/orientation,
fits all columns without horizontal continuation pages, repeats intended headers,
includes final totals/signatures, and keeps text readable. Print both samples and
record software/version, approver and artifact revision. Width-fit can make very
wide content small; automated BIFF metadata checks are not physical-print approval.
Current payment requisites still require the separate F14 accounting approval.