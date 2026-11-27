import unittest

from app.calculation_snapshot import normalize_snapshot, print_iterations, production_materials


class CalculationSnapshotTests(unittest.TestCase):
    def test_v2_print_iterations_are_not_reduced_to_the_last_run(self):
        snapshot = {'_snapshot_version': 2, 'blanks': {1: {'details': {
            'print_iterations': [
                {'index': 0, 'pl_start': 10, 'pl_count': 11, 'details': {'stages': [{'cost': '3'}]}},
                {'index': 1, 'pl_start': 20, 'pl_count': 21, 'details': {'stages': [{'cost': '4'}]}},
            ],
            'compile': {'ignored': True},
        }}}}
        normalized = normalize_snapshot(snapshot)
        self.assertEqual(len(normalized['blanks'][1]['details']['print_iterations']), 2)
        self.assertEqual([item['pl_count'] for item in normalized['blanks'][1]['details']['print_iterations']], [11, 21])
        self.assertEqual(normalized['source_snapshot_version'], 2)

    def test_legacy_and_early_snapshots_are_read_without_mutation(self):
        legacy = {'blanks': {1: {'details': {'print': {0: {'stages': []}, 1: {'stages': []}}}}}}
        before = repr(legacy)
        normalized = normalize_snapshot(legacy)
        self.assertEqual(len(normalized['blanks'][1]['details']['print_iterations']), 2)
        self.assertEqual(repr(legacy), before)
        early = {'blanks': {1: {'details': {'print': {'stages': []}}}}}
        self.assertEqual(print_iterations(early['blanks'][1]['details'])[0]['completeness'], 'unknown')

    def test_material_adapter_keeps_afterprint_units_and_compilation_once(self):
        snapshot = {'compile': {1: {'stages': {2: {'materials': {9: {'id': 9, 'measure': 'шт'}}}}}},
                    'blanks': {1: {'details': {'afterprint': [{'steps': [{'details': {
                        'stages': [{'materials': [{'id': 8, 'measure': 'мл'}]}]}}]}]}}}}
        materials = list(production_materials(snapshot))
        self.assertEqual([item['id'] for item in materials], [8, 9])
        self.assertEqual([item['measure'] for item in materials], ['мл', 'шт'])

    def test_calculation_response_and_report_adapter_keep_every_component(self):
        current = {'snapshot_version': 2, 'components': {'paper': '10', 'print': '20'},
                   'blanks': {1: {'details': {'production': {'colors_front': 4},
                       'print_iterations': [{'index': 0}, {'index': 1}]}}}}
        normalized = normalize_snapshot(current)
        self.assertEqual(normalized['components']['print'], '20')
        self.assertEqual(len(normalized['blanks'][1]['details']['print_iterations']), 2)


if __name__ == '__main__':
    unittest.main()