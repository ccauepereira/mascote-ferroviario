"""Testes do validador ES-03, com casos inválidos injetados numa cópia temporária.

python3 -m unittest discover -s tests/es03 -v
"""
import hashlib
import importlib.util
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT/'scripts/es03'))
from validate_kit import validate  # noqa: E402

REGIONS = 'engineering/specifications/anatomy_regions.json'
DEPS = 'engineering/specifications/region_dependencies.json'
DETAILS = 'engineering/specifications/face_details.json'
BODY = 'engineering/specifications/body_details.json'
COLORS = 'engineering/specifications/color_map.json'
MEASURES = 'engineering/measurements/v02_measurements.csv'


class KitTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.copy = Path(tmp.name)/'repo'
        shutil.copytree(ROOT, self.copy, ignore=shutil.ignore_patterns('.git', '__pycache__'))

    def codes(self):
        return {code for code, _ in validate(self.copy)[0]}

    def edit(self, name, old, new):
        path = self.copy/name
        text = path.read_text(encoding='utf-8')
        self.assertIn(old, text, f'trecho do teste não encontrado em {name}')
        path.write_text(text.replace(old, new, 1), encoding='utf-8')

    def edit_json(self, name, change):
        path = self.copy/name
        data = json.loads(path.read_text(encoding='utf-8'))
        change(data)
        path.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')

    def test_delivered_kit_is_valid(self):
        self.assertEqual(validate(self.copy)[0], [])

    def test_broken_json(self):
        (self.copy/REGIONS).write_text('{"regions": [', encoding='utf-8')
        self.assertIn('E_JSON', self.codes())

    @unittest.skipUnless(importlib.util.find_spec('jsonschema'), 'validação formal pendente: jsonschema ausente')
    def test_missing_required_field(self):
        self.edit_json(REGIONS, lambda d: d['regions'][0].pop('acceptance'))
        self.assertIn('E_SCHEMA', self.codes())

    def test_invalid_interface_contract(self):
        self.edit_json('engineering/interfaces/body_interfaces.json', lambda d: d['interfaces'].pop())
        self.assertIn('E_INTERFACE', self.codes())

    def test_duplicate_region_id(self):
        self.edit_json(REGIONS, lambda d: d['regions'][1].update(id=d['regions'][0]['id']))
        self.assertIn('E_DUP_ID', self.codes())

    def test_unknown_region_reference(self):
        self.edit_json(DEPS, lambda d: d['dependencies'][0].update(depends_on='HEAD-HORN'))
        self.assertIn('E_REGION_REF', self.codes())

    def test_unknown_requirement(self):
        self.edit_json(REGIONS, lambda d: d['regions'][0].update(requirements=['RA-099']))
        self.assertIn('E_REQUIREMENT', self.codes())

    def test_missing_body_detail(self):
        self.edit_json(BODY, lambda d: next(i for i in d['details'] if i['id'] == 'B27').update(id='B31'))
        self.assertIn('E_DETAIL', self.codes())

    @unittest.skipUnless(importlib.util.find_spec('jsonschema'), 'validação formal pendente: jsonschema ausente')
    def test_body_vein_thinner_than_print_limit(self):
        self.edit_json(BODY, lambda d: next(i for i in d['details'] if i['id'] == 'B1')['operations'][0].update(width=.5))
        self.assertIn('E_SCHEMA', self.codes())

    def test_color_out_of_palette(self):
        self.edit_json(COLORS, lambda d: d['regions'][0].update(material_color='azul'))
        self.assertIn('E_COLOR', self.codes())

    def test_unknown_color_boundary(self):
        self.edit_json(COLORS, lambda d: d['regions'][1]['color_boundary'].append('camisa.inventada'))
        self.assertIn('E_COLOR', self.codes())

    def test_boundary_groove_stays_off(self):
        self.edit_json(COLORS, lambda d: d['parameters']['boundary_groove'].update(enabled=True))
        self.assertIn('E_COLOR', self.codes())

    def test_conscious_deviation_removed(self):
        self.edit_json(COLORS, lambda d: d['conscious_deviations'][0].update(decision='UD-027'))
        self.assertIn('E_COLOR', self.codes())

    def test_missing_approved_detail(self):
        self.edit_json(DETAILS, lambda d: next(i for i in d['details'] if i['id'] == 'P13').update(id='P31'))
        self.assertIn('E_DETAIL', self.codes())

    def test_detail_below_print_limit(self):
        self.edit_json(DETAILS, lambda d: d['details'][0].update(target_depth_mm=.3))
        self.assertIn('E_DETAIL', self.codes())

    def test_changed_detail_needs_regenerated_doc(self):
        self.edit_json(DETAILS, lambda d: d['details'][0].update(intensity=.5))
        self.assertIn('E_DERIVED', self.codes())

    def test_circular_dependency(self):
        self.edit_json(DEPS, lambda d: d['dependencies'].append(
            {'region_id': 'HEAD-CRANIUM', 'depends_on': 'HEAD-TEETH', 'type': 'test', 'evidence': 'ciclo'}))
        self.assertIn('E_CYCLE', self.codes())

    def test_non_numeric_measure(self):
        self.edit(MEASURES, ',51.09,mm', ',cinquenta,mm')
        self.assertIn('E_NUMBER', self.codes())

    def test_wrong_unit(self):
        self.edit(MEASURES, ',51.09,mm', ',51.09,cm')
        self.assertIn('E_UNIT', self.codes())

    def test_measure_without_method(self):
        self.edit(MEASURES, 'extensão X da camisa,', ',')
        self.assertIn('E_ORIGIN', self.codes())

    def test_changed_blend_is_detected(self):
        with open(self.copy/'blender/blockout/mascote_blockout_v02.blend', 'ab') as f:
            f.write(b'x')
        self.assertIn('E_PRESERVATION', self.codes())

    def test_private_image_in_kit(self):
        source = self.copy/'inspection/blockout_v02/01_frontal.png'
        shutil.copy(source, self.copy/'docs/reverse_engineering/referencia.png')
        self.assertIn('E_RESTRICTED_IMAGE', self.codes())

    def test_private_folder_needs_gitignore(self):
        folder = self.copy/'references/private'
        folder.mkdir(parents=True, exist_ok=True)
        image = folder/'ref.jpg'
        image.write_bytes(b'referencia de teste')
        digest = hashlib.sha256(image.read_bytes()).hexdigest()
        self.edit_json('engineering/specifications/master_spec.json',
                       lambda d: d['references'][0].update(sha256=digest))
        self.assertNotIn('E_RESTRICTED_IMAGE', self.codes())
        self.edit('.gitignore', '/references/private/', '# removido')
        self.assertIn('E_RESTRICTED_IMAGE', self.codes())

    def test_stale_generated_document(self):
        self.edit('docs/reverse_engineering/TAIL.md', '# Atlas', '# Atlas editado')
        self.assertIn('E_DERIVED', self.codes())

    def test_landmark_outside_image(self):
        self.edit('engineering/measurements/landmarks_2d.csv', 'front,535,12,', 'front,5350,12,')
        self.assertIn('E_NUMBER', self.codes())


if __name__ == '__main__':
    unittest.main()
