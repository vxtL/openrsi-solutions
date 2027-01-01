import json, itertools, unittest
from pathlib import Path
from check import analyse, check

HERE = Path(__file__).resolve().parent
cube = list(itertools.product([-1, 1], repeat=3))
points = json.loads((HERE / "reference.json").read_text())["vertices"]


class Tests(unittest.TestCase):
    def test_reference(self):
        a = check(HERE / "reference.json")
        self.assertTrue(a["accepted"])
        self.assertEqual(a["unstable"], [0])
        self.assertEqual(a["volume6"], 90438831)
        self.assertEqual(
            a["centroid"], ["-135509395/51679332", "87837359/90438831", "1717399/25839666"]
        )

    def test_equivariance(self):
        b = analyse([(13 * x + 99, -13 * z, 13 * y - 57) for x, y, z in points[::-1]])
        self.assertEqual(b["unstable"], [13])
        self.assertEqual(b["volume6"], 90438831 * 13**3)

    def test_nonsimplicial(self):
        a = analyse(cube)
        self.assertEqual((a["facets"], a["volume6"], a["unstable"]), (6, 48, list(range(8))))
        pyramid = [(x, y, 0) for x, y in itertools.product([-1, 1], repeat=2)] + [(0, 0, 4)]
        b = analyse(pyramid)
        self.assertEqual((b["facets"], b["volume6"], b["centroid"]), (5, 32, ["0", "0", "1"]))
        self.assertEqual(b["unstable"], list(range(5)))
        self.assertEqual(b["maximum_dot_products"][:4], ["-2"] * 4)

    def test_invalid(self):
        for pts in [
            cube + [(0, 0, 0)],
            cube + [(0, 0, 1)],
            cube + [(0, 1, 1)],
            cube + [cube[0]],
            cube[:4],
            [(i, i, i) for i in range(4)],
        ]:
            with self.assertRaises(ValueError):
                analyse(pts)

    def test_vertex_with_zero_margin(self):
        # For a tetrahedron about centroid 0, p=(1,0,0), q=(1,1,0) give a tangent chord.
        pts = [(1, 0, 0), (1, 1, 0), (-1, 0, 1), (-1, -1, -1)]
        a = analyse(pts)
        self.assertEqual(a["maximum_dot_products"][0], "0")
        self.assertNotIn(0, a["unstable"])


if __name__ == "__main__":
    unittest.main()
