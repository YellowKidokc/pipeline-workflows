import json
import sys
import unittest
from pathlib import Path

HOME = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HOME))
from engine import llm
from engine.math_translation import BEGIN, END, split_json, split_text, stamp_identity


class MathTranslationTests(unittest.TestCase):
    def test_global_contract_is_after_covenant(self):
        posture = llm.working_posture()
        self.assertLess(posture.index("The Theophysics Work Covenant"), posture.index("Reader and Math Translation Companion Contract"))

    def test_text_layer_is_removed_from_primary(self):
        layer = {"schema": "theophysics.reader_companion/1.0", "identity": {}, "math_translation": {"entries": [{"id": "EQ-01"}]}, "reader_bridge": {}, "definitions": []}
        primary, parsed, warnings = split_text(f"Main answer\n{BEGIN}\n{json.dumps(layer)}\n{END}")
        self.assertEqual(primary, "Main answer")
        self.assertEqual(parsed, layer)
        self.assertEqual(warnings, [])

    def test_json_layer_is_removed_from_primary(self):
        data = {"answer": 3, "_math_translation_layer": {"schema": "theophysics.reader_companion/1.0", "identity": {}, "math_translation": {"entries": []}, "reader_bridge": {}, "definitions": []}}
        primary, layer, warnings = split_json(data)
        self.assertEqual(primary, {"answer": 3})
        self.assertEqual(layer["math_translation"]["entries"], [])
        self.assertEqual(warnings, [])

    def test_missing_layer_is_nonfatal_and_visible(self):
        primary, layer, warnings = split_text("legacy answer")
        self.assertEqual(primary, "legacy answer")
        self.assertEqual(layer["math_translation"]["entries"], [])
        self.assertEqual(layer["reader_bridge"]["central_analogy"]["steps"], [])
        self.assertTrue(warnings)

    def test_contract_requires_one_ordered_child_familiar_analogy(self):
        posture = llm.working_posture()
        self.assertIn("The hopscotch rule", posture)
        self.assertIn("something most children understand before age ten", posture)
        self.assertIn("one ordered entry for every major reasoning step", posture)

    def test_identity_is_stamped_but_never_minted(self):
        stamped = stamp_identity(
            {"identity": {}, "math_translation": {"entries": []}, "reader_bridge": {}, "definitions": []},
            parent_public_id="MIM.01.TRUTH",
            parent_root_uuid="root-uuid-from-registry",
        )
        self.assertEqual(stamped["identity"]["artifact_uuid"], "")
        self.assertEqual(stamped["identity"]["identity_status"], "MISSING_REQUIRES_REGISTRY")


if __name__ == "__main__":
    unittest.main()
