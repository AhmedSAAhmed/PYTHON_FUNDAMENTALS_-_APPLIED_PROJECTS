# Ahmed Salama | Python Fundamentals & Applied Projects
from main import *
from dataclasses import replace
import unittest
import tempfile


class Acceptance(unittest.TestCase):
    def test_stock(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"test.json"
            m = load(p)
            i = Item("P","Pen","Office",3,"20",2)
            m.put(i)
            self.assertEqual(m.value(),60)
            with self.assertRaises(ValueError):
                m.put(i)
            with self.assertRaises(ValueError):
                replace(i,quantity=-1)
            m.put(replace(i,quantity=1),True)
            self.assertTrue(m.low())
            t = Task("R","Restock","Order pens","high","open","2026-05-01","P")
            with self.assertRaises(ValueError):
                m.put(replace(t,item_id="Z"))
            m.put(t)
            save(p,m)
            m = load(p)
            m.complete("R")
            save(p,m)
            self.assertEqual(load(p).records["R"].status,"done")
            self.assertTrue(p.with_suffix(".bak").exists())
            p.write_text("{")
            with self.assertRaises(ValueError):
                save(p,m)
            self.assertEqual(p.read_text(),"{")
