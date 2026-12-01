"""Reported reference cancellation fixes: validate before persisting new objects."""
from app.infrastructure.models import Paper, PaperType, PaperFormat, Printer, PrinterProcess, PrinterProcessStage
from tests.test_reference_dictionaries import ReferenceDictionaryTests


class ManualReportCreationTests(ReferenceDictionaryTests):
    def test_validated_printer_process_and_stage_creation(self):
        before = self.db.query(Printer).count()
        self.assertEqual(self.client.post('/api/references/printers', json={'title':''}).status_code, 422)
        self.assertEqual(self.db.query(Printer).count(), before)
        response = self.client.post('/api/references/printers', json={'title':'New press','production_poly':True})
        self.assertEqual(response.status_code, 200, response.text)
        printer = response.json()['id']
        base = f'/api/references/printers/{printer}/processes'
        response = self.client.post(base, json={'title':'New process','rejection':0,'colors_front':1,'colors_back':0,'resolution':0})
        self.assertEqual(response.status_code, 200, response.text)
        process = response.json()['id']
        stage = f'{base}/{process}/stages'
        response = self.client.post(stage, json={'title':'Stage','together':0,'colors':1,'waste':0})
        self.assertEqual(response.status_code, 422, response.text)
        self.assertEqual(self.db.query(PrinterProcessStage).count(), 0)
        response = self.client.post(stage, json={'title':'Stage','together':1,'colors':1,'waste':2})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(self.db.get(PrinterProcessStage, response.json()['id']).printer_process_id, process)
        self.assertEqual(self.db.get(PrinterProcess, process).printer_id, printer)
        self.permission_mock.side_effect = lambda permission: permission == 'view_menu_references_printers'
        for path, values in (
            ('/api/references/printers', {'title':'Denied press'}),
            (base, {'title':'Denied process','rejection':0,'colors_front':1,'colors_back':0,'resolution':0}),
            (stage, {'title':'Denied stage','together':1,'colors':1,'waste':0}),
        ):
            counts = (self.db.query(Printer).count(), self.db.query(PrinterProcess).count(), self.db.query(PrinterProcessStage).count())
            self.assertEqual(self.client.post(path, json=values).status_code, 403)
            self.assertEqual(counts, (self.db.query(Printer).count(), self.db.query(PrinterProcess).count(), self.db.query(PrinterProcessStage).count()))
        self.permission_mock.side_effect = None
        self.permission_mock.return_value = False
        self.assertEqual(self.client.post(base, json={}).status_code, 403)

    def test_paper_saved_only_with_valid_references(self):
        self.db.add_all([PaperType(id=99201,title='Manual type'), PaperFormat(id=99201,title='Manual format',width=200,height=300)])
        self.db.commit()
        count = self.db.query(Paper).count()
        response = self.client.post('/api/references/paper', json={'type_id':99201,'format_id':0,'weight':80})
        self.assertEqual(response.status_code, 422, response.text)
        self.assertEqual(self.db.query(Paper).count(), count)
        response = self.client.post('/api/references/paper', json={'type_id':99201,'format_id':99201,'weight':80})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(self.db.query(Paper).count(), count + 1)
        self.permission_mock.return_value = False
        self.assertEqual(self.client.post('/api/references/paper', json={}).status_code, 403)