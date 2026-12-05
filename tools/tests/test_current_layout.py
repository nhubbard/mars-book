"""Publication and distribution contracts for the current edition."""

import json
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import book
import course


class CurrentLayoutTest(unittest.TestCase):
    def test_book_pairs_are_sequential(self):
        main = [p for p, _ in book.sources("main.tex") if p.parent == ROOT / "includes/chapters"]
        labs = [p for p, _ in book.sources("lab-book.tex") if p.parent == ROOT / "includes/labs"]
        self.assertEqual(len(main), 27)
        self.assertEqual([p.name for p in main], [p.name for p in labs])
        self.assertEqual([p.name[:2] for p in main], [f"{n:02d}" for n in range(1, 28)])

    def test_current_lesson_ids_and_labs_resolve(self):
        index = json.loads((ROOT / "lessons/index.json").read_text())
        ids = [unit["id"] for unit in index["units"]]
        self.assertEqual(len(ids), 36)
        self.assertEqual(len(ids), len(set(ids)))
        for unit in index["units"]:
            self.assertEqual(unit["source"], f"lessons/{unit['id']}")
            self.assertTrue((ROOT / unit["source"] / "lesson.json").is_file())
            self.assertTrue((ROOT / unit["writtenLab"]).is_file())

    def test_exercise_exports_exclude_private_material(self):
        ids = course.package_ids()
        self.assertEqual(len(ids), 35)
        for ident in ids:
            root, data = course.validate(ident)
            for path in course.student_files(root, data):
                parts = {part.lower() for part in path.relative_to(root).parts}
                self.assertFalse(parts & {"private", "instructor", "solutions", "reference"})


if __name__ == "__main__":
    unittest.main()
