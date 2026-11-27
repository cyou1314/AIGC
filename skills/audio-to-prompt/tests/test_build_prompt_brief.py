"""Regression tests for the intermediate audio-to-prompt brief contract."""
import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build_prompt_brief.py"
spec = importlib.util.spec_from_file_location("build_prompt_brief", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class BriefContractTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "transcript.txt"
        self.text = "[00:00] 甲：不要改对白。\n" + "前段内容 repeated words " * 70 + "\n[01:15] 乙：最后的关键交接不能丢失。"
        self.path.write_text("\ufeff" + self.text, encoding="utf-8")

    def test_full_transcript_in_every_mode(self):
        for language in ("zh", "en"):
            for medium in ("video", "image", "generic"):
                with self.subTest(language=language, medium=medium):
                    args = argparse.Namespace(transcript=self.path, medium=medium, language=language, emotion="", style="")
                    brief = module.build_brief(args)
                    self.assertEqual(brief["schema_version"], 2)
                    self.assertEqual(brief["status"], "needs_fusion")
                    self.assertEqual(brief["transcript"], self.text)
                    self.assertEqual(brief["transcript_path"], str(self.path.resolve()))
                    self.assertIn(self.text, brief["generation_request"])
                    self.assertNotIn("final_prompt", brief)
                    self.assertLessEqual(len(brief["transcript_summary"]), 420)
                    self.assertEqual(brief["prompt_materials"]["subject"], "")
                    markdown = module.to_markdown(brief)
                    self.assertIn(self.text, markdown)
                    self.assertNotIn("## 最终提示词", markdown)
                    self.assertNotIn("## Final Prompt", markdown)
                    self.assertTrue("待专业融合" in markdown or "needs specialist fusion" in markdown)

    def test_cli_json(self):
        result = subprocess.run([sys.executable, str(SCRIPT), str(self.path), "--json"], check=True, capture_output=True, text=True)
        brief = json.loads(result.stdout)
        self.assertEqual(brief["transcript"], self.text)
        self.assertEqual(brief["status"], "needs_fusion")
        self.assertNotIn("_headings", brief)
        self.assertNotIn("final_prompt", brief)

    def test_cli_markdown_file(self):
        out = Path(self.tmp.name) / "brief.md"
        subprocess.run([sys.executable, str(SCRIPT), str(self.path), "--language", "en", "--out", str(out)], check=True, capture_output=True, text=True)
        text = out.read_text(encoding="utf-8")
        self.assertIn(self.text, text)
        self.assertIn("Not a Final Generation Prompt", text)


if __name__ == "__main__":
    unittest.main()
