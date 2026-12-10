import unittest, subprocess, sys, json, tempfile
from pathlib import Path
from main import analyze

def example(): return json.loads(Path('examples/input.json').read_text(encoding='utf-8'))

class Tests(unittest.TestCase):
    def test_balance(self):
        self.assertEqual(analyze(example())['available_cents'],30000)
    def test_open(self):
        self.assertEqual(analyze(example())['open_commitment_cents'],40000)
    def test_invoice_no_double_count(self):
        self.assertEqual(analyze(example())['committed_cents'],70000)
    def test_breach(self):
        p=example(); p['ceiling_cents']=75000; self.assertEqual(analyze(p)['breach_event_indices'],[1,2])
    def test_peak(self):
        self.assertEqual(analyze(example())['peak_committed_cents'],80000)
    def test_over_invoice(self):
        p=example(); p['events'][1]['cents']=90000;
        with self.assertRaises(ValueError): analyze(p)
    def test_over_release(self):
        p=example(); p['events'][2]['cents']=60000;
        with self.assertRaises(ValueError): analyze(p)
    def test_duplicate_order(self):
        p=example(); p['events'].append(p['events'][0]);
        with self.assertRaises(ValueError): analyze(p)
    def test_cli_demo(self):
        r=subprocess.run([sys.executable,'main.py','examples/input.json'],capture_output=True,encoding='utf-8',env={**__import__('os').environ,'PYTHONIOENCODING':'utf-8'})
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout),json.loads(Path('examples/output.json').read_text(encoding='utf-8')))
    def test_cli_bad_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/'bad.json'; f.write_text('{')
            r=subprocess.run([sys.executable,'main.py',str(f)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2)
            self.assertEqual(r.stdout,'')
