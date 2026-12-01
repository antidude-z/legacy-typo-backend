"""F05 API/storage regressions on disposable SQLite with real sessions."""
from sqlalchemy import select

from app.infrastructure.models import Afterprint, AfterprintParameter, AfterprintParameterValue, Blank, BlankAfterprint, Order
from app.orders.orders import afterprint_count
from tests.test_review_employee_authorization import EmployeeAuthorizationReviewTests


class AfterprintParameterTests(EmployeeAuthorizationReviewTests):
    def setUp(self):
        super().setUp()
        self.grant('view_menu_orders', 'edit_orders')
        self.db.add_all([
            Order(id=10, title='Parameters', order_type='poly', status_id=1, printing=100),
            Afterprint(id=1, title='Fold', production_poly=True),
            AfterprintParameter(id=20, afterprint_id=1, title='Count', value='2', parameter_type='text'),
            AfterprintParameter(id=10, afterprint_id=1, title='Select', value='30', parameter_type='select'),
            AfterprintParameterValue(id=30, afterprint_parameter_id=10, value='Choice', weight=1),
        ])
        self.db.commit()

    def create(self, entry):
        return self.client.post('/api/orders/10/blanks', headers=self.headers,
                                json={'title':'Blank','details_per_sheet':1,'afterprints':[entry]})

    def test_object_roundtrip_order_edit_and_copy(self):
        response = self.create({'id':1,'active':True,'parameters':{'10':'30','20':'3'},'parameter_order':['20','10']})
        self.assertEqual(response.status_code, 200, response.text)
        identity = response.json()['id']
        path = f'/api/orders/10/blanks/{identity}'
        detail = self.client.get(path).json()['item']
        entry = detail['afterprints'][0]
        self.assertEqual(entry['parameters'], {'20':'3','10':'30'})
        self.assertEqual(entry['parameter_order'], ['20','10'])
        row = self.db.scalar(select(BlankAfterprint).where(BlankAfterprint.blank_id==identity))
        self.assertEqual(afterprint_count(row.parameters), 3)
        original = row.parameters
        response = self.client.patch(path, headers=self.headers, json=detail)
        self.assertEqual(response.status_code, 200, response.text)
        self.db.refresh(row)
        self.assertEqual(row.parameters, original)
        response = self.client.patch(path, headers=self.headers,
                                     json={'afterprints':[{'id':1,'active':True,'parameters':{'10':'30','20':'4'}}]})
        self.assertEqual(response.status_code, 200, response.text)
        self.db.refresh(row)
        self.assertEqual(afterprint_count(row.parameters), 4)
        copied = self.client.post(path+'/copy', headers=self.headers)
        self.assertEqual(copied.status_code, 200, copied.text)
        copy = self.client.get(f'/api/orders/10/blanks/{copied.json()["id"]}').json()['item']
        self.assertEqual(copy['afterprints'][0]['parameters'], {'20':'4','10':'30'})

    def test_checkbox_defaults(self):
        response = self.create({'id':1,'active':True})
        self.assertEqual(response.status_code, 200, response.text)
        detail = self.client.get(f'/api/orders/10/blanks/{response.json()["id"]}').json()['item']
        self.assertEqual(detail['afterprints'][0]['parameters'], {'10':'30','20':'2'})

    def test_invalid_values_are_422_before_any_write(self):
        for entry in [None, {'id':999}, {'id':True}, {'id':1,'active':'yes'},
                      *({'id':1,'parameters':v} for v in ['serialized',[],None,{'999':'2'},{'20':{}},{'20':True},{'10':'999'}]),
                      {'id':1,'parameters':{'20':'2'},'parameter_order':[]}]:
            response = self.create(entry)
            self.assertEqual(response.status_code, 422, (entry,response.text))
            self.assertIsNone(self.db.scalar(select(Blank)))

    def test_invalid_update_preserves_blank_and_historical_bytes(self):
        blank = Blank(order_id=10, title='Before', details_per_sheet=1, pages_per_sheet=0,
                      details_per_blank=1, different_details=1, cutting=1)
        self.db.add(blank); self.db.flush()
        row = BlankAfterprint(blank_id=blank.id, afterprint_id=1, active=True, parameters='not decodable')
        self.db.add(row); self.db.commit()
        path = f'/api/orders/10/blanks/{blank.id}'
        response = self.client.patch(path, headers=self.headers, json={
            'title':'Must not save', 'afterprints':[{'id':1,'active':True,'parameters':{}}]})
        self.assertEqual(response.status_code, 422, response.text)
        self.db.refresh(blank); self.db.refresh(row)
        self.assertEqual(blank.title, 'Before')
        self.assertEqual(row.parameters, 'not decodable')
        detail = self.client.get(path).json()['item']
        detail['afterprints'] = [{'id':1,'active':True}]
        response = self.client.patch(path, headers=self.headers, json=detail)
        self.assertEqual(response.status_code, 200, response.text)
        self.db.refresh(row)
        self.assertEqual(row.parameters, 'not decodable')

    def test_safe_decoder_rejects_objects_and_preserves_array_order(self):
        from app.production.blank_afterprints import decode_parameters
        for raw in ['O:1:"X":0:{}', 'a:1:{i:1;O:1:"X":0:{}}', '{"20":{}}', '[true]', 'a:1:{i:1;s:2:"x";}']:
            with self.assertRaises(ValueError):
                decode_parameters(raw)
        self.assertEqual(list(decode_parameters('{"20":"3","10":"2"}')), ['20','10'])
        self.assertEqual(decode_parameters('["3","2"]'), {'0':'3','1':'2'})

    def test_historical_php_json_unknown_keys_and_malformed_preservation(self):
        for raw in ['a:2:{i:20;s:1:"3";i:99;s:8:"тест";}', '{"20":"3","99":"тест"}', 'broken legacy data']:
            blank = Blank(order_id=10,title='Historical',details_per_sheet=1)
            self.db.add(blank); self.db.flush()
            row = BlankAfterprint(blank_id=blank.id,afterprint_id=1,active=True,parameters=raw)
            self.db.add(row); self.db.commit()
            path = f'/api/orders/10/blanks/{blank.id}'
            detail = self.client.get(path).json()['item']
            entry = detail['afterprints'][0]
            if raw == 'broken legacy data':
                self.assertIsNone(entry['parameters'])
                self.assertEqual(entry['parameters_error'], 'undecodable_historical_parameters')
                entry.pop('parameters')
                response = self.client.patch(path,headers=self.headers,json={'afterprints':[entry]})
            else:
                self.assertEqual(entry['parameters']['99'], 'тест')
                response = self.client.patch(path,headers=self.headers,json={'afterprints':[entry]})
            self.assertEqual(response.status_code, 200, response.text)
            self.db.refresh(row)
            self.assertEqual(row.parameters, raw)
            if raw == 'broken legacy data':
                self.assertEqual(row.parameters, raw)
            else:
                self.assertEqual(afterprint_count(row.parameters), 3)
            before = row.parameters
            response = self.client.patch(path,headers=self.headers,json={'title':'Only title'})
            self.assertEqual(response.status_code, 200, response.text)
            self.db.refresh(row); self.assertEqual(row.parameters,before)