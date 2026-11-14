"""Verify report routing stays additive and accurately distinguishes report builders."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from engine.console import listing, report_classification


class ReportClassificationTests(unittest.TestCase):
    def test_existing_builders_and_gap_override(self):
        stations = {s['label']: s for s in listing()['stations']}
        expected = {'23B_HTML_ASSEMBLY': 'cpel', '46_REPORT_COMBINE': 'academia', '57_API_DEEP': 'api_deep'}
        for label, section in expected.items():
            self.assertEqual(stations[label]['report']['section'], section)
            self.assertEqual(stations[label]['report']['role'], 'html_assembler')
        self.assertEqual(stations['49_GAP_MAP']['report']['section'], 'gaps')
        self.assertEqual(stations['25_CKG_V4']['report']['html_status'], 'planned')
        self.assertEqual(stations['57_API_DEEP']['family'], '08_API_DEEP')

    def test_no_invented_classification_and_override_precedence(self):
        self.assertEqual(report_classification('unknown', '', {}), {})
        policy = {'report_groups': {'group': {'section': 'group'}},
                  'report_stations': {'station': {'section': 'specific'}}}
        self.assertEqual(report_classification('station', 'group', policy)['section'], 'specific')


if __name__ == '__main__':
    unittest.main()
