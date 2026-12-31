"""Program controls for UD-INT-001 v1.1. No external packages required."""
import itertools
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import ud_integer_provenance as ud


class ProvenanceTest(unittest.TestCase):
    def setUp(self):
        self.doc = ud.load(ROOT / "templates/integer_provenance_v1.1.json")
        self.rows = {row["id"]: row for row in self.doc["nodes"]}

    def test_product_set(self):
        points = list(itertools.product(itertools.permutations(range(4)),
                                        itertools.product(range(2), repeat=3)))
        selected = [p for p in points if any(p[1])]
        fixed = [p for p in selected if p[0] == tuple(range(4))]
        for k, subset in [("coverage", selected), ("single_frame", fixed)]:
            self.assertEqual(self.rows[k]["raw"], [str(len(subset)), str(len(points))])
        self.assertIn("zero_balance = 0/192", "\n".join(ud.verify(self.doc)))

    def test_equal_value_distinct_sources(self):
        lines = "\n".join(ud.verify(self.doc))
        self.assertIn("ABound = 72/75", lines)
        self.assertIn("BBound = 48/50", lines)
        self.assertEqual(ud.compare((72, 75), (48, 50)), 0)
        self.assertNotEqual(self.rows["ABound"]["args"], self.rows["BBound"]["args"])

    def test_unrequested_reduction_rejected(self):
        self.rows["coverage"]["raw"] = ["7", "8"]
        with self.assertRaisesRegex(ValueError, "raw pair"):
            ud.verify(self.doc)

    def test_zero_denominator_history(self):
        self.rows["zero_balance"]["raw"] = ["0", "1"]
        with self.assertRaisesRegex(ValueError, "raw pair"):
            ud.verify(self.doc)

    def test_invalid_inputs(self):
        for x in (False, 8, 8.0, "8.0", "-0", "1e4", "8/1", " 8", None):
            with self.subTest(x=x), self.assertRaises(ValueError):
                ud.integer(x)
        with self.assertRaises(ValueError):
            json.loads('{"raw":"3","raw":"6"}', object_pairs_hook=ud.unique)

    def test_sign_and_quotient(self):
        self.assertEqual(ud.calculate("divide", (-2, -4), (-3, 9)), (-18, 12))
        self.assertEqual(ud.calculate("multiply", (-2, -4), (-3, 9)), (6, -36))
        self.assertEqual(ud.calculate("subtract", (3, -6), (-2, 4)), (0, -24))
        self.assertEqual(ud.calculate("add", (1, 6), (1, 6)), (12, 36))
        self.assertLess(ud.compare((3, -6), (1, 2)), 0)

    def test_zero_divisors(self):
        with self.assertRaises(ValueError):
            ud.calculate("divide", (2, 3), (0, 9))
        with self.assertRaises(ValueError):
            ud.compare((3, 0), (4, 1))

    def test_events_and_modulus(self):
        self.assertEqual(ud.whole_events(8, (168, 192)), 7)
        with self.assertRaises(ValueError):
            ud.whole_events(1, (168, 192))
        with self.assertRaises(ValueError):
            ud.mod_value((2, 6), 8)
        self.assertEqual(ud.mod_value((3, 5), 8), 7)

    def test_provenance_required(self):
        for field in ("source", "meaning", "why", "origin"):
            old = self.rows["coverage"][field]
            self.rows["coverage"][field] = ""
            with self.assertRaises(ValueError):
                ud.verify(self.doc)
            self.rows["coverage"][field] = old
        self.rows["coverage"]["args"][0] = "later_or_missing"
        with self.assertRaisesRegex(ValueError, "unresolved"):
            ud.verify(self.doc)

    def test_duplicate_id(self):
        self.doc["nodes"].append(self.doc["nodes"][0])
        with self.assertRaisesRegex(ValueError, "repeated"):
            ud.verify(self.doc)

    def test_fit_is_inherited(self):
        self.rows["capA"]["origin"] = "FIT"
        for s in ud.verify(self.doc):
            if s.startswith(("ABound ", "BBound ")):
                self.assertIn("FIT", s)

    def test_large_integers(self):
        a = 10**80 + 7
        self.assertEqual(ud.calculate("multiply", (a, a), (a, -a)), (a*a, -a*a))

    def test_even_block_and_branch(self):
        # Check the full path operator on both reflection-even basis vectors.
        for x, y in [(1, 0), (0, 1)]:
            v = [x, y, y, x]
            out = [4*v[i]-sum(v[j] for j in range(4) if abs(i-j) == 1) for i in range(4)]
            self.assertEqual(out, [4*x-y, 3*y-x, 3*y-x, 4*x-y])
        self.assertIn("sqrt((7)^2 - 4*(11))", ud.verify(self.doc)[-1])
        root = self.doc["roots"][0]
        for br, endpoints in [("upper", ["2", "3"]), ("lower", ["1", "6"]),
                              ("lower", ["3", "2"]), ("guess", ["2", "3"])]:
            root.update(branch=br, interval=endpoints)
            with self.assertRaises(ValueError):
                ud.verify(self.doc)

    def test_signed_comparisons(self):
        # Independent order oracle on a deliberately common integer scale.
        grid = [(a, b) for a in range(-4, 5) for b in range(-4, 5) if b]
        for a, b in grid:
            for c, d in grid:
                x, y = a*(12//b), c*(12//d)
                self.assertEqual(ud.compare((a, b), (c, d)), (x > y)-(x < y))


    def test_identical_pairs_different_histories(self):
        self.assertEqual(self.rows["ABound"]["raw"], self.rows["projection_bound"]["raw"])
        self.assertNotEqual(self.rows["ABound"]["source"], self.rows["projection_bound"]["source"])
        self.assertNotEqual(self.rows["ABound"]["args"], self.rows["projection_bound"]["args"])

    def test_mathematics_loaded_on_boot(self):
        path = "docs/governance/UD_Integer_and_Fraction_Provenance_v1.1.md"
        self.assertIn("UD-INT-001 v1.1", (ROOT / path).read_text(encoding="utf-8"))
        if (ROOT / "BOOTLOADER_v1.2.md").exists():
            method = "docs/UD_MATHEMATICAL_METHOD_v1.0.md"
            for name in ("BOOTLOADER.md", "AGENTS.md", "read_only_bootloader.md",
                         "CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md"):
                self.assertIn(method, (ROOT / name).read_text(encoding="utf-8"))
            for name in (method, "BOOTLOADER_v1.2.md"):
                text = (ROOT / name).read_text(encoding="utf-8")
                self.assertIn(path.split("/", 1)[1], text)
                self.assertIn("UD-INT-001 v1.1", text)
        else:
            for name in ("BOOTLOADER.md", "AGENTS.md", "README.md", "INDEX.md",
                         "docs/UD_Bootloader.html", "docs/TVE_Bootloader.md"):
                self.assertIn(path.split("/", 1)[1], (ROOT / name).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
