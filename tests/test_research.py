import tempfile
import unittest
from pathlib import Path
from research import scan


class ScanTest(unittest.TestCase):
    def test_rank_and_lines(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p/'Probe.java').write_text('class Probe {\nvoid onScanResult() {\ngetManufacturerSpecificData();\n}\n}', encoding='utf-8')
            (p/'Other.java').write_text('String temperature;', encoding='utf-8')
            results = scan(p)
            self.assertEqual(len(results), 1)
            self.assertEqual(results[0]['path'], 'Probe.java')
            self.assertIn(3, results[0]['lines'])
            self.assertIn('advertising', results[0]['tags'])
