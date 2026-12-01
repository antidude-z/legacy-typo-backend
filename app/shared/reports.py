"""Report catalog/settings and first migrated renderer (HTML transcript)."""
from html import escape
import json
from decimal import Decimal

from fastapi import Depends, Form, HTTPException, Query, Request
from fastapi.responses import HTMLResponse, Response
from io import BytesIO
from pathlib import Path
from reportlab.lib.pagesizes import A3, A4, A5, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
import xlwt
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.infrastructure.db import get_db
from app.infrastructure.models import Bill, Blank, Order, OrderMarkup, OrderStatus, Report, ReportParam
from app.shared.php_serialization import loads
from app.orders.calculation_snapshot import normalize_snapshot, production_materials
from app.accounting.payroll_costs import records
from app.orders.economy import economy_rows, LABELS
from app.shared.resource_reads import readable_resource, require_resource_read
from app.accounting.payment_requisites import PAYMENT_ALIASES, PAYMENT_FIELDS, payment_settings
from app.shared.spreadsheet_print import ReportWorkbook, apply_report_print


MODELS = {"orders": (Order, "App\\Order"), "bills": (Bill, "App\\Bill")}


def serialize_report(row):
    return {"id": row.id, "title": row.title, "program": row.program, "kind": row.kind,
            "model": row.model, "model_title": row.model_title, "format": row.format,
            "orientation": row.orientation, "form": row.form, "download": row.download,
            "prohibitions": [x for x in row.prohibitions.split(",") if x]}


def php_print_r(value, depth=0):
    """PHP print_r-style scalar-array presentation, not executable markup."""
    if isinstance(value, dict):
        indent = "    " * depth
        lines = ["Array", f"{indent}("]
        for key, item in value.items():
            rendered = php_print_r(item, depth + 1)
            lines.append(f"{indent}    [{key}] => {rendered}")
            if isinstance(item, dict): lines.append("")
        lines.append(f"{indent})")
        return "\n".join(lines)
    if value is None or value is False: return ""
    if value is True: return "1"
    return str(value)


def _date(value):
    if not value or str(value).startswith('0000-'):
        return ""
    if isinstance(value, str):
        from datetime import date
        value = date.fromisoformat(value[:10])
    return value.strftime("%d.%m.%Y")


def _safe_pdf_value(value):
    return "" if value is None else str(value)


def _snapshot_blanks(snapshot):
    return snapshot.get("blanks", {}) if isinstance(snapshot, dict) and isinstance(snapshot.get("blanks", {}), dict) else {}


def _snapshot_blank(snapshot, blank_id):
    blanks = _snapshot_blanks(snapshot)
    return blanks.get(str(blank_id), blanks.get(blank_id, {}))


def _passport_instruction_rows(snapshot, blanks):
    """Flatten normalized operations into print-ready production instructions."""
    finishing, printing, compilation, other = [], [], [], []
    for blank in blanks:
        detail = _snapshot_blank(snapshot, blank.id)
        nested = detail.get("details", {}) if isinstance(detail, dict) else {}
        if not isinstance(nested, dict):
            continue
        title = nested.get("title", blank.title)
        for iteration in records(nested.get("print_iterations")):
            if not isinstance(iteration, dict):
                continue
            info = iteration.get("details", {}) if isinstance(iteration.get("details", {}), dict) else {}
            printing.append([title, iteration.get("index", ""),
                             f"{iteration.get('pl_start', '')} → {iteration.get('pl_count', '')}",
                             iteration.get("cost", ""), info.get("title", "")])
        for work in records(nested.get("afterprint")):
            if not isinstance(work, dict):
                continue
            work_title = work.get("title", work.get("id", ""))
            for step in records(work.get("steps")):
                if not isinstance(step, dict):
                    continue
                info = step.get("details", step) if isinstance(step.get("details", step), dict) else {}
                finishing.append([title, work_title, info.get("count_on_pl", ""),
                                  info.get("payment_count", info.get("non_fitting_payment_count", "")),
                                  f"{info.get('pl_start', '')} → {info.get('pl_count', '')}"])
                for stage in records(info.get("stages")):
                    if isinstance(stage, dict):
                        finishing.append(["  › " + str(stage.get("title", "")),
                                          "приладка" if stage.get("fitting") else "операция",
                                          stage.get("payment_count", ""), stage.get("waste", ""),
                                          stage.get("cost", "")])
    for row in records(snapshot.get("compile")) if isinstance(snapshot, dict) else ():
        if not isinstance(row, dict):
            continue
        compilation.append([row.get("title", ""), row.get("quantity", ""),
                            row.get("printing", ""), row.get("fitting", ""), row.get("cost", "")])
        for stage in records(row.get("stages")):
            if isinstance(stage, dict):
                compilation.append(["  › " + str(stage.get("title", "")), stage.get("quantity", ""),
                                    stage.get("payment_count", ""), stage.get("waste", ""), ""])
    for row in records(snapshot.get("other_works")) if isinstance(snapshot, dict) else ():
        if isinstance(row, dict):
            other.append([row.get("title", ""), row.get("quantity", ""), row.get("cost", "")])
    return printing, finishing, compilation, other


def _number(value):
    try:
        return float(value or 0)
    except (TypeError, ValueError):
        return 0.0


def build_economy_xls(order, report, calc_details):
    """Build a legacy-compatible BIFF8 workbook from stored calculation details."""
    workbook = ReportWorkbook(encoding="utf-8")
    sheet = workbook.add_sheet("Экономика")
    title = xlwt.easyxf("font: name Arial, height 280, bold on; align: horiz center")
    section_style = xlwt.easyxf("font: name Arial, height 220, bold on; pattern: pattern solid, fore_colour light_blue; borders: left thin, right thin, top thin, bottom thin")
    header_style = xlwt.easyxf("font: name Arial, height 200, bold on; pattern: pattern solid, fore_colour pale_blue; borders: left thin, right thin, top thin, bottom thin; align: horiz center, vert centre, wrap on")
    body_style = xlwt.easyxf("font: name Arial, height 200; borders: left thin, right thin, top thin, bottom thin; align: vert top, wrap on")
    currency_style = xlwt.easyxf("font: name Arial, height 200; borders: left thin, right thin, top thin, bottom thin")
    currency_style.num_format_str = "#,##0.00"
    total_style = xlwt.easyxf("font: name Arial, height 200, bold on; borders: left thin, right thin, top thin, bottom thin")
    total_style.num_format_str = "#,##0.00"
    for col, width in enumerate((4500, 8000, 4000, 4000, 4000, 4000, 4000, 4500)):
        sheet.col(col).width = width
    sheet.write_merge(0, 0, 0, 7, _safe_pdf_value(report.title), title)
    def write_row(row, values, style):
        for column, value in enumerate(values): sheet.write(row, column, value, style)
    write_row(1, ["Счёт №", _safe_pdf_value(order.bill.number if order.bill else ""), "Заказ №", order.id, "Заказчик", _safe_pdf_value(order.customer.title if order.customer else "")], body_style)
    write_row(2, ["Название", _safe_pdf_value(order.title), "Тип продукции", _safe_pdf_value(order.order_type), "Тираж", order.printing], body_style)
    write_row(3, ["Объём", _safe_pdf_value(order.volume), "Формат", _safe_pdf_value(order.format), "Хранённый итог", _number(order.total)], body_style)
    row_number = 5
    totals = {}

    def safe_cell(value):
        # Never allow user/reference text beginning with an Excel formula marker.
        return "'" + value if isinstance(value, str) and value.startswith(("=", "+", "-", "@")) else value

    def section(title_text, headers, rows, key):
        nonlocal row_number
        sheet.write_merge(row_number, row_number, 0, len(headers) - 1, safe_cell(title_text), section_style)
        row_number += 1
        for column, value in enumerate(headers): sheet.write(row_number, column, safe_cell(value), header_style)
        row_number += 1
        subtotal = Decimal("0")
        for values in rows:
            for column, value in enumerate(values): sheet.write(row_number, column, safe_cell(value), currency_style if column == len(values) - 1 else body_style)
            subtotal += Decimal(str(values[-1] or 0))
            row_number += 1
        sheet.write(row_number, len(headers) - 2, "ИТОГО", total_style)
        sheet.write(row_number, len(headers) - 1, subtotal, total_style)
        row_number += 2
        totals[key] = subtotal
    rows, materials, diagnostics = economy_rows(calc_details)
    sheet.write_merge(4, 4, 0, 7, "Историческая экономика: все сохранённые компоненты и наценки, независимо от активности. Не итог активного расчёта.", body_style)
    headers = ["Раздел", "Наименование", "Количество", "Ед.", "Базовая стоимость", "Наценка %", "Активен в расчёте", "Стоимость"]
    for key, label in LABELS.items():
        section(label, headers, [row for row in rows if row[0] == label], key)
    grand_total = sum(totals.values())
    if order.order_type == "wide" or report.id == "order_economy_wide":
        from app.accounting.payroll_costs import records
        wide_rows = []
        for blank in records((calc_details or {}).get('blanks')):
            if not isinstance(blank, dict): continue
            info = blank.get('details', {})
            if not isinstance(info, dict): continue
            paper = info.get('paper', {})
            if not isinstance(paper, dict): paper = {}
            wide_rows.append([info.get('title', ''), info.get('width', ''), info.get('height', ''),
                              paper.get('material_count', ''), ''])
        section('Широкоформатная печать', ['Заготовка', 'Ширина', 'Высота', 'Расход', 'Справочно'], wide_rows, 'wide_info')
    # Material costs are breakdown-only in the legacy calculator, not new charges.
    section("Материалы — справочно, не добавляются к итогу", ["Материал", "Ед.", "Количество", "Цена", "Стоимость"], materials, "materials_info")
    for diagnostic in diagnostics:
        sheet.write_merge(row_number, row_number, 0, 7, safe_cell(diagnostic), body_style)
        row_number += 1
    sheet.write(row_number, 0, "ИТОГО рассчитанная стоимость", total_style); sheet.write(row_number, 7, grand_total, total_style); row_number += 1
    sheet.write(row_number, 0, "Стоимость за 1 шт.", total_style); sheet.write(row_number, 7, grand_total / max(int(order.printing or 1), 1), total_style)
    apply_report_print(workbook, sheet, report, row_number, (0, 3))
    output = BytesIO(); workbook.save(output); return output.getvalue()


def build_design_xls(order, report, blanks, calc_details, design_markup=None):
    """Build the legacy design work-order workbook from stored calculation data."""
    workbook = ReportWorkbook(encoding="utf-8")
    sheet = workbook.add_sheet("Наряд-заказ")
    title = xlwt.easyxf("font: name Arial, height 280, bold on; align: horiz center")
    label = xlwt.easyxf("font: name Arial, height 200; borders: left thin, right thin, top thin, bottom thin")
    header = xlwt.easyxf("font: name Arial, height 200, bold on; pattern: pattern solid, fore_colour yellow; borders: left thin, right thin, top thin, bottom thin; align: horiz center, wrap on")
    value = xlwt.easyxf("font: name Arial, height 200; pattern: pattern solid, fore_colour yellow; borders: left thin, right thin, top thin, bottom thin; align: horiz center, wrap on")
    money = xlwt.easyxf("font: name Arial, height 200; pattern: pattern solid, fore_colour yellow; borders: left thin, right thin, top thin, bottom thin")
    money.num_format_str = "#,##0.00"
    total = xlwt.easyxf("font: name Arial, height 200, bold on; borders: left thin, right thin, top thin, bottom thin")
    total.num_format_str = "#,##0.00"
    for column, width in enumerate((4500, 6000, 6500, 6500, 6500, 6500, 6500, 4500)):
        sheet.col(column).width = width
    sheet.write_merge(0, 0, 0, 7, "Наряд-заказ", title)
    manager = f"{order.manager.surname or ''} {order.manager.name}".strip() if order.manager else ""
    rows = [
        ("№ счета", order.bill.number if order.bill else "", "№ заказа", order.id),
        ("Дата начала работ", _date(order.order_date), "Дата окончания работ", _date(order.deadline)),
        ("Заказчик", order.customer.title if order.customer else "", "Тел./e-mail", order.customer.phone if order.customer else ""),
        ("Вид продукции", f"{order.title} ({order.order_type or ''})", "Менеджер", manager),
        ("Формат готового изделия, мм", order.format or "", "Тираж", order.printing),
    ]
    row_number = 2
    for left_label, left_value, right_label, right_value in rows:
        sheet.write(row_number, 0, left_label, label); sheet.write_merge(row_number, row_number, 1, 3, str(left_value or ""), value)
        sheet.write(row_number, 4, right_label, label); sheet.write_merge(row_number, row_number, 5, 7, str(right_value or ""), value)
        row_number += 1
    design = calc_details.get("design", []) if isinstance(calc_details, dict) else []
    if isinstance(design, dict): design = list(design.values())
    coefficient = 1 + _number(design_markup.value if design_markup else 0) / 100
    design_cost = sum((_number(item.get("cost")) for item in design if isinstance(item, dict)), 0) * coefficient / 2
    row_number += 1
    sheet.write_merge(row_number, row_number, 0, 1, "Печать", header); sheet.write_merge(row_number, row_number, 2, 4, "Печ. машина", header); sheet.write_merge(row_number, row_number, 5, 6, "Цветность", header); sheet.write(row_number, 7, "Стоимость", header); row_number += 1
    for blank in blanks:
        sheet.write(row_number, 0, blank.title or "", label)
        sheet.write_merge(row_number, row_number, 2, 4, blank.printer.title if blank.printer else "Без печати", value)
        sheet.write_merge(row_number, row_number, 5, 6, f"{blank.colors_front}x{blank.colors_back}", value)
        sheet.write(row_number, 7, "", money); row_number += 1
        sheet.write(row_number, 0, "Бумага", label)
        sheet.write_merge(row_number, row_number, 1, 3, blank.paper.title if blank.paper else "", value)
        saved_blanks = calc_details.get("blanks", {})
        saved = saved_blanks.get(blank.id, saved_blanks.get(str(blank.id), {})) if isinstance(saved_blanks, dict) else {}
        nested = saved.get("details", {}) if isinstance(saved, dict) else {}
        paper = nested.get("paper", {}) if isinstance(nested, dict) else {}
        sheet.write(row_number, 4, "Бумага/поле, мм", label)
        sheet.write_merge(row_number, row_number, 5, 7, paper.get("print_list_size", "") if isinstance(paper, dict) else "", value)
        row_number += 1
    sheet.write_merge(row_number, row_number, 0, 6, "Стоимость наряд-заказа", total); sheet.write(row_number, 7, float(design_cost), total)
    row_number += 2
    sheet.write_merge(row_number, row_number, 0, 7, "Проверка макета", header)
    row_number += 1
    for text in ("Количество страниц", "Цветность: cmyk / Pantone / RGB / Лак", "Качество изображений: 300dpi / 250-300dpi / <250dpi", "Припуски на подрез, мм", "Внутреннее поле до бига/реза до значимых объектов, мм — min 4 мм"):
        sheet.write_merge(row_number, row_number, 0, 5, text, label)
        sheet.write_merge(row_number, row_number, 6, 7, order.volume or "" if text == "Количество страниц" else "", value)
        row_number += 1
    sheet.write_merge(row_number, row_number, 0, 1, "п/п / стр. / !", header)
    sheet.write_merge(row_number, row_number, 2, 5, "Пожелания / Проблема", header)
    sheet.write_merge(row_number, row_number, 6, 7, "Решение", header)
    for index in range(1, 14):
        row_number += 1
        sheet.write(row_number, 0, index, label)
        for column in range(1, 8): sheet.write(row_number, column, "", label)
    row_number += 2
    sheet.write_merge(row_number, row_number, 0, 7, "Дополнительно", header)
    apply_report_print(workbook, sheet, report, row_number, (0, 0))
    output = BytesIO(); workbook.save(output); return output.getvalue()


def build_payment_xls(bill, report, orders, params, actor, variables=None):
    variables = variables or {}
    workbook = ReportWorkbook(encoding="utf-8")
    sheet = workbook.add_sheet("Заявка на оплату")
    title = xlwt.easyxf("font: name Calibri, height 320, bold on; align: horiz center")
    body = xlwt.easyxf("font: name Calibri, height 220; borders: left thin, right thin, top thin, bottom thin; align: vert top, wrap on")
    header = xlwt.easyxf("font: name Calibri, height 220, bold on; borders: left thin, right thin, top thin, bottom thin; align: horiz center, vert centre, wrap on")
    money = xlwt.easyxf("font: name Calibri, height 220; borders: left thin, right thin, top thin, bottom thin; align: horiz right")
    money.num_format_str = "#,##0.00"
    total = xlwt.easyxf("font: name Calibri, height 220, bold on; borders: left thin, right thin, top thin, bottom thin; align: horiz right")
    total.num_format_str = "#,##0.00"
    for column, width in enumerate((3500, 10000, 3500, 4500, 4500, 4500, 4500, 5000)):
        sheet.col(column).width = width
    sheet.write_merge(0, 0, 0, 3, "«Согласовано»", title); sheet.write_merge(0, 0, 4, 7, "«Утверждаю в оплату»", title)
    sheet.write_merge(1, 1, 0, 3, params.get("prorector", {}).get("title", ""), body); sheet.write_merge(1, 1, 4, 7, params.get("zam_prorectora", {}).get("title", ""), body)
    sheet.write_merge(2, 2, 0, 3, params.get("prorector", {}).get("value", ""), body); sheet.write_merge(2, 2, 4, 7, "___________________" + params.get("zam_prorectora", {}).get("value", ""), body)
    requisites = payment_settings(params)
    row = 4
    if not all(value.strip() for value in requisites.values()):
        sheet.write_merge(row, row, 0, 7, "НЕ ДЛЯ ОПЛАТЫ: реквизиты не заполнены. Требуется проверка бухгалтерии.", header)
        sheet.row(row).height_mismatch = True
        sheet.row(row).height = 600
        row += 1
    for field, label in PAYMENT_FIELDS.items():
        for party, start in (("recipient", 0), ("payer", 4)):
            value = requisites[f"{party}_{field}"] or "НЕ ЗАПОЛНЕНО"
            prefix = ("ИСПОЛНИТЕЛЬ" if party == "recipient" else "ЗАКАЗЧИК") if field == "organization" else label
            sheet.write_merge(row, row, start, start + 3, f"{prefix}: {value}", body)
        # Merged cells do not auto-fit in Excel/LibreOffice. Reserve wrapped lines.
        line_count = max(sum(max(1, (len(line) + 59) // 60) for line in requisites[f"{party}_{field}"].split('\n')) for party in ("recipient", "payer"))
        sheet.row(row).height_mismatch = True
        sheet.row(row).height = min(8190, max(600, (line_count + 1) * 300))
        row += 1
    heading_row = row + 1
    sheet.write_merge(heading_row, heading_row, 0, 7, f"Заявка на оплату работ №{bill.number}", title)
    sheet.write_merge(heading_row + 1, heading_row + 1, 0, 7, f"От {_date(bill.bill_date)} года ({variables.get('institute', '')})", body)
    table_row = heading_row + 3
    headers = ["№ п/п", "Наименование работ", "Количество", "", "Цена", "", "", "Стоимость"]
    for column, value in enumerate(headers): sheet.write(table_row, column, value, header)
    total_amount = Decimal("0")
    for index, order in enumerate(orders, 1):
        amount = Decimal(str(order.total or 0)); quantity = order.printing or 0
        unit = amount / quantity if quantity else Decimal("0")
        values = [index, f"Заказ № {order.id} от УрФУ: {order.title}", quantity, "", float(unit), "", "", float(amount)]
        for column, value in enumerate(values): sheet.write(table_row + index, column, value, money if column in {4, 7} else body)
        total_amount += amount
    total_row = table_row + 1 + len(orders)
    for column in range(5): sheet.write(total_row, column, "", total)
    sheet.write_merge(total_row, total_row, 5, 6, "ИТОГО", total); sheet.write(total_row, 7, float(total_amount), total)
    footer = total_row + 3
    sheet.write_merge(footer, footer, 1, 3, "ИСПОЛНИТЕЛЬ", header); sheet.write_merge(footer, footer, 4, 6, "ЗАКАЗЧИК", header)
    sheet.write_merge(footer + 1, footer + 1, 0, 2, params.get("boss", {}).get("title", ""), body); sheet.write(footer + 1, 3, params.get("boss", {}).get("value", ""), body); sheet.write_merge(footer + 1, footer + 1, 4, 6, "Заказчик", body); sheet.write(footer + 1, 7, variables.get("customer", ""), body)
    sheet.write_merge(footer + 2, footer + 2, 0, 2, params.get("buh", {}).get("title", ""), body); sheet.write(footer + 2, 3, params.get("buh", {}).get("value", ""), body); sheet.write_merge(footer + 2, footer + 2, 4, 6, params.get("pfu", {}).get("title", ""), body); sheet.write(footer + 2, 7, params.get("pfu", {}).get("value", ""), body)
    sheet.write_merge(footer + 4, footer + 4, 1, 3, f"Исп.: {actor.surname or ''} {actor.name}".strip(), body); sheet.write_merge(footer + 5, footer + 5, 1, 3, f"Тел.: {actor.phone or ''}", body)
    apply_report_print(workbook, sheet, report, footer + 5, (table_row, table_row))
    output = BytesIO(); workbook.save(output); return output.getvalue()


def build_shipping_pdf(bill, report, orders, params, variables=None):
    """Render the supported core of the legacy bill shipping document."""
    variables = variables or {}
    assets = Path(__file__).parent / "assets"
    if "Shipping" not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont("Shipping", str(assets / "DejaVuSans.ttf")))
        pdfmetrics.registerFont(TTFont("ShippingBold", str(assets / "DejaVuSans-Bold.ttf")))
    page = {"A3": A3, "A4": A4, "A5": A5}.get(report.format)
    if page is None:
        raise HTTPException(501, "Формат бумаги этого шаблона ещё не поддерживается.")
    if report.orientation == "L":
        page = landscape(page)
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=page, title=report.title,
                            rightMargin=8 * mm, leftMargin=8 * mm,
                            topMargin=8 * mm, bottomMargin=8 * mm)
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="ShippingSmall", parent=styles["Normal"], fontName="Shipping", fontSize=7, leading=9))
    styles.add(ParagraphStyle(name="ShippingTitle", parent=styles["Title"], fontName="ShippingBold", fontSize=12, leading=14, alignment=1))
    styles.add(ParagraphStyle(name="ShippingHeading", parent=styles["Heading2"], fontName="ShippingBold", fontSize=9, leading=11))

    def cell(value="", bold=False):
        style = styles["ShippingSmall"]
        if bold:
            style = ParagraphStyle(name="ShippingCellBold", parent=style, fontName="ShippingBold")
        return Paragraph(escape(_safe_pdf_value(value)).replace("\n", "<br/>"), style)

    params = params or {}
    story = [Paragraph("ТРЕБОВАНИЕ-НАКЛАДНАЯ № ____", styles["ShippingTitle"]), Spacer(1, 2 * mm)]
    header = [
        [cell("Учреждение", True), cell('ФГАОУ ВО "УрФУ имени первого Президента России Б.Н.Ельцина"'), cell("Форма по ОКУД", True), cell("0504204")],
        [cell("Подразделение-отправитель", True), cell("Издательско-полиграфический центр УрФУ"), cell("Счет №", True), cell(bill.number)],
        [cell("Дата счета", True), cell(_date(bill.bill_date)), cell("Единица измерения", True), cell("руб. (383)")],
    ]
    header_table = Table(header, colWidths=[34 * mm, 82 * mm, 34 * mm, 34 * mm])
    header_table.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), .4, colors.black), ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#eeeeee")), ("BACKGROUND", (2, 0), (2, -1), colors.HexColor("#eeeeee")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    story.extend([header_table, Spacer(1, 3 * mm), Paragraph("Материальные ценности", styles["ShippingHeading"])])
    rows = [[cell("Наименование", True), cell("Номер", True), cell("Ед.", True), cell("Цена", True), cell("Количество", True), cell("Сумма (без НДС)", True), cell("Примечание", True)]]
    total = Decimal("0")
    for order in orders:
        amount = Decimal(str(order.total or 0))
        quantity = order.printing or 0
        unit = amount / quantity if quantity else Decimal("0")
        rows.append([cell(order.title), cell(order.id), cell("шт"), cell(f"{unit:.2f}"), cell(quantity), cell(f"{amount:.2f}"), cell("")])
        total += amount
    rows.append([cell("Итого:", True), cell(""), cell(""), cell("X"), cell("X"), cell(f"{total:.2f}", True), cell("")])
    table = Table(rows, colWidths=[48 * mm, 14 * mm, 12 * mm, 23 * mm, 25 * mm, 32 * mm, 25 * mm], repeatRows=1)
    table.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), .4, colors.black), ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dddddd")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    story.extend([table, Spacer(1, 5 * mm)])
    manager = ""
    if orders and orders[0].manager:
        manager = " ".join(x for x in [orders[0].manager.surname, orders[0].manager.name] if x)
    signatures = [
        [cell("Отпустил", True), cell("Ответственный исполнитель", True)],
        [cell(params.get("pto", {}).get("title", "")), cell("Менеджер")],
        [cell(params.get("pto", {}).get("value", "")), cell(manager)],
        [cell("Бухгалтер"), cell(variables.get("buh", ""))],
        [cell("Получил"), cell("")],
    ]
    signature_table = Table(signatures, colWidths=[85 * mm, 94 * mm])
    signature_table.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), .4, colors.black), ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#eeeeee")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    story.append(signature_table)
    doc.build(story)
    return buffer.getvalue()


def build_passport_pdf(order, report, blanks, calc_details):
    """Build the portable core of the legacy IPC order passport.

    The legacy document contains many production-specific columns. This renderer
    emits only fields represented by the migrated models and stored calculation
    details, leaving unsupported values blank instead of fabricating them.
    """
    calc_details = normalize_snapshot(calc_details)
    assets = Path(__file__).parent / "assets"
    if "Passport" not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont("Passport", str(assets / "DejaVuSans.ttf")))
        pdfmetrics.registerFont(TTFont("PassportBold", str(assets / "DejaVuSans-Bold.ttf")))
    page = {"A3": A3, "A4": A4, "A5": A5}.get(report.format)
    if page is None:
        raise HTTPException(501, "Формат бумаги этого шаблона ещё не поддерживается.")
    if report.orientation == "L": page = landscape(page)
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=page, title=report.title, rightMargin=10*mm,
                            leftMargin=10*mm, topMargin=10*mm, bottomMargin=10*mm)
    styles = getSampleStyleSheet()
    styles["Title"].fontName = "PassportBold"
    styles.add(ParagraphStyle(name="Small", parent=styles["Normal"], fontName="Passport", fontSize=7, leading=9))
    styles.add(ParagraphStyle(name="Heading", parent=styles["Heading2"], fontName="PassportBold", fontSize=10, leading=12, spaceBefore=5, spaceAfter=3))
    def cells(rows):
        return [[Paragraph(escape(_safe_pdf_value(value)).replace("\n", "<br/>"), styles["Small"]) for value in row] for row in rows]
    def widths(weights):
        return [doc.width * weight / sum(weights) for weight in weights]
    story = [Paragraph(escape(report.title), styles["Title"]), Spacer(1, 3*mm)]
    meta = [
        ["Паспорт заказа №", _safe_pdf_value(order.id), "Дата приема", _date(order.prod_date), "Дата готовности", _date(order.deadline)],
        ["Заказчик", _safe_pdf_value(order.customer.title if order.customer else ""), "Менеджер", _safe_pdf_value((order.manager.surname + " " if order.manager and order.manager.surname else "") + (order.manager.name if order.manager else "")), "Счет №", _safe_pdf_value(order.bill.number if order.bill else "")],
        ["Тип продукции", _safe_pdf_value(order.order_type), "Название", _safe_pdf_value(order.title), "Файлы", _safe_pdf_value(order.files)],
        ["Тираж", _safe_pdf_value(order.printing), "Объем", _safe_pdf_value(order.volume), "Формат", _safe_pdf_value(order.format)],
    ]
    meta_table = Table(cells(meta), colWidths=widths([30,45,25,45,30,55]))
    meta_table.setStyle(TableStyle([("GRID", (0,0), (-1,-1), .4, colors.black), ("FONTNAME", (0,0), (-1,-1), "Helvetica"), ("FONTSIZE", (0,0), (-1,-1), 7), ("BACKGROUND", (0,0), (0,-1), colors.HexColor("#eeeeee")), ("BACKGROUND", (2,0), (2,-1), colors.HexColor("#eeeeee")), ("BACKGROUND", (4,0), (4,-1), colors.HexColor("#eeeeee")), ("VALIGN", (0,0), (-1,-1), "MIDDLE")]))
    story.extend([meta_table, Spacer(1, 4*mm), Paragraph("Бумага и печать", styles["Heading"])])
    rows = [["Заготовка", "Бумага", "Формат бумаги", "Плотность", "Машина", "Цветность", "Кол-во ПЛ", "Стоимость"]]
    details_blanks = calc_details.get("blanks", {}) if isinstance(calc_details, dict) else {}
    print_rows, finish_rows, compile_rows, other_rows = _passport_instruction_rows(calc_details, blanks)
    for blank in blanks:
        paper = blank.paper
        paper_title = paper.title if paper else ""
        format_title = paper.paper_format.title if paper and paper.paper_format else ""
        type_title = paper.paper_type.title if paper and paper.paper_type else ""
        detail = details_blanks.get(str(blank.id), details_blanks.get(blank.id, {}))
        detail = detail if isinstance(detail, dict) else {}
        paper_detail = detail.get("details", {}).get("paper", {}) if isinstance(detail.get("details", {}), dict) else {}
        print_detail = detail.get("details", {}).get("print", {}) if isinstance(detail.get("details", {}), dict) else {}
        rows.append([blank.title, " ".join(x for x in [type_title, paper_title] if x), paper_detail.get("print_list_size") or format_title,
                     _safe_pdf_value(paper.weight if paper else ""),
                     _safe_pdf_value(blank.printer.title if blank.printer else ""),
                     f"{blank.colors_front}/{blank.colors_back}",
                     _safe_pdf_value(paper_detail.get("print_list_count", print_detail.get("steps_count", ""))),
                     _safe_pdf_value(detail.get("cost", blank.cost))])
    if len(rows) == 1:
        rows.append(["Нет заготовок", "", "", "", "", "", "", ""])
    blank_table = Table(cells(rows), colWidths=widths([32,50,30,20,38,22,25,25]), repeatRows=1)
    blank_table.setStyle(TableStyle([("GRID", (0,0), (-1,-1), .4, colors.black), ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#dddddd")), ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"), ("FONTSIZE", (0,0), (-1,-1), 7), ("VALIGN", (0,0), (-1,-1), "MIDDLE")]))
    story.append(blank_table)
    story.append(Spacer(1, 4*mm))
    story.append(Paragraph("Материалы", styles["Heading"]))
    material_rows = [["Материал", "Ед. измерения", "Количество", "Примечание"]]
    for material in production_materials(calc_details):
        material_rows.append([_safe_pdf_value(material.get("title")), _safe_pdf_value(material.get("measure")), _safe_pdf_value(material.get("quantity")), ""])
    if len(material_rows) == 1: material_rows.append(["Нет данных", "", "", ""])
    material_table = Table(cells(material_rows), colWidths=widths([75,35,35,70]), repeatRows=1)
    material_table.setStyle(TableStyle([("GRID", (0,0), (-1,-1), .4, colors.black), ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#dddddd")), ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"), ("FONTSIZE", (0,0), (-1,-1), 7)]))
    story.append(material_table)
    def instruction_section(title, headers, rows):
        if not rows:
            return
        story.extend([Spacer(1, 4*mm), Paragraph(title, styles["Heading"])])
        table_rows = [headers] + [[_safe_pdf_value(value) for value in row] for row in rows]
        table = Table(cells(table_rows), colWidths=widths([35] * len(headers)), repeatRows=1)
        table.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), .4, colors.black),
                                   ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dddddd")),
                                   ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                                   ("FONTSIZE", (0, 0), (-1, -1), 7),
                                   ("VALIGN", (0, 0), (-1, -1), "TOP")]))
        story.append(table)
    instruction_section("Печать — производственные проходы",
                         ["Заготовка", "Проход", "Листы", "Стоимость", "Машина/процесс"], print_rows)
    instruction_section("Постпечать — операции и параметры",
                         ["Заготовка/операция", "Операция", "Кол-во на ПЛ", "Кол-во на тираж", "Листы"], finish_rows)
    instruction_section("Сборка — операции и этапы",
                         ["Операция/этап", "Кол-во", "Платежей", "Приладка/отход", "Стоимость"], compile_rows)
    instruction_section("Прочие работы", ["Операция", "Количество", "Стоимость"], other_rows)
    comments = [[blank.title, _safe_pdf_value(blank.comments)] for blank in blanks if blank.comments]
    if order.comment:
        comments.append(["Всё изделие", _safe_pdf_value(order.comment)])
    if comments:
        instruction_section("Примечания", ["К чему относится", "Примечание"], comments)
    if order.order_type == "wide" or report.id == "order_passport_wide":
        story.extend([Spacer(1, 4*mm), Paragraph("Широкоформатное производство", styles["Heading"])])
        wide_rows = [["Заготовка", "Материал", "Ширина", "Высота", "Расход", "Проходы", "Машина"]]
        for blank in blanks:
            detail = details_blanks.get(str(blank.id), details_blanks.get(blank.id, {}))
            detail = detail if isinstance(detail, dict) else {}
            nested = detail.get("details", {}) if isinstance(detail.get("details", {}), dict) else {}
            paper = nested.get("paper", {}) if isinstance(nested.get("paper", {}), dict) else {}
            printing = nested.get("print", {}) if isinstance(nested.get("print", {}), dict) else {}
            wide_rows.append([
                blank.title,
                _safe_pdf_value(blank.material.title if blank.material else paper.get("title", "")),
                _safe_pdf_value(nested.get("width", blank.width)),
                _safe_pdf_value(nested.get("height", blank.height)),
                _safe_pdf_value(paper.get("material_count", paper.get("area", ""))),
                _safe_pdf_value(printing.get("steps_count", nested.get("steps_count", ""))),
                _safe_pdf_value(blank.printer.title if blank.printer else ""),
            ])
        if len(wide_rows) == 1:
            wide_rows.append(["Нет заготовок", "", "", "", "", "", ""])
        wide_table = Table(cells(wide_rows), colWidths=widths([32,45,25,25,30,25,38]), repeatRows=1)
        wide_table.setStyle(TableStyle([("GRID", (0,0), (-1,-1), .4, colors.black), ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#dddddd")), ("FONTSIZE", (0,0), (-1,-1), 7), ("VALIGN", (0,0), (-1,-1), "MIDDLE")]))
        story.append(wide_table)
    doc.build(story)
    return buffer.getvalue()


def register_report_routes(app, current_user):
    def actor(request, db, settings=False):
        user = current_user(request, db)
        if user is None: raise HTTPException(401)
        if settings and not user.has_permission("view_menu_options_reports"): raise HTTPException(403)
        return user

    def report_for(identity, db):
        row = db.get(Report, identity)
        if not row or row.deleted_at: raise HTTPException(404, "Шаблон документа не существует.")
        return row

    def params_for(identity, db):
        return db.scalars(select(ReportParam).where(ReportParam.report_id == identity, ReportParam.deleted_at.is_(None)).order_by(ReportParam.id)).all()

    def param_data(row):
        return {"id":row.id,"alias":row.alias,"title":row.title,"value":row.value,"html":row.html}

    @app.get("/api/report-settings", tags=["reports"])
    def index(request: Request, page: int = Query(1,ge=1), per_page: int = Query(30,ge=1), sort: str = "id", order: str = "desc", db: Session = Depends(get_db)):
        actor(request,db,True)
        query = select(Report).where(Report.deleted_at.is_(None))
        column = getattr(Report,sort if sort in {"id","title","model_title","format","orientation"} else "id")
        total = db.scalar(select(func.count()).select_from(query.subquery())) or 0
        rows = db.scalars(query.order_by(column.asc() if order == "asc" else column.desc()).offset((page-1)*per_page).limit(per_page)).all()
        return {"items":[serialize_report(row) for row in rows],"page":page,"last_page":max(1,(total+per_page-1)//per_page)}

    @app.get("/api/report-settings/{identity}", tags=["reports"])
    def detail(identity: str, request: Request, db: Session = Depends(get_db)):
        actor(request,db,True); row = report_for(identity,db)
        statuses = db.scalars(select(OrderStatus).where(OrderStatus.deleted_at.is_(None)).order_by(OrderStatus.sequence)).all() if row.model == "App\\Order" else []
        result = {"item":serialize_report(row),"params":[param_data(x) for x in params_for(identity,db)],"statuses":[{"id":x.id,"title":x.title} for x in statuses]}
        if identity == "order_payment":
            result["item"]["payment_requisites"] = payment_settings({x["alias"]: x for x in result["params"]})
            result["payment_fields"] = PAYMENT_ALIASES
        return result

    @app.patch("/api/report-settings/{identity}", tags=["reports"])
    def update(identity: str, request: Request, payload: dict, db: Session = Depends(get_db)):
        actor(request,db,True); row = report_for(identity,db)
        title = payload.get("title")
        if not isinstance(title,str) or not title.strip() or len(title)>255 or payload.get("format") not in {"A3","A4"} or payload.get("orientation") not in {"P","L"}:
            raise HTTPException(422,"Проверьте название, формат и ориентацию.")
        prohibitions = payload.get("prohibitions",[])
        if not isinstance(prohibitions,list) or any(not str(x).isdigit() for x in prohibitions): raise HTTPException(422)
        download = payload.get("download",False)
        if not isinstance(download,bool): raise HTTPException(422)
        requisites = payload.get("payment_requisites")
        if requisites is not None:
            if identity != "order_payment" or not isinstance(requisites, dict) or set(requisites) != set(PAYMENT_ALIASES):
                raise HTTPException(422, "Проверьте набор реквизитов.")
            if any(not isinstance(value, str) or len(value) > 2000 or '\x00' in value for value in requisites.values()):
                raise HTTPException(422, "Реквизиты должны быть текстом длиной до 2000 символов.")
            existing = params_for(identity, db)
            for alias, value in requisites.items():
                matches = [param for param in existing if param.alias == alias]
                if len(matches) > 1:
                    raise HTTPException(409, "Обнаружены повторяющиеся реквизиты. Требуется сверка настроек.")
            for alias, value in requisites.items():
                param = next((param for param in existing if param.alias == alias), None)
                if param is None:
                    param = ReportParam(report_id=identity, alias=alias, title=PAYMENT_ALIASES[alias], html=False)
                    db.add(param)
                param.value = value
        row.title,row.format,row.orientation,row.download = title,payload["format"],payload["orientation"],download
        row.prohibitions = ",".join(str(x) for x in prohibitions)
        db.commit(); return {"status":"ok"}

    @app.get("/api/report-settings/{identity}/params/{param_id}", tags=["reports"])
    def param_detail(identity: str, param_id: int, request: Request, db: Session = Depends(get_db)):
        actor(request,db,True); report_for(identity,db)
        row = db.get(ReportParam,param_id)
        if not row or row.report_id != identity or row.deleted_at: raise HTTPException(404)
        return {"item":param_data(row)}

    @app.patch("/api/report-settings/{identity}/params/{param_id}", tags=["reports"])
    def param_update(identity: str, param_id: int, request: Request, payload: dict, db: Session = Depends(get_db)):
        actor(request,db,True); report_for(identity,db)
        row = db.get(ReportParam,param_id)
        if not row or row.report_id != identity or row.deleted_at: raise HTTPException(404)
        title,value = payload.get("title"),payload.get("value")
        if not isinstance(title,str) or not title.strip() or len(title)>255 or not isinstance(value,str) or not value.strip(): raise HTTPException(422)
        if identity == "order_payment" and row.alias in PAYMENT_ALIASES and (len(value) > 2000 or '\x00' in value):
            raise HTTPException(422, "Реквизиты должны быть текстом длиной до 2000 символов.")
        row.title,row.value = title,value
        db.commit(); return {"status":"ok"}

    @app.get("/api/reports/for/{kind}/{identity}", tags=["reports"])
    def for_item(kind: str, identity: int, request: Request, db: Session = Depends(get_db)):
        user = actor(request,db)
        if kind not in MODELS: raise HTTPException(404)
        model,model_name = MODELS[kind]
        item = readable_resource(db,user,model,identity,active_only=True)
        rows = db.scalars(select(Report).where(Report.model == model_name,Report.deleted_at.is_(None)).order_by(Report.id)).all()
        return {"items":[serialize_report(row) | {
            "available":((row.id in {"order_transcript"} and row.program == "ipc" and row.kind == "html") or (row.id in {"order_passport", "order_passport_wide"} and row.program == "ipc" and row.kind == "pdf") or (row.id in {"order_economy", "order_economy_wide", "order_design"} and row.program == "ipc" and row.kind == "xls") or (row.id == "order_payment" and row.model == "App\\Bill" and row.program == "ipc" and row.kind == "xls") or (row.id == "order_shipping" and row.model == "App\\Bill" and row.program == "ipc" and row.kind == "pdf")) and (row.id in {"order_payment", "order_shipping"} or not row.form),
            "blocked":str(getattr(item,"status_id","")) in [value.strip() for value in row.prohibitions.split(",") if value.strip()],
            "url":f"/reports/{row.id}/item/{identity}",
        } for row in rows]}

    @app.get("/api/reports/bills/{identity}/orders", tags=["reports"])
    def bill_order_reports(identity: int, request: Request, db: Session = Depends(get_db)):
        """Return the legacy bill-level collection of order documents."""
        user = actor(request, db)
        require_resource_read(user, Order)
        readable_resource(db,user,Bill,identity,active_only=True)
        reports = db.scalars(select(Report).where(
            Report.id.in_(["order_passport", "order_economy", "order_economy_wide", "order_shipping"]),
            Report.model == "App\\Order", Report.deleted_at.is_(None),
        ).order_by(Report.id)).all()
        orders = db.scalars(select(Order).where(Order.bill_id == identity, Order.deleted_at.is_(None)).order_by(Order.id)).all()
        return {"items": [{
            "id": order.id,
            "title": order.title,
            "reports": [serialize_report(report) | {
                "available": ((report.id == "order_passport" and report.kind == "pdf") or
                              (report.id in {"order_economy", "order_economy_wide"} and report.kind == "xls") or
                              (report.id == "order_shipping" and report.kind == "pdf")) and
                             report.program == "ipc" and not report.form,
                "blocked": str(order.status_id) in report.prohibitions.split(","),
                "url": f"/reports/{report.id}/item/{order.id}",
            } for report in reports],
        } for order in orders]}

    @app.get("/api/reports/form/{report_id}/{identity}", tags=["reports"])
    def report_form(report_id: str, identity: int, request: Request, db: Session = Depends(get_db)):
        user = actor(request, db)
        report = report_for(report_id, db)
        if report.model != "App\\Bill" or report_id not in {"order_shipping", "order_payment"}:
            raise HTTPException(404, "Форма отчёта не существует.")
        readable_resource(db,user,Bill,identity,active_only=True)
        params = [param_data(row) for row in params_for(report_id, db)]
        if report_id == "order_shipping":
            accountants = [row["value"] for row in params if row["alias"] == "buh"]
            fields = [{"name": "vars[buh]", "title": "Бухгалтер", "type": "select", "options": accountants, "default": accountants[0] if accountants else ""}]
            return {"report": serialize_report(report), "params": params, "fields": fields}
        fields = [
            {"name": "vars[institute]", "title": "Институт, подразделение, кафедра", "type": "text", "default": ""},
            {"name": "vars[customer]", "title": "ФИО заказчика", "type": "text", "default": ""},
        ]
        return {"report": serialize_report(report), "params": params, "fields": fields}

    @app.api_route("/reports/{report_id}/item/{identity}", methods=["GET", "POST"], tags=["reports"])
    def generate(report_id: str, identity: int, request: Request, payload: dict | None = None, institute: str | None = Form(None, alias="vars[institute]"), customer: str | None = Form(None, alias="vars[customer]"), buh: str | None = Form(None, alias="vars[buh]"), db: Session = Depends(get_db)):
        user = actor(request,db); report = report_for(report_id,db)
        model = next((model for model, name in MODELS.values() if name == report.model), None)
        if model is None:
            raise HTTPException(404, "Неподдерживаемый тип документа.")
        readable_resource(db,user,model,identity,active_only=True)
        if report.id == "order_shipping" and report.model == "App\\Bill" and report.program == "ipc" and report.kind == "pdf":
            bill = db.get(Bill, identity)
            if not bill or bill.deleted_at:
                raise HTTPException(404)
            if getattr(bill, "status_id", None) is not None and str(bill.status_id) in report.prohibitions.split(","):
                raise HTTPException(403, "Документ недоступен при текущем статусе.")
            params = {row.alias: {"title": row.title, "value": row.value} for row in params_for(report_id, db)}
            orders = db.scalars(select(Order).where(Order.bill_id == identity, Order.deleted_at.is_(None)).order_by(Order.id)).all()
            variables = payload.get("vars", {}) if isinstance(payload, dict) and isinstance(payload.get("vars", {}), dict) else {}
            variables = {"buh": buh if buh is not None else variables.get("buh", params.get("buh", {}).get("value", ""))}
            content = build_shipping_pdf(bill, report, orders, params, variables)
            headers = {"Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"}
            if report.download:
                headers["Content-Disposition"] = f'attachment; filename="order-shipping-{identity}.pdf"'
            return Response(content, media_type="application/pdf", headers=headers)
        if report.id == "order_payment" and report.model == "App\\Bill" and report.program == "ipc" and report.kind == "xls":
            bill = db.get(Bill, identity)
            if not bill or bill.deleted_at: raise HTTPException(404)
            if getattr(bill, "status_id", None) is not None and str(bill.status_id) in report.prohibitions.split(","): raise HTTPException(403, "Документ недоступен при текущем статусе.")
            configured = params_for(report_id, db)
            aliases = [row.alias for row in configured if row.alias in PAYMENT_ALIASES]
            if len(aliases) != len(set(aliases)):
                raise HTTPException(409, "Обнаружены повторяющиеся реквизиты. Требуется сверка настроек.")
            params = {row.alias: {"title": row.title, "value": row.value} for row in configured}
            orders = db.scalars(select(Order).where(Order.bill_id == identity, Order.deleted_at.is_(None)).order_by(Order.id)).all()
            variables = payload.get("vars", {}) if isinstance(payload, dict) and isinstance(payload.get("vars", {}), dict) else {}
            variables = {"institute": institute if institute is not None else variables.get("institute", ""), "customer": customer if customer is not None else variables.get("customer", "")}
            content = build_payment_xls(bill, report, orders, params, user, variables)
            headers = {"Cache-Control":"no-store", "X-Content-Type-Options":"nosniff"}
            if report.download: headers["Content-Disposition"] = f'attachment; filename="payment-request-{identity}.xls"'
            return Response(content, media_type="application/vnd.ms-excel", headers=headers)
        if report.model != "App\\Order" or report.program != "ipc" or (report.form and report.id != "order_payment"):
            raise HTTPException(501,"Этот шаблон/формат ещё не перенесён.")
        item = db.get(Order,identity)
        if not item or item.deleted_at: raise HTTPException(404)
        from app.orders.orders import calculation_freshness
        if calculation_freshness(db, item) == 'stale':
            raise HTTPException(409, 'Расчет устарел. Сохраните и пересчитайте заказ.')
        if str(item.status_id) in report.prohibitions.split(","): raise HTTPException(403,"Документ недоступен при текущем статусе.")
        if report.id == "order_design" and report.program == "ipc" and report.kind == "xls":
            raw = item.calc_details or ""
            if not raw: raise HTTPException(422,"Сохранённый расчёт отсутствует или повреждён. Пересчитайте заказ.")
            try:
                if len(raw) > 5_000_000: raise ValueError("Calculation too large")
                decoded = json.loads(raw) if raw.lstrip().startswith("{") else loads(raw)
                if not isinstance(decoded, dict): raise ValueError("Expected array")
            except (ValueError, UnicodeError, ArithmeticError, RecursionError):
                raise HTTPException(422,"Сохранённый расчёт отсутствует или повреждён. Пересчитайте заказ.")
            blanks = db.scalars(select(Blank).where(Blank.order_id == item.id, Blank.deleted_at.is_(None)).order_by(Blank.id)).all()
            design_markup = db.scalar(select(OrderMarkup).where(OrderMarkup.order_id == identity, OrderMarkup.markup_type == "design", OrderMarkup.deleted_at.is_(None)).order_by(OrderMarkup.id))
            content = build_design_xls(item, report, blanks, decoded, design_markup)
            headers = {"Cache-Control":"no-store", "X-Content-Type-Options":"nosniff"}
            if report.download: headers["Content-Disposition"] = f'attachment; filename="order-design-{identity}.xls"'
            return Response(content, media_type="application/vnd.ms-excel", headers=headers)
        if report.id in {"order_economy", "order_economy_wide"} and report.program == "ipc" and report.kind == "xls":
            raw = item.calc_details or ""
            if not raw:
                raise HTTPException(422,"Сохранённый расчёт отсутствует или повреждён. Пересчитайте заказ.")
            try:
                if len(raw) > 5_000_000: raise ValueError("Calculation too large")
                decoded = json.loads(raw) if raw.lstrip().startswith("{") else loads(raw)
                if not isinstance(decoded, dict): raise ValueError("Expected array")
            except (ValueError, UnicodeError, ArithmeticError, RecursionError):
                raise HTTPException(422,"Сохранённый расчёт отсутствует или повреждён. Пересчитайте заказ.")
            workbook = build_economy_xls(item, report, decoded)
            headers = {"Cache-Control":"no-store", "X-Content-Type-Options":"nosniff"}
            if report.download:
                headers["Content-Disposition"] = f'attachment; filename="order-economy-{identity}.xls"'
            return Response(workbook, media_type="application/vnd.ms-excel", headers=headers)
        if report.id in {"order_passport", "order_passport_wide"} and report.kind == "pdf":
            raw = item.calc_details or ""
            if not raw:
                raise HTTPException(422,"Сохранённый расчёт отсутствует или повреждён. Пересчитайте заказ.")
            try:
                if len(raw) > 5_000_000: raise ValueError("Calculation too large")
                decoded = json.loads(raw) if raw.lstrip().startswith("{") else loads(raw)
                if not isinstance(decoded, dict): raise ValueError("Expected array")
            except (ValueError, UnicodeError, ArithmeticError, RecursionError):
                raise HTTPException(422,"Сохранённый расчёт отсутствует или повреждён. Пересчитайте заказ.")
            blanks = db.scalars(select(Blank).where(Blank.order_id == item.id, Blank.deleted_at.is_(None)).order_by(Blank.id)).all()
            pdf = build_passport_pdf(item, report, blanks, decoded)
            headers = {"Cache-Control":"no-store", "X-Content-Type-Options":"nosniff"}
            if report.download:
                headers["Content-Disposition"] = f'attachment; filename="order-passport-{identity}.pdf"'
            return Response(pdf, media_type="application/pdf", headers=headers)
        if report.id != "order_transcript" or report.program != "ipc" or report.kind != "html":
            raise HTTPException(501,"Этот шаблон/формат ещё не перенесён.")
        try:
            raw = item.calc_details or ""
            if not raw: raise ValueError("No stored calculation")
            if len(raw)>5_000_000: raise ValueError("Calculation too large")
            decoded = json.loads(raw) if raw.lstrip().startswith("{") else loads(raw)
            if not isinstance(decoded,dict): raise ValueError("Expected array")
        except (ValueError, UnicodeError, ArithmeticError, RecursionError):
            raise HTTPException(422,"Сохранённый расчёт отсутствует или повреждён. Пересчитайте заказ.")
        content = php_print_r(decoded)
        html = '<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>' + escape(report.title) + '</title><style>*{margin:0;padding:0;font-family:Arial;font-size:8pt;color:#000}pre{font-size:1.5em;white-space:pre}</style></head><body><pre>' + escape(content) + '</pre></body></html>'
        headers = {"Cache-Control":"no-store","X-Content-Type-Options":"nosniff"}
        if report.download:
            headers["Content-Disposition"] = f'attachment; filename="{report.id}-{identity}.html"'
        return HTMLResponse(html,headers=headers)