"""Smoke-test the actual ZIP entry points using fictional records."""
import tempfile, subprocess, sys, zipfile
from pathlib import Path

for name in ('tracker','manager'):
    with tempfile.TemporaryDirectory() as d:
        with zipfile.ZipFile(f'public/downloads/Ahmed-Salama-{name}-solution.zip') as z:
            z.extractall(d)
        def cli(*lines):
            return subprocess.run([sys.executable,'main.py'],cwd=d,input='\n'.join([*lines,'quit','']),capture_output=True,text=True,check=True,timeout=15).stdout
        if name=='tracker':
            cli('budget','2026-01','500','add','2026-01-01','Ride','Bus','125.50','add','2026-01-03','Breakfast','Food','74.50')
            assert 'Remaining: AED 300.00' in cli('report','2026-01')
            assert 'Over budget: AED 1.00' in cli('add','2026-01-10','Hotel','Stay','301','export','2026-01')
            assert 'Spent: AED 0.00' in cli('report','2026-02')
            assert Path(d,'report.txt').exists()
        else:
            assert 'AED 60.00' in cli('item','P','Pen','Office','3','20','2','value')
            assert 'quantity=1' in cli('edit','P','Pen','Office','1','20','2','low')
            cli('task','R','Restock','Order pens','high','open','2026-01-10','P')
            assert "status='done'" in cli('complete','R','search','Restock','export')
            assert Path(d,'Task.csv').exists()
        print(name,'CLI passed')
