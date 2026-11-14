import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("93_chat_weekly_review.py")
SPEC = importlib.util.spec_from_file_location("chat_weekly_review", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class ChatWeeklyReviewTests(unittest.TestCase):
    def test_single_paragraph_and_explicit_block(self):
        text = (
            f"ordinary\n{MODULE.START}\nkeep one\n\nordinary\n"
            f"{MODULE.START}\nkeep two\n\nand three\n{MODULE.END}\n"
        )
        self.assertEqual(MODULE.extract_marked(text), ["keep one", "keep two\n\nand three"])

    def test_packet_preserves_source_identity_and_markers(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "chat.md"
            source.write_text(f"{MODULE.START}\nimportant insight\n", encoding="utf-8")
            packet, manifest = MODULE.prepare([source], "2026-W45")
        self.assertIn("MUST-NOT-FORGET 1.1", packet)
        self.assertIn("important insight", packet)
        self.assertEqual(manifest["source_count"], 1)
        self.assertEqual(manifest["marked_passage_count"], 1)
        self.assertEqual(len(manifest["sources"][0]["sha256"]), 64)


if __name__ == "__main__":
    unittest.main()
