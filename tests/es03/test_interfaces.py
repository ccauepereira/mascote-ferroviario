"""Testes do contrato de interfaces da V7. As falhas são injetadas em cópias; o contrato canônico não muda.

python3 -m unittest discover -s tests/es03 -v
"""
import hashlib
import json
import math
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT/'scripts/sculpt_v07'))
import validate_interfaces as I  # noqa: E402

FIRST = 'engineering/interfaces/body_interfaces_v1_0_0.json'      # o último contrato com a cauda
digest = lambda: hashlib.sha256((ROOT/I.CONTRACT).read_bytes()).hexdigest()


class InterfaceTest(unittest.TestCase):
    def setUp(self):
        self.before = digest()

    def tearDown(self):
        self.assertEqual(digest(), self.before, 'o contrato canônico foi alterado pelo teste')

    def codes(self, change=None, contract=I.CONTRACT):
        """Códigos de erro do contrato com `change(doc, {id: interface})` aplicado numa cópia."""
        doc = json.loads((ROOT/contract).read_text(encoding='utf-8'))
        if change:
            change(doc, {i['interface_id']: i for i in doc['interfaces']})
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/'contrato.json'
            path.write_text(json.dumps(doc, ensure_ascii=False), encoding='utf-8')
            return {code for code, _ in I.check(ROOT, path)}

    def test_canonical_contract_is_valid(self):
        self.assertEqual(I.check(ROOT), [])

    def test_approved_contract_is_frozen(self):
        doc = json.loads((ROOT/I.CONTRACT).read_text(encoding='utf-8'))
        self.assertEqual(doc['status'], 'frozen')
        self.assertEqual({i['approval_status'] for i in doc['interfaces']}, {'frozen'})
        self.assertEqual({i['manufacturing_clearance_status'] for i in doc['interfaces']}, {'pending'})

    def test_missing_interface(self):
        self.assertIn('I_MISSING', self.codes(lambda d, i: d['interfaces'].remove(i['shirt_hem'])))

    def test_archived_contract_is_valid(self):
        self.assertEqual(I.check(ROOT, ROOT/FIRST), [])
        self.assertIn('I_MISSING', self.codes(lambda d, i: d['interfaces'].remove(i['tail_root']), FIRST))

    def test_only_the_tail_left_the_contract(self):
        old, new = (json.loads((ROOT/p).read_text(encoding='utf-8')) for p in (FIRST, I.CONTRACT))
        self.assertEqual([i for i in old['interfaces'] if i['interface_id'] not in I.TAIL], new['interfaces'])

    def test_retired_interface_cannot_come_back(self):
        tail = next(i for i in json.loads((ROOT/FIRST).read_text(encoding='utf-8'))['interfaces'] if i['interface_id'] == 'tail_root')
        self.assertIn('I_RETIRED', self.codes(lambda d, i: d['interfaces'].append(tail)))
        self.assertIn('I_RETIRED', self.codes(lambda d, i: d.pop('retired_interfaces')))

    def test_null_normal(self):
        self.assertIn('I_NORMAL', self.codes(lambda d, i: i['neck'].update(normal_vector=[0, 0, 0])))

    def test_negative_dimension(self):
        self.assertIn('I_DIMENSION', self.codes(lambda d, i: i['left_arm']['nominal_dimensions_mm'].update(width_u=-19)))

    def test_altered_dimension(self):
        self.assertIn('I_DIMENSION', self.codes(lambda d, i: i['left_arm']['nominal_dimensions_mm'].update(width_u=21.5)))

    def test_wrong_unit(self):
        self.assertIn('I_UNIT', self.codes(lambda d, i: d.update(unit='cm')))

    def test_unknown_object(self):
        self.assertIn('I_OBJECT', self.codes(lambda d, i: i['right_sole'].update(source_object='Bota D')))

    def test_text_coordinate(self):
        self.assertIn('I_COORDINATE', self.codes(lambda d, i: i['right_ankle'].update(position_mm=['24', -5, 27])))

    def test_infinite_coordinate(self):
        self.assertIn('I_COORDINATE', self.codes(lambda d, i: i['right_ankle'].update(position_mm=[math.inf, -5, 27])))

    def test_duplicate_interface(self):
        self.assertIn('I_DUPLICATE', self.codes(lambda d, i: d['interfaces'].append(i['neck'])))

    def test_swapped_sides(self):
        def swap(d, i):
            i['left_sole']['interface_id'], i['right_sole']['interface_id'] = 'right_sole', 'left_sole'
        self.assertIn('I_SIDE', self.codes(swap))

    def test_moved_interface(self):
        self.assertIn('I_POSITION', self.codes(lambda d, i: i['right_arm'].update(position_mm=[37.5, -9.281, 127.514])))

    def test_interface_outside_object(self):
        """Dentro da caixa da peça, um deslocamento central só aparece medindo a malha: ver scripts/sculpt_v07/sabotage.py."""
        self.assertIn('I_POSITION', self.codes(lambda d, i: i['tail_segment'].update(position_mm=[0, -30, 105]), FIRST))

    def test_flipped_axes(self):
        self.assertIn('I_AXES', self.codes(lambda d, i: i['shirt_hem'].update(tangent_reference=[-1, 0, 0])))

    def test_other_geometry(self):
        self.assertIn('I_GEOMETRY', self.codes(lambda d, i: d.update(geometry_git_blob='a'*40)))

    def test_revision_item_is_checked_against_its_own_geometry(self):
        self.assertIn('I_ORIGIN', self.codes(lambda d, i: i['tail_segment'].update(source_geometry_blob=d['geometry_git_blob']), FIRST))

    def test_unknown_revision_file(self):
        self.assertIn('I_GEOMETRY', self.codes(lambda d, i: i['tail_segment'].update(source_geometry_file='blender/blockout/outra.blend'), FIRST))

    def test_tail_segment_on_the_right_side(self):
        self.assertIn('I_SIDE', self.codes(lambda d, i: i['tail_segment'].update(position_mm=[20.0, -35, 45]), FIRST))

    def test_invented_commit(self):
        self.assertIn('I_ORIGIN', self.codes(lambda d, i: d.update(geometry_source_commit='0'*40)))


if __name__ == '__main__':
    unittest.main()
