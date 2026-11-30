"""Synthetic production references shared by Phase2 API/browser qualification."""
from datetime import date

from app.models import (Afterprint, AfterprintParameter, AfterprintStage,
    AfterprintStageMaterial, Compile, CompileStage, CompileStageMaterial, Material,
    Measure, Paper, PaperFormat, PaperType, Prepress, Price, Printer, PrinterField,
    PrinterProcess, PrinterProcessStage, Rate, Redaction)


def seed_production_references(db):
    db.add_all([
        Measure(id=97001, title='P2 units', short='P2-unit'),
        PaperType(id=97001, title='P2 paper type'),
        PaperFormat(id=97001, title='P2 sheet', width=640, height=900),
        Paper(id=97001, title='P2 stock', weight=81, type_id=97001, format_id=97001),
        Material(id=97001, title='P2 material', measure_id=97001, production_wide=True),
        Printer(id=97001, title='P2 press', production_book=True, production_poly=True, production_wide=True),
        PrinterField(id=97001, printer_id=97001, paper_format_id=97001, pieces=2,
                     width=300, height=400, paper_width=320, paper_height=450),
        PrinterProcess(id=97001, printer_id=97001, title='P2 separate', colors_front=2, colors_back=0),
        PrinterProcessStage(id=97001, printer_process_id=97001, title='P2 print stage',
                            colors=2, together=10, waste=2),
        Afterprint(id=97001, title='P2 finishing', production_book=True, production_poly=True, production_wide=True),
        AfterprintParameter(id=97001, afterprint_id=97001, title='P2 finishing count', value='1', parameter_type='text'),
        AfterprintStage(id=97001, afterprint_id=97001, title='P2 finish stage', together=1),
        AfterprintStageMaterial(afterprint_stage_id=97001, material_id=97001, quantity=1),
        Compile(id=97001, title='P2 binding', production_book=True, production_poly=True),
        CompileStage(id=97001, compile_id=97001, title='P2 binding stage', together=1),
        CompileStageMaterial(compile_stage_id=97001, material_id=97001, quantity=1),
        Prepress(id=97001, title='P2 design'), Redaction(id=97001, title='P2 edit'),
        Rate(usd=100, eur=125, actual_since=date(2099, 1, 1)),
    ])
    for kind, amount in [('Paper', 7), ('Material', 4), ('PrinterProcessStage', 2),
                         ('AfterprintStage', 3), ('Compile', 2), ('Prepress', 4), ('Redaction', 3)]:
        db.add(Price(priceable_type='App\\' + kind, priceable_id=97001,
                     amount=amount, currency='RUB', actual_since=date(2000, 1, 1)))
    db.commit()