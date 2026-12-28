"""The Brahma Sutra page: its data must stay true to the texts it quotes.

The study file quotes the commentaries line by line and names the passage each
line is from. These tests fail when a quoted line is not in that passage any
more, when the sutra index no longer matches the commentary files, and when
the split of the Tantradipika and the Sutradipika can no longer be rebuilt.
"""
import json
import os
import shutil
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TOOLS = os.path.join(ROOT, "tools", "brahmasutra")
BS = os.path.join(ROOT, "data", "darshana", "vedanta", "dvaita", "DvaitaVedantaIn",
                  "sutra_prasthana", "brahma_sutra")


def run(*args):
    p = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


class TestBrahmaSutraData(unittest.TestCase):
    def test_every_quoted_line_is_in_the_passage_it_names(self):
        code, out = run(sys.executable, os.path.join(TOOLS, "check_study.py"))
        self.assertEqual(code, 0, out)

    def test_index_matches_the_commentary_files(self):
        code, out = run(sys.executable, os.path.join(TOOLS, "build_study_index.py"), "--check")
        self.assertEqual(code, 0, out)

    def test_sutra_layers_rebuild_to_the_same_files(self):
        code, out = run(sys.executable, os.path.join(TOOLS, "build_sutra_layers.py"), "--check")
        self.assertEqual(code, 0, out)

    def test_sutra_list_follows_the_bhashya_where_the_lead_ruled(self):
        """Ruled on 28 Dec 2026; the older list differed from the bhashya here."""
        with open(os.path.join(BS, "sutra", "data.json"), encoding="utf-8") as f:
            text = {u["ref"]: u["text"] for u in json.load(f)["units"]}
        self.assertIn("अशुद्धमिति", text["3.1.27"])
        self.assertIn("रेतः", text["3.1.28"])
        self.assertTrue(text["3.2.33"].startswith("दर्शनात्"), text["3.2.33"])
        self.assertFalse([r for r, t in text.items() if "सामान्यात्तु" in t])
        for ref, start in (("4.4.5", "ब्राह्मेण"), ("4.4.6", "चिति"), ("4.4.7", "एवमप्युपन्यासात्")):
            self.assertTrue(text[ref].startswith(start), ref + " " + text[ref])

    def test_anuvyakhyana_links_open_at_the_right_verse(self):
        """Its verses are numbered through the pada, not by sutra."""
        code, out = run(sys.executable, os.path.join(TOOLS, "link_anuvyakhyana.py"), "--check")
        self.assertEqual(code, 0, out)

    def test_index_lists_every_sutra_once_and_in_order(self):
        with open(os.path.join(BS, "study", "index.json"), encoding="utf-8") as f:
            refs = [tuple(map(int, s["r"].split("."))) for s in json.load(f)["sutras"]]
        self.assertEqual(len(refs), 564)
        self.assertEqual(refs, sorted(set(refs)))


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class TestBrahmaSutraScript(unittest.TestCase):
    def node(self, body):
        code, out = run("node", "-e", "global.window=global; global.Sanscript=require('./js/vendor/sanscript-1.3.3.min.js'); const b=require('./js/brahmasutra.js');" + body)
        self.assertEqual(code, 0, out)
        return out.strip()

    def test_numbers_are_read_in_any_digits(self):
        out = self.node("console.log(JSON.stringify([b.findRef('1.4.5'),b.findRef('१।४।५'),b.findRef('1 4 5')]))")
        self.assertEqual(len({json.dumps(x) for x in json.loads(out)}), 1, out)

    def test_search_folds_scripts_together(self):
        out = self.node("console.log(b.fold('ईक्षते')===b.fold('ikshate'), b.fold('ईक्षते')===b.fold('ಈಕ್ಷತೇ'))")
        self.assertEqual(out, "true true")


if __name__ == "__main__":
    unittest.main()
