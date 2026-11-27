"""BIFF8 report printing, including the defined names absent from xlwt's API.

Keep the private xlwt Link Table extension confined here. Serialized metadata is
covered by xlrd name evaluation and raw SETUP/WSBOOL regression assertions.
"""
from struct import pack

from fastapi import HTTPException
import xlwt


class ReportWorkbook(xlwt.Workbook):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._print_names = []

    def set_print_ranges(self, sheet, last_row, last_column, repeat_rows):
        index = self.sheet_index(sheet.name)
        # Register an internal sheet reference through xlwt's formula machinery.
        quoted = sheet.name.replace("'", "''")
        self.add_sheet_reference(xlwt.Formula(f"'{quoted}'!$A$1"))
        reference = (self._ownbook_supbookx, index, index)
        extern_index = self._Workbook__sheet_refs[reference]
        self._print_names = [entry for entry in self._print_names if entry[0] != index]
        for builtin, bounds in ((6, (0, last_row, 0, last_column)),
                                (7, (repeat_rows[0], repeat_rows[1], 0, 255))):
            self._print_names.append((index, builtin, extern_index, bounds))

    def _Workbook__all_links_rec(self):
        links = super()._Workbook__all_links_rec()
        for index, builtin, extern_index, bounds in self._print_names:
            # NAME: built-in flag, sheet-local scope, compressed one-byte name.
            # ptgArea3d uses absolute row/column bounds (no relative flag bits).
            formula = pack('<B5H', 0x3B, extern_index, *bounds)
            data = pack('<HBBHHH4B', 0x20, 0, 1, len(formula), 0, index + 1, 0, 0, 0, 0)
            data += bytes((0, builtin)) + formula
            links += pack('<HH', 0x18, len(data)) + data
        return links


def apply_report_print(workbook, sheet, report, last_row, repeat_rows):
    paper = {'A3': 8, 'A4': 9}.get(report.format)
    if paper is None or report.orientation not in {'P', 'L'}:
        raise HTTPException(422, 'Неподдерживаемый формат или ориентация XLS.')
    sheet.paper_size_code = paper
    sheet.portrait = report.orientation == 'P'
    sheet.fit_num_pages = True
    sheet.fit_width_to_pages = 1
    sheet.fit_height_to_pages = 0
    sheet.top_margin = sheet.bottom_margin = 0.75
    sheet.left_margin = sheet.right_margin = 0.5
    sheet.header_str = b''
    sheet.footer_str = b'&C&P / &N'
    workbook.set_print_ranges(sheet, last_row, 7, repeat_rows)