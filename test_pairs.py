import io
import unittest
from itertools import product
from pathlib import Path
from pairs import score

HEADER = "case,expected,before,after\n"


class TestPairs(unittest.TestCase):
    def test_all_27_single_decisions(self):
        for truth, left, right in product("ABC", repeat=3):
            c = score(io.StringIO(HEADER + f"x,{truth},{left},{right}\n"))
            self.assertEqual(c["changed"], int(left != right))
            self.assertEqual(c["after"] - c["before"], c["fixed"] - c["lost"])
            self.assertEqual(c["fixed"] + c["lost"] + c["wrong_to_different_wrong"], c["changed"])
            self.assertEqual(c["fixed"] + c["lost"] + c["correct_both"] + c["wrong_both"], 1)

    def test_same_score_different_behavior(self):
        a = score(io.StringIO(HEADER + "1,A,A,A\n2,B,A,A\n"))
        b = score(io.StringIO(HEADER + "1,A,A,B\n2,B,A,B\n"))
        self.assertEqual((a["after"], b["after"]), (1, 1))
        self.assertEqual((a["changed"], b["fixed"], b["lost"]), (0, 1, 1))

    def test_reject_broken_pairs(self):
        for s in ("", HEADER, HEADER + "x,A,B\n", HEADER + "x,A,,C\n",
                  HEADER + "x,A,B, C\n", HEADER + "x,A,B,C\nx,A,B,A\n",
                  "case,expected,after,before\nx,A,B,C\n"):
            with self.assertRaises(ValueError):
                score(io.StringIO(s))

    def test_published_counts(self):
        for name, expected in (("threshold", (4,4,4,4,12,4)),
                               ("stable", (8,8,0,0,0,0)), ("assisted", (8,9,1,0,2,1))):
            path = Path(__file__).resolve().parent / "examples" / (name + ".csv")
            with path.open(encoding="utf-8") as stream:
                c = score(stream)
            self.assertEqual(c["n"], 12)
            self.assertEqual(tuple(c[k] for k in ("before","after","fixed","lost",
                                                  "changed","wrong_to_different_wrong")), expected)


if __name__ == "__main__":
    unittest.main()
