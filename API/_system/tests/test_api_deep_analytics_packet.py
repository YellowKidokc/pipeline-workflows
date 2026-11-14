"""Offline adapter regressions: source preservation and incomplete-result semantics."""
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

API = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(API / '08_API_DEEP/057_API_DEEP/BACKSIDE/lib'))
from analytics_packet import build_packet
from analytics_completion import finish_analytics


class SavedRunAdapterTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.run = Path(self.temp.name) / 'run'
        self.run.mkdir()
        self.source = Path(self.temp.name) / 'paper.md'
        self.source.write_text('Original paper', encoding='utf-8')
        sha = hashlib.sha256(self.source.read_bytes()).hexdigest()
        self.write('API_DEEP.run', {'source': str(self.source), 'source_sha256': sha, 'errors': {}, 'calls': []})
        self.write('API_DEEP', {'title': 'Fixture paper'})
        for name, value in {'atoms': {'atoms': []}, 'fruits_sentences': {'sentences': []},
                            'love_truth': {}, 'axiom_nodes': {'axiom_nodes': []}, 'lean4': {'formal_candidates': []},
                            'master_equation': {'slots': []}, 'coherence': {'overall': {'score': 0, 'score_ceiling': 10}},
                            'fruits': {'fruit_profile': [{'fruit_id': 'fruit.love', 'score': 0}]}}.items():
            self.write(name, value)

    def write(self, name, value):
        (self.run / (name + '.json')).write_text(json.dumps(value), encoding='utf-8')

    def test_real_zero_and_unknown_are_different(self):
        result = build_packet(self.run)
        metrics = result['sections']['coherence']['metrics']
        self.assertEqual(metrics[0]['value'], 0)
        self.assertIsNone(metrics[1]['value'])
        self.assertEqual(result['sections']['fruits']['metrics'][0]['value'], 0)

    def test_adapter_preserves_every_input_byte(self):
        before = {p.name: p.read_bytes() for p in self.run.iterdir()}
        result = build_packet(self.run)
        self.assertEqual(before, {p.name: p.read_bytes() for p in self.run.iterdir()})
        self.assertTrue(result['adapter']['source_verified'])
        self.assertFalse(result['demo'])
        self.assertEqual(result['reviews'], [])

    def test_missing_and_malformed_outputs_are_not_complete(self):
        (self.run / 'axiom_nodes.json').unlink()
        (self.run / 'master_equation.json').write_text('{broken', encoding='utf-8')
        result = build_packet(self.run)
        self.assertEqual(result['sections']['axioms']['status'], 'missing')
        self.assertEqual(result['sections']['equation']['status'], 'failed')
        self.assertEqual(result['sections']['anomalies']['status'], 'failed')

    def test_recorded_failure_and_hard_gate_survive(self):
        receipt = json.loads((self.run / 'API_DEEP.run.json').read_text())
        receipt['errors'] = {'coherence': 'timeout'}
        self.write('API_DEEP.run', receipt)
        self.write('fruits', {'gate_results': [{'gate_id': 'truth', 'status': 'FAIL', 'hard': True, 'rationale': 'Missing source'}]})
        result = build_packet(self.run)
        self.assertEqual(result['sections']['coherence']['status'], 'failed')
        self.assertTrue(any(f['blocking'] for f in result['sections']['anomalies']['findings']))

    def test_changed_original_is_not_verified(self):
        self.source.write_text('Revised paper', encoding='utf-8')
        result = build_packet(self.run)
        self.assertFalse(result['adapter']['source_verified'])
        self.assertTrue(result['sections']['overview']['findings'][0]['blocking'])

    def renderer(self):
        directory = Path(self.temp.name) / 'renderer'
        directory.mkdir()
        (directory / 'assemble.py').write_text(
            'import json,hashlib\n'
            'def render(packet):\n'
            ' text=json.dumps(packet,sort_keys=True)\n'
            ' sha=hashlib.sha256(text.encode()).hexdigest()\n'
            ' return "<html>"+sha+"</html>",{\"assembly\":{\"report_sha256\":sha,\"recorded_website_ready\":False,\"reasons\":[\"unreviewed\"]}}\n', encoding='utf-8')
        return directory

    def test_checkpoint_rerun_is_idempotent(self):
        renderer = self.renderer()
        first = finish_analytics(self.run, renderer, handoff_dir=None)
        self.assertEqual(first['status'], 'complete')
        path = self.run / first['html']
        before = path.stat().st_mtime_ns
        second = finish_analytics(self.run, renderer, handoff_dir=None)
        self.assertEqual(first['html'], second['html'])
        self.assertEqual(before, path.stat().st_mtime_ns)

    def test_changed_results_preserve_previous_checkpoint(self):
        renderer = self.renderer()
        first = finish_analytics(self.run, renderer, handoff_dir=None)
        self.write('atoms', {'atoms': [{'atom_id': 'A01'}]})
        second = finish_analytics(self.run, renderer, handoff_dir=None)
        self.assertEqual(second['status'], 'complete')
        self.assertNotEqual(first['html'], second['html'])
        self.assertTrue((self.run / first['html']).is_file())
        latest = json.loads((self.run / 'ANALYTICS.latest.json').read_text())
        self.assertEqual(latest['html'], second['html'])

    def test_failed_assembly_keeps_last_success_and_api_results(self):
        renderer = self.renderer()
        first = finish_analytics(self.run, renderer, handoff_dir=None)
        before = (self.run / 'API_DEEP.json').read_bytes()
        failed = finish_analytics(self.run, renderer / 'missing', handoff_dir=None)
        self.assertEqual(failed['status'], 'failed')
        self.assertEqual(before, (self.run / 'API_DEEP.json').read_bytes())
        self.assertTrue((self.run / first['html']).is_file())
        self.assertEqual(json.loads((self.run / 'ANALYTICS.status.json').read_text())['status'], 'failed')


if __name__ == '__main__':
    unittest.main()
