"""Regressões da integração DOC-01: ROADMAP, backlogs G2/G3/G4 e decisões.

Executar: python3 -m unittest discover -s tests/es03 -v
"""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "scripts/es03"))
from validate_kit import validate  # noqa: E402

G2 = "engineering/specifications/backlog_g2.json"
G34 = "engineering/specifications/backlog_g3_g4.json"


class RoadmapSyncTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.copy = Path(temp.name) / "repo"
        shutil.copytree(ROOT, self.copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def edit_json(self, path, operation):
        p = self.copy / path
        payload = json.loads(p.read_text(encoding="utf-8"))
        operation(payload)
        p.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def error_codes(self):
        return {code for code, _ in validate(self.copy)[0]}

    def test_roadmap_ready_tasks(self):
        data = json.loads((self.copy / G34).read_text(encoding="utf-8"))
        ids = {t["task_id"] for t in data["tasks"] if t["can_start_now"]}
        self.assertEqual(ids, {"G3-01", "G3-02", "G3-03", "G3-06a"})

    def test_g2_absorption(self):
        data = json.loads((self.copy / G2).read_text(encoding="utf-8"))
        tasks = {t["task_id"]: t for t in data["tasks"]}
        for old, new in {
            "G2-02": "G2-11",
            "G2-04": "G2-14",
            "G2-05": "G2-14",
            "G2-06": "G2-14",
            "G2-07": "G2-15",
            "G2-08": "G2-15",
            "G2-09": "G2-16",
        }.items():
            self.assertEqual(tasks[old]["absorbed_by"], new)
        self.assertEqual(set(tasks["G2-10"]["dependencies"]),
                         {"G2-12", "G2-13", "G2-14", "G2-15", "G2-16"})

    def test_g3_missing_dependency_is_rejected(self):
        def inject(doc):
            next(t for t in doc["tasks"] if t["task_id"] == "G3-06c")["dependencies"] = ["G3-DOES-NOT-EXIST"]
        self.edit_json(G34, inject)
        self.assertIn("E_BACKLOG", self.error_codes())

    def test_g3_inconsistent_ready_flag_is_rejected(self):
        def inject(doc):
            next(t for t in doc["tasks"] if t["task_id"] == "G3-04")["can_start_now"] = True
        self.edit_json(G34, inject)
        self.assertIn("E_BACKLOG", self.error_codes())

    def test_unknown_absorbed_target_is_rejected(self):
        def inject(doc):
            next(t for t in doc["tasks"] if t["task_id"] == "G2-07")["absorbed_by"] = "G2-XXX"
        self.edit_json(G2, inject)
        self.assertIn("E_BACKLOG", self.error_codes())


if __name__ == "__main__":
    unittest.main()
