"""Destino protegido: python3 -m unittest discover -s tests/es03 -v"""
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT/'scripts'))
from protected_blend import CONSTRAINTS, safe_output  # noqa: E402

V1 = 'blender/blockout/mascote_blockout_v01.blend'


class ProtectedBlendTest(unittest.TestCase):
    def test_every_protected_file_is_refused(self):
        items = json.loads((ROOT/CONSTRAINTS).read_text(encoding='utf-8'))['protected_files']
        self.assertGreaterEqual(len(items), 2)
        for item in items:
            for form in (item['path'], ROOT/item['path'], ROOT/'docs/..'/item['path']):
                with self.assertRaises(SystemExit):
                    safe_output(str(form))

    def test_missing_or_wrong_destination_is_refused(self):
        for value in (None, '', 'saida.stl'):
            with self.assertRaises(SystemExit):
                safe_output(value)

    def test_link_and_copy_of_protected_file_are_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            link, copy = Path(tmp)/'link.blend', Path(tmp)/'copia.blend'
            os.symlink(ROOT/V1, link)
            shutil.copy(ROOT/V1, copy)
            for path in (link, copy):
                with self.assertRaises(SystemExit):
                    safe_output(str(path))

    def test_new_file_is_accepted(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)/'novo.blend'
            self.assertEqual(safe_output(str(target)), target.resolve())

    def test_generator_checks_destination_before_touching_the_scene(self):
        source = (ROOT/'scripts/generate_blockout.py').read_text(encoding='utf-8')
        self.assertNotIn('mascote_blockout_v01.blend', source)
        self.assertLess(source.index('safe_output('), source.index('bpy.ops'))


if __name__ == '__main__':
    unittest.main()
