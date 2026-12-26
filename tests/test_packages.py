"""Test the exact files offered to teachers, without any network requests."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

from docx import Document
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
KIT = "gijimi-exam-kit"
DIST = ROOT / "downloads" / "v1.1.0"
PLATFORMS = ("chatgpt", "claude", "gemini", "codex")


class PackageTests(unittest.TestCase):
    def test_links_and_hashes(self):
        guide = (ROOT / "README.md").read_text(encoding="utf-8")
        manifest = (DIST / "SHA256SUMS.txt").read_text().splitlines()
        self.assertEqual(len(manifest), 4)
        for platform in PLATFORMS:
            self.assertIn(f"](#{platform})", guide)
            self.assertIn("### " + platform, guide.lower())
            file = DIST / f"{KIT}-{platform}.zip"
            self.assertIn("/raw/refs/heads/main/" + file.relative_to(ROOT).as_posix() + ")", guide)
            self.assertIn(f"{hashlib.sha256(file.read_bytes()).hexdigest()}  {file.name}", manifest)
        self.assertEqual(len(re.findall(r"^\x60{3}text$", guide, re.M)), 5)

    def test_unpacked_tools(self):
        for target in PLATFORMS:
            with self.subTest(target=target), tempfile.TemporaryDirectory() as tmp:
                dest = Path(tmp)
                prefix = "" if target == "gemini" else KIT + "/"
                members = {"SKILL.md", "LICENSE.txt", "requirements.txt",
                           "scripts/diagnose.py", "scripts/paper.py", "scripts/formula.py"}
                if target == "codex":
                    members.add("agents/openai.yaml")
                with ZipFile(DIST / f"{KIT}-{target}.zip") as z:
                    self.assertIsNone(z.testzip())
                    self.assertCountEqual(z.namelist(), [prefix + name for name in members])
                    for name in members:
                        src = ROOT / KIT / ("LICENSE" if name == "LICENSE.txt" else name)
                        if name == "requirements.txt":
                            src = ROOT / name
                        self.assertEqual(z.read(prefix + name), src.read_bytes())
                    z.extractall(dest)
                kit = dest / prefix
                self.assertTrue((kit / "SKILL.md").read_text(encoding="utf-8").startswith(
                    "---\nname: gijimi-exam-kit\n"))
                def run(script, *args):
                    return subprocess.check_output([sys.executable, kit / "scripts" / script, *args],
                                                   cwd=dest, encoding="utf-8")
                stats = json.loads(run("diagnose.py", ROOT / "examples/records.json"))
                self.assertEqual(stats["below"], 2)
                self.assertEqual(stats["groups"]["low"]["discuss"], ["2", "4"])
                self.assertEqual([i["error_pct"] for i in stats["groups"]["low"]["items"]],
                                 [0, 100, 0, 50])
                for kind, size in (("week", 4), ("tutor", 6)):
                    out = dest / kind
                    run("paper.py", ROOT / f"examples/{kind}.json", out)
                    teacher = Document(out / "teacher.docx")
                    student = Document(out / "student.docx")
                    self.assertEqual(len(teacher.tables[0].rows), size + 1)
                    self.assertFalse(student.tables)
                    self.assertNotIn("解題重點", student._element.xml)
                    fixed = out / "fixed.docx"
                    run("formula.py", out / "student.docx", fixed)
                    plus = [r for r in Document(fixed)._element.iter(qn("m:r"))
                            if r.findtext(qn("m:t")) == "+"]
                    self.assertTrue(plus)
                    for r in plus:
                        self.assertEqual(r.find(".//" + qn("m:sty")).get(qn("m:val")), "p")


if __name__ == "__main__":
    unittest.main()
