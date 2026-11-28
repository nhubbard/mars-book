"""Keep current reading copies separate from the preserved initial manuscript."""

from pathlib import Path
import tempfile
import unittest
from unittest.mock import call, patch

import book


class PublicationOutputTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        root = patch.object(book, "ROOT", self.root)
        root.start()
        self.addCleanup(root.stop)
        self.native = self.root / "build/native"
        self.native.mkdir(parents=True)
        self.archive = self.root / "build/archive/initial-draft"

    def test_default_build_selects_both_current_books(self):
        with patch.object(book, "_build_locked") as compile:
            outputs = book.build()
        self.assertEqual(
            [call(entry) for entry in book.PRIMARY_ENTRIES], compile.call_args_list
        )
        self.assertEqual(
            (self.native / "main.pdf", self.native / "lab-book.pdf"), outputs
        )

    def test_explicit_initial_draft_uses_archive_and_the_shared_publication_lock(self):
        self.assertEqual(self.archive, book.output_directory("main.tex"))
        self.assertEqual(self.native, book.output_directory("revision/learning.tex"))
        self.assertEqual(self.native, book.output_directory("revision/lab-book.tex"))
        with (
            patch.object(book, "build_lock") as lock,
            patch.object(book, "_build_locked") as compile,
        ):
            book.build("main.tex")
        lock.assert_called_once_with(self.native)
        compile.assert_called_once_with("main.tex")

    def test_original_pdf_and_auxiliary_evidence_are_archived_before_publishing(self):
        (self.native / "main.pdf").write_bytes(b"original manuscript")
        (self.native / "main.aux").write_text("old references")
        (self.native / "main-pass-1.log").write_text("old compilation")
        learning = self.native / "learning.pdf"
        learning.write_bytes(b"short instruction book")
        lab = self.native / "lab-book.pdf"
        lab.write_bytes(b"lab companion")
        self.assertEqual(self.native / "main.pdf", book.promote_learning_pdf(learning))
        self.assertEqual(
            b"short instruction book", (self.native / "main.pdf").read_bytes()
        )
        self.assertEqual(
            b"original manuscript", (self.archive / "main.pdf").read_bytes()
        )
        self.assertEqual("old references", (self.archive / "main.aux").read_text())
        self.assertEqual(
            "old compilation", (self.archive / "main-pass-1.log").read_text()
        )
        self.assertFalse((self.native / "main.aux").exists())
        self.assertEqual(b"lab companion", lab.read_bytes())

    def test_rebuilding_current_book_does_not_archive_it_as_the_initial_draft(self):
        learning = self.native / "learning.pdf"
        learning.write_bytes(b"first current proof")
        book.promote_learning_pdf(learning)
        learning.write_bytes(b"next current proof")
        book.promote_learning_pdf(learning)
        self.assertEqual(b"next current proof", (self.native / "main.pdf").read_bytes())
        self.assertFalse(self.archive.exists())

    def test_manual_replacement_is_preserved_without_overwriting_an_existing_archive(
        self,
    ):
        self.archive.mkdir(parents=True)
        (self.archive / "main.pdf").write_bytes(b"retained archive")
        learning = self.native / "learning.pdf"
        learning.write_bytes(b"current proof")
        book.promote_learning_pdf(learning)
        (self.native / "main.pdf").write_bytes(b"manual manuscript")
        book.promote_learning_pdf(learning)
        self.assertEqual(b"retained archive", (self.archive / "main.pdf").read_bytes())
        self.assertEqual(
            [b"manual manuscript"],
            [p.read_bytes() for p in self.archive.glob("main-*.pdf")],
        )
        self.assertEqual(b"current proof", (self.native / "main.pdf").read_bytes())

    def test_identical_archive_is_reused_without_duplicate_copies(self):
        self.archive.mkdir(parents=True)
        (self.archive / "main.pdf").write_bytes(b"original")
        (self.native / "main.pdf").write_bytes(b"original")
        learning = self.native / "learning.pdf"
        learning.write_bytes(b"current")
        book.promote_learning_pdf(learning)
        self.assertEqual([self.archive / "main.pdf"], list(self.archive.glob("*.pdf")))
        self.assertEqual(b"current", (self.native / "main.pdf").read_bytes())

    def test_cli_validation_defaults_to_the_current_pair(self):
        with (
            patch("sys.argv", ["book.py", "validate"]),
            patch.object(book, "validate") as validate,
        ):
            book.main()
        self.assertEqual(
            [call(entry) for entry in book.PRIMARY_ENTRIES], validate.call_args_list
        )
