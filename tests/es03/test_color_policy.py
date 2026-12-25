"""Regressões documentais para decisões multipartes UD-022 a UD-025."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DECISIONS = ROOT / "docs/decisions/USER_DECISIONS.md"
G2 = ROOT / "engineering/specifications/backlog_g2.json"
G34 = ROOT / "engineering/specifications/backlog_g3_g4.json"
BRIEF = ROOT / "docs/decisions/briefing_color_modules_g2_15_g3.md"


class ColorPolicyTest(unittest.TestCase):
    def test_all_four_decisions_are_recorded_once(self):
        content = DECISIONS.read_text(encoding="utf-8")
        for number in range(22, 26):
            self.assertEqual(content.count(f"| UD-{number:03d} |"), 1)

    def test_g2_15_cannot_start_before_g2_14(self):
        tasks = {t["task_id"]: t for t in json.loads(G2.read_text(encoding="utf-8"))["tasks"]}
        self.assertIn("G2-14", tasks["G2-15"]["dependencies"])
        self.assertEqual(tasks["G2-15"]["status"], "planned")
        self.assertIn("blender/blockout/mascote_sculpt_v07_2.blend", tasks["G2-15"]["protected_files"])
        self.assertIn("engineering/interfaces/body_interfaces.json", tasks["G2-15"]["input_files"])

    def test_g3_cost_task_does_not_assume_20_parts_is_fixed(self):
        tasks = {t["task_id"]: t for t in json.loads(G34.read_text(encoding="utf-8"))["tasks"]}
        self.assertIn("UD-024", tasks["G3-01"]["objective"])
        self.assertIn("G2-10", tasks["G3-04"]["dependencies"])

    def test_brief_requires_no_v6_edits(self):
        brief = BRIEF.read_text(encoding="utf-8")
        self.assertIn("UD-022", brief)
        self.assertIn("UD-025", brief)
        self.assertIn("não cortar, perfurar nem salvar mudanças sobre V6", brief)


if __name__ == "__main__":
    unittest.main()
