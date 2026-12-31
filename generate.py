"""Ahmed Salama | Build course data and executable notebooks."""
import ast, contextlib, io, json, sys, re, random, tempfile, os
from pathlib import Path
import nbformat as nb
from nbformat.v4 import new_notebook, new_code_cell as code, new_markdown_cell as md

brand = 'Ahmed Salama | Python Fundamentals & Applied Projects'
def read(name):
    return Path(name).read_text(encoding="utf8").strip()

def rows(name):
    return [line.replace("~","\n").split("|") for line in read(name+".txt").splitlines()]

def write(name,value):
    Path(name).write_text(json.dumps(value,ensure_ascii=False,indent=1),encoding="utf8")

def run(src,answers=''):
    output=io.StringIO()
    q=iter(answers.split(','))
    with contextlib.redirect_stdout(output), tempfile.TemporaryDirectory() as tmp, contextlib.chdir(tmp):
        exec(src,{'input':lambda *args:next(q)})
    return output.getvalue().rstrip('\n')

def book(name,cells):
    for i,c in enumerate(cells):
        c.id=f"lab-{i}"
    notebook=new_notebook(cells=cells,metadata={'kernelspec':dict(name='python3',language='python',display_name='Python 3')})
    nb.validate(notebook)
    nb.write(notebook,Path('notebooks',name+'.ipynb'))

def intro(title):
    return md(f"# {title}\n{brand}\n\nSave a copy in Drive before editing. Colab files are temporary. Use File > Download > Download .ipynb and the Files panel to export results. Use fictional data.")

bugs=[]
for i,(name,bad,good,hint) in enumerate(rows("bugs")):
    out=run(good)
    try:
        failure=run(bad)
        assert failure!=out
    except (SyntaxError,TypeError,ValueError,LookupError,NameError,AttributeError) as error:
        failure=type(error).__name__
    bugs.append(dict(id=f'D{i+1:02}',name=name,bad=bad,good=good,hint=hint,out=out,failure=failure))

lessons=[]
tasks=[]
for n,(group,lesson) in enumerate(zip(read("tasks.txt").split("\n\n"),rows("lessons")),1):
    name,timing,goal,a,b,repair,home,lab,inputs=lesson
    sid=f'{n:02}'
    exercises=[]
    lines=group.splitlines()
    for j,line in enumerate(lines):
        title,values,expr=line.split('|')
        vals=list(map(ast.literal_eval,values.split(';')))
        stage=0 if j<(10 if n==3 else 5 if n==8 else 7 if n in (4,5,6) else 8) else 2 if j>=len(lines)-(3 if n in (3,8) else 2) else 1
        eid=f'E{len(tasks)+1:03}'
        func='def solve(x):\n    return '
        demo=f'\n\nprint(solve({vals[0]!r}))'
        solution=func+expr+demo
        scope={}
        exec(func+expr,scope)
        results=[scope['solve'](v) for v in vals]
        checks='\n'.join(f'assert solve({v!r}) == {r!r}, "Check case {k+1}"' for k,(v,r) in enumerate(zip(vals,results)))
        checks+="\nprint('Tests passed')"
        run(solution+'\n'+checks)
        rationale=next((s for t,s in [
            (' if ','A condition chooses which values to include or which result to return. Check both outcomes.'),
            (' for ','The loop binds each member in turn. Trace one member before processing the rest.'),
            ('sorted','Sorting builds a fresh ordered list and keeps the original order available.'),
            ('set(','A set keeps one copy of each distinct hashable value.'),
            ('[','Indexing selects a part of the input. A slice excludes its stop position.'),
            ('.','The operation uses the value to the left of the dot or a decimal constant. Inspect its type.'),
            ('%','The remainder counts what cannot fit in a complete group.'),
            ('//','Floor division counts whole groups for nonnegative quantities.'),
            ('*','Multiplication scales a numeric value or repeats a sequence.'),
            ('/','True division keeps the fractional part of a share.'),
            ('(','The call evaluates its argument before passing the value to the function.'),
            ('<','The comparison returns a Boolean. Test the exact boundary.'),
            ('>','The comparison returns a Boolean. Test the exact boundary.')
        ] if t in expr),'Substitute the input for x and evaluate the right side before returning the result.')
        task=dict(id=eid,session=sid,title=title,difficulty=['Beginner','Intermediate','Challenging'][stage],minutes=[5,10,15][stage],
                  starter=func+'None'+demo,solution=solution,tests=checks,inputs=repr(vals),outputs=repr(results),expected=run(solution),
                  hint=f'Start with {vals[0]!r} ({type(vals[0]).__name__}). The first result should be a {type(results[0]).__name__}.',
                  why=rationale+f' With x = {vals[0]!r}, {expr} gives {results[0]!r}.')
        tasks.append(task)
        exercises.append(eid)
    lessons.append(dict(id=sid,slug=name.lower().replace(' ','-'),name=name,timing=timing,minutes=120,objective=goal,body=[a,b],mistake=repair,home=home,lab=lab,inputs=inputs.replace(',','\n'),output=run(lab,inputs),prerequisites=[f'{n-1:02}'] if n>1 else [],related=[f'{n+1:02}'] if n<8 else ['07'],delivery='Guided',difficulty='Beginner' if n<5 else 'Intermediate',exerciseIds=exercises,assessmentIds=['quiz'+sid,'midpoint' if n<=4 else 'final']))
    parts=[intro(name),md(goal+'\n\n'+a+'\n\n'+b),md('Run the demonstration. Replace the sample answers to explore a boundary.'),
           code('answers=iter('+repr(inputs.split(','))+')\n'+lab.replace('input(', 'ask(')) if not inputs else code('answers=iter('+repr(inputs.split(','))+')\nask=lambda prompt: next(answers)\n'+lab)]
    if inputs:
        parts[-1].source=parts[-1].source.replace('input(','ask(')
    for t in tasks[-len(lines):]:
        parts.extend([md('### '+t['id']+' '+t['title']+'\n\n'+t['hint']),code(t['starter']),md(t['why']),code(t['solution']+'\n'+t['tests'])])
    parts.append(md('### Homework\n'+home))
    book('session'+sid,parts)

optional=[]
for name,text,task,src in rows('optional'):
    optional.append(dict(name=name,text=text,task=task,code=src,out=run(src)))

def trace(src):
    steps=[]
    def watch(frame,event,arg):
        if frame.f_code.co_filename=='lesson' and event in ('line','return','exception'):
            env={}
            for k,v in frame.f_locals.items():
                if k.startswith('_') or callable(v): continue
                env[k]=repr(vars(v)) if hasattr(v,'__dict__') and type(v).__module__=='lab' else re.sub(' at 0x[0-9A-Fa-f]+','',repr(v))
            steps.append(dict(line=frame.f_lineno,event=event,frame=frame.f_code.co_name,values=env))
        return watch
    try:
        sys.settrace(watch)
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(src,'lesson','exec'),{'__name__':'lab'})
    finally:
        sys.settrace(None)
    return steps

traces=[dict(name=n,code=c,steps=trace(c)) for n,c in rows('traces')]
sources=json.loads(read('sources.json'))
concepts=rows('concepts')
examples=[group.replace('~','\n').split('<<<') for group in read('examples.txt').replace('\n\n','@@').replace('\n','<<<').split('@@')]
assert list(map(len,examples))==list(map(len,concepts))
mapping=[]
for ch,page in enumerate(sources):
    session=[1,1,1,5,5,2,5,3,2,3,4,3,4,6,7,7,7,7,4,8,1,8][ch]
    sid=f'{session:02}'
    labs=[t for t in tasks if t['session']==sid]
    chapter=0<ch<20
    file=f'chap{ch:02}' if chapter else 'session'+sid
    if chapter:
        original=nb.read('seeds/'+file+'.ipynb',4).cells
        parts=[intro(page['sec'][0][1]),*original[:4]]
    for j,(anchor,label) in enumerate(page['sec']):
        link=page['url']+'#'+anchor
        t=labs[(j+ch)%len(labs)]
        example=t['solution']
        if not chapter:
            text=['Pick one concrete task and a measurable result before starting.','Test the first receipt with a friend new to Python.','Write down one program you want to build.','Follow a session link and return using the reading index.','Compare the chapter list with your prior edition.','Download a session lab and run the first cell.','Choose a lab and plan one prediction question.','Record the author and edition when sharing a reference.'][j] if ch==0 else ('Download a blank chapter and keep the lab closed for your first attempt.' if ch==20 else 'Instructor resources belong to the original author. Use the course final for self-assessment.')
        elif j<len(concepts[ch-1]):
            text=concepts[ch-1][j]
            example=examples[ch-1][j]
            if ch!=7 or j!=7: run(example)
        elif 'Glossary' in label:
            text='Define '+page['sec'][1][1]+' in your own words. Give one example and one counterexample.'
        elif 'ebugging' in label:
            bug=bugs[(ch*2)%30]
            text='Debug this case. '+bug['hint']+'. Expected output: '+repr(bug['out'])
            text+='\n'+bug['bad']
            example=bug['good']
        elif 'assistant' in label.lower():
            text='Draft a question about '+t['title']+'. Evaluate the answer against both test cases without sharing real data.'
        else:
            text=t['title']+'. Use inputs '+t['inputs']+' and check against '+t['outputs']+'.'
        pos=len(parts) if chapter else 1
        mapping.append(dict(id=f'{ch:02}-{j:02}',chapter=ch,heading=label,source=link,session=sid,notebook=file,cell=f'lab-{pos}',complete=False,text=text,code=example))
        if chapter:
            parts.extend([md('## '+label+'\n'+text+'\n\n[Read original]('+link+')'),code('# Try it here'),md('Worked example' if j<len(concepts[ch-1]) else 'Worked practice'),code(example)])
    if chapter:
        if ch in (3,7,13):
            parts.extend([md('Additional lab'),code(traces[{3:13,7:5,13:16}[ch]]['code'])])
        if ch==13:
            parts.extend([md('Write a CSV through a temporary sibling. Inspect the file before exporting.'),code("import logging, csv, tempfile\nfrom pathlib import Path\nwith tempfile.TemporaryDirectory() as d:\n    p=Path(d)/'sales.csv'\n    tmp=p.with_suffix('.tmp')\n    with tmp.open('w',newline='',encoding='utf8') as f:\n        csv.writer(f).writerows([['id','value'],['A',5]])\n    tmp.replace(p)\n    logging.info('Saved report')\n    print(p.read_text())")])
        parts.append(original[-1])
        book(file,parts)
        book('blank/'+file,[code('# Try your solution here') if c.cell_type=='code' else c for c in parts])

for i,folder in enumerate(('tracker','manager'),1):
    name=f'project{i:02}'
    parts=[intro(folder.title()),*nb.read('seeds/'+name+'.ipynb',4).cells[:4],
           md('Create a separate temporary workspace, inspect each module and run the acceptance tests. Download the resulting archive before closing Colab.'),
           code('import tempfile, subprocess, sys, shutil\nfrom pathlib import Path\nroot=Path(tempfile.mkdtemp())')]
    for p in sorted(Path('projects',folder).glob('*.py')):
        parts.extend([md('## '+p.name+'\nPredict which inputs this module accepts. Change one validation rule and rerun the tests.'),code("source="+repr(read(p))+"\n(root/"+repr(p.name)+").write_text(source,encoding='utf8')")])
    parts.extend([code("subprocess.run([sys.executable,'-m','unittest'],cwd=root,check=True)\nprint(shutil.make_archive('Ahmed-Salama-"+folder+"','zip',root))"),md('Extract the archive on your laptop. Run python main.py. In VS Code pause at save with F9, start with F5 and use F10 to step.')])
    book(name,parts)
write('src/course.json',dict(lessons=lessons,tasks=tasks,bugs=bugs,optional=optional,traces=traces))
write('public/map.json',mapping)
write('src/map.json',mapping)
