# Ahmed Salama | Python Fundamentals & Applied Projects
from main import *
import tempfile
import unittest


class Acceptance(unittest.TestCase):
    def test_budget(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"test.csv"
            rows = load(p)
            put(rows,"2026-04","Limit","@budget",500)
            for n in ("125.50","74.50"):
                put(rows,"2026-04-04","Trip","Bus",n)
            save(p,rows)
            self.assertIn("Remaining: AED 300.00", report(load(p),"2026-04"))
            put(rows,"2026-04-05","Trip","Bus",301)
            self.assertIn("Over budget: AED 1.00", report(rows,"2026-04"))
            self.assertFalse(select(rows,"2026-05"))
            for bad in ("0","NaN","1.001","-1","x"):
                with self.assertRaises(ValueError):
                    put(rows,"2026-04-01","Trip","Bus",bad)
            p.write_text("broken")
            with self.assertRaises(ValueError):
                save(p,rows)
            self.assertEqual(p.read_text(),"broken")
