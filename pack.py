"""Ahmed Salama | Export teaching materials."""
import json,zipfile,shutil,textwrap
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4

data=json.loads(Path('src/course.json').read_text(encoding='utf8'))
lessons=data['lessons']
tasks=data['tasks']
brand='Ahmed Salama | Python Fundamentals & Applied Projects'
def target(key):
    return Path('public/downloads/Ahmed-Salama-'+key)

def archive(key,files):
    with zipfile.ZipFile(target(key+'.zip'),'w',zipfile.ZIP_DEFLATED) as z:
        for f,text in files.items():
            z.writestr(f,('# '+brand+'\n' if f.endswith('.py') else '')+text)

def pdf(key,title,blocks):
    c=Canvas(str(target(key+'.pdf')),pagesize=A4)
    c.setAuthor('Ahmed Salama')
    c.setTitle(brand+' / '+title)
    def page():
        c.setFillColor(HexColor('#070F17'))
        c.rect(0,756,596,86,fill=1,stroke=0)
        c.setFillColor(HexColor('#68CBFB'))
        c.setFont('Helvetica-Bold',12)
        c.drawString(38,813,brand)
        c.setFillColor(HexColor('#EBF1F4'))
        c.setFont('Helvetica-Bold',23)
        c.drawString(38,774,title)
        c.setFillColor(HexColor('#070F17'))
        c.setFont('Helvetica',10)
        c.drawString(38,32,'Ahmed Salama     /     '+str(c.getPageNumber()))
        return 714
    y=page()
    for heading,body in blocks:
        if y<165:
            c.showPage()
            y=page()
        c.setFont('Helvetica-Bold',15)
        c.drawString(38,y,heading)
        y-=24
        for paragraph in body.splitlines():
            for line in textwrap.wrap(paragraph,83):
                if y<60:
                    c.showPage()
                    y=page()
                c.setFont('Helvetica',11)
                c.drawString(38,y,line)
                y-=17
            y-=6
        y-=16
    c.save()

pdf('workbook','Student workbook',[(l['name'],'\n'.join([l['objective'],*l['body'],'Practice - '+next(t['title'] for t in tasks if t['session']==l['id']),l['home'],'Prediction _______________________    Result _______________________'])) for l in lessons])
pdf('revision','Final revision',[(l['name'],l['mistake']+' '+l['home']) for l in lessons])
pdf('cheat-sheet','Python cheat sheet',[(l['name'],'\n'.join(t['title']+' : '+t['solution'].splitlines()[1].strip() for t in [x for x in tasks if x['session']==l['id']][:6])) for l in lessons])
pdf('shortcuts','VS Code shortcuts',[('Prepare','Ctrl+Shift+P opens the command palette on Windows. Select Python: Select Interpreter. Open Terminal > New Terminal.'),('Pause','F9 toggles a breakpoint. F5 starts or resumes the debugger. Choose Python File.'),('Inspect','F10 steps over a statement. F11 steps into a call. Shift+F11 returns to the caller. Compare Variables and Watch.'),('Finish','Shift+F5 stops the session. Save edits with Ctrl+S before restarting.')])
pdf('terminal-commands','Terminal commands',[
('Windows PowerShell','pwd - show the folder you are in\nls - list what is here\ncd name - go into a folder\ncd .. - go up one folder\nmkdir name - make a folder\nNew-Item file.py - make an empty file\ncat file.py - show a file\nmv old.py new.py - rename a file\nrm file.py - delete a file at once\nclear - clean the screen\nCtrl+C - stop a program'),
('Python on Windows','python --version - show the version\npython file.py - run a program\npython - start Python, exit() to leave\npy list - show the installed versions'),
('Packages on Windows','python -m venv .venv - make an environment\n.venv\\Scripts\\Activate.ps1 - switch it on\ndeactivate - switch it off\npython -m pip install name - install a package\npython -m pip list - show the packages\npython -m pip freeze > requirements.txt - save the list\npython -m pip install -r requirements.txt - install from the list'),
('On a Mac','Use python3 in place of python. pwd, ls, cd, mkdir, cat, mv, rm and clear are the same.\ntouch file.py - make an empty file\npython3 -m venv .venv - make an environment\nsource .venv/bin/activate - switch it on'),
('Git','git status - what has changed\ngit add . - choose the changes\ngit commit -m "message" - save a version\ngit log --oneline - see the history\ngit push - send it to GitHub'),
('In Google Colab','!python --version - put ! before a command\n%cd folder - change folder\n%pip install name - install a package')])
pdf('debugging-checklist','Debugging checklist',[('Reproduce','Write the smallest fictional input that fails. Record expected and actual output.'),('Classify','Syntax failure, raised exception or incorrect result? Read the final traceback line and find your last frame.'),('Inspect','Pause one line before the first wrong value. Check type, spelling, scope and boundaries.'),('Repair','Change one cause. Repeat the failing case and a known good case. Run python -m unittest. Confirm stored data survives a restart.')])

fixtures={'expenses.csv':'id,date,description,category,amount\nbudget-2026-05,2026-05,Limit,@budget,500.00\nB,2026-05-01,Trip,Travel,125.50\nC,2026-05-02,Food,Meals,74.50\n',
'stock.json':json.dumps(dict(items=[dict(id='P',name='Pen',category='Office',quantity=3,price='20',reorder=2)],tasks=[]))}
archive('fixtures',fixtures)
archive('debugging',{b['id']+'.py':'# Expected '+repr(b['out'])+'\n'+b['bad'] for b in data['bugs']})
archive('homework',{l['id']+'.py':'# '+l['home']+'\n# Write a failing test first.\n' for l in lessons})
for l in lessons:
    archive('session'+l['id'],{'lab.py':l['lab'],'README.md':brand+'\n'+l['objective']+'\n'+l['home'],**{t['id']+'.py':'# '+t['title']+'\n'+t['starter'] for t in tasks if t['session']==l['id']}})

for k in ('tracker','manager'):
    money=k=='tracker'
    files={p.name:p.read_text(encoding='utf8') for p in Path('projects',k).glob('*.py')}
    fixture='expenses.csv' if money else 'stock.json'
    demo='Spent: AED 200.00\nRemaining: AED 300.00' if money else 'AED 60.00'
    guide='''Run python main.py from the extracted folder with Python 3.11+. Use fictional data. For the full application run python -m unittest. Copy the sample file from samples into this directory only when no live data exists.

'''+('Choose report and enter 2026-05. Add 301 to that month and check a 1 AED alert. Confirm June starts empty. Enter dates as YYYY-MM-DD. Use list to look up an ID for edit or delete. Try a savings goal next.' if money else 'Use value. Edit P to quantity 1 and keep reorder at 2. Choose low. Add task R with high priority, open status, date 2026-06-01 and related item P. Reopen, complete R and search. Use low, normal or high priority. Try sorting by date next.')+'''

## Workflow
'''+('Menu -> validate amount -> expense dictionary -> CSV -> monthly report' if money else 'Menu -> Manager -> Item and Task -> JSON -> search or low stock')+'''

Read all records. Reject bad fields. Apply one change. Validate the temporary file. Back up the previous version and replace it. If loading fails, preserve the damaged file and inspect the .bak copy before restoring it.

## Example
'''+demo+'''

## Rubric
Award 25 points each for correct totals, input checks, reloading and explaining a passing regression test. Inspect the boundary case before changing the code. For the broken edition, compare the failing test to the calculation.'''
    shared={'README.md':'# '+brand+'\n\n'+guide,'samples/'+fixture:fixtures[fixture]}
    starter="costs = [125.50,74.50]\nprint(sum(costs))\n# Subtract this total from a budget and add a warning." if money else "item = {'qty':3,'price':20}\nprint(item['qty']*item['price'])\n# Add a reorder threshold and a related task."
    archive(k+'-starter',{**shared,'main.py':starter})
    archive(k+'-solution',{**shared,**files})
    broken=files.copy()
    f='budget.py' if money else 'manager.py'
    broken[f]=broken[f].replace('limit - spent','limit + spent').replace('i.quantity*Decimal(i.price)','Decimal(i.price)')
    archive(k+'-broken',{**shared,**broken})
    core="from expenses import put\nfrom budget import summary\nrows={}\nput(rows,'2026-05','Limit','@budget',500)\nprint(summary(rows,'2026-05'))" if money else "from manager import Manager, Item\nm=Manager()\nm.put(Item('P','Pen','Office',3,20,2))\nprint(m.value())"
    archive(k+'-milestones',{**shared,'01/main.py':starter,'02/main.py':core,**{'02/'+f:s for f,s in files.items() if f not in ('storage.py','test_app.py','main.py')},**{'03/'+f:s for f,s in files.items()}})

shutil.copytree('notebooks','public/notebooks',dirs_exist_ok=True)
