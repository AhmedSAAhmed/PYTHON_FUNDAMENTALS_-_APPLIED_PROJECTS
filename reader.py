"""Ahmed Salama | Compile the book, its function index and tested outputs."""
import ast
import contextlib
import io
import json
import re
import tempfile
from pathlib import Path

def read(name):
    return Path(name).read_text(encoding="utf8").strip()

def evaluate(src):
    output=io.StringIO()
    with tempfile.TemporaryDirectory() as tmp, contextlib.chdir(tmp), contextlib.redirect_stdout(output):
        exec(src,{'__name__':'lab'})
    text=output.getvalue().rstrip().replace(str(Path(tmp)), "/workspace")
    return text.replace(chr(92),"/") if text.startswith("/workspace") else text

def calls(src):
    result=set()
    for node in ast.walk(ast.parse(src)):
        if isinstance(node,ast.Call):
            if isinstance(node.func,ast.Name):
                result.add(node.func.id+'()')
            elif isinstance(node.func,ast.Attribute):
                result.add(node.func.attr+'()')
    return sorted(result)

def section(key,title,before,src='',after=''):
    # Expand single-line suites and space operators consistently in the reader.
    if src and key[:2].isdigit() and not any(line.lstrip().startswith('#') for line in src.splitlines()):
        src=ast.unparse(ast.parse(src))
    return dict(key=key,title=title,before=before,code=src,after=after,
                output=evaluate(src) if src else '',calls=calls(src))

mapping=json.loads(read('src/map.json'))
notes=[g.splitlines() for name in ('reader-notes.txt','reader-later.txt') for g in read(name).split('\n\n')]
assert [len(g) for g in notes]==[len(g.split('|')) for g in read('concepts.txt').splitlines()]
chapters=[]
preface=[
'The first time you run a program, the most useful question is often a small one. Which line produced that number? If you can point to it, change it and predict the next answer, you have already begun to read programs as a programmer does.',
'You can start here without knowing how to write a line of code. You will need a browser for the first experiments and a computer with Python 3 for the final projects. If you have used a spreadsheet, you have already seen what happens when changing an input changes a calculated result.',
'By the last chapter you should be able to read a traceback, trace a value across several calls and choose a representation for data that must survive a restart. The two projects ask you to demonstrate all three abilities with records you can inspect yourself.',
'Use the left column to choose a chapter. The contents on the right lead to individual sections. Each example includes a copy control and an editor. The function index groups calls by name, so you can return to a particular method without remembering where you first saw it.',
'The reading sequence has a companion path through eight guided sessions. If you are studying independently, read a chapter first and attempt a practice problem before opening a worked solution. If you are in class, follow the session links and use these chapters for a slower second pass.',
'Start with the first receipt calculation. Change just one expense, write down the balance you expect and run the code. When the result differs from your prediction, record both numbers before changing anything else. This habit pays off when programs grow longer.',
'For a group lesson, ask everyone to predict a result independently. Collect two different predictions, then follow the program line by line until the predictions diverge. A good disagreement often reveals a hidden assumption about a name, a comparison or the order of operations.',
'Programming grows through shared tools and careful reading. The sources and notebook page distinguishes the external reading material from the explanations, practice programs and projects developed for this course.'
]
for n in range(20):
    entries=[m for m in mapping if m['chapter']==n]
    parts=[]
    for j,m in enumerate(entries):
        title=m['heading']
        if n==0:
            part=section(m['id'],title,preface[j])
        elif j<len(notes[n-1]):
            part=section(m['id'],title,notes[n-1][j],m['code'],m['text'])
        elif 'Glossary' in title:
            part=section(m['id'],title,'Try explaining each term without looking at the definition. Follow the link to reread the example that introduced it.')
        elif 'Exercises' in title:
            part=section(m['id'],title,'Work through the following problems in order. Write down one expected result before opening an editor. When the first example works, try the remaining inputs and explain why they lead to different answers.')
        elif 'assistant' in title.lower():
            part=section(m['id'],title,m['text']+' Ask for an explanation of one decision in the algorithm. Compare the explanation with what happens when you run the smallest input.')
        else:
            part=section(m['id'],title,m['text'],m['code'])
        if title.startswith('2.9.'):
            parts.append(section('02-comments','2.8. Comments',
                'A line that changes a price tells us how the calculation works. It rarely tells us why that particular rate was chosen. A comment gives a future reader the missing reason. Python ignores the characters after a hash mark until the end of the line, unless the mark occurs inside a string.',
                'price = 80\n# The afternoon shift pays half the regular price.\nprint("Ticket #7", price / 2)',
                'Remove the comment and run the calculation again. The result stays the same. Now remove the hash mark inside the quotes. This time the label changes because the mark was part of the data.'))
        parts.append(part)
    chapters.append(parts)
for i,project in enumerate(read('projects/chapters.txt').split('\n\n'),1):
    lines=project.splitlines()
    parts=[section(f'p{i}-00',f'Project {i}. '+lines[0],
        ['We will follow one month of purchases from a paper receipt to a saved report. Each example is small enough to run on its own. At the end, download the complete program and repeat the same checks after a restart.',
         'We will track a product from its first appearance in a catalog to a restocking task that survives a restart. Each example isolates a decision made by the complete manager.'][i-1])]
    for j,line in enumerate(lines[1:],1):
        heading,lead,src,after=line.split('|')
        parts.append(section(f'p{i}-{j:02}',f'{i}.{j}. '+heading,lead,src.replace('~','\n'),after))
    chapters.append(parts)
assert len({s['key'] for c in chapters for s in c})==sum(map(len,chapters))==344
Path('src/reader.json').write_text(json.dumps(chapters,ensure_ascii=False,indent=1)+'\n',encoding='utf8')
print(len(chapters),'chapters including preface and projects,',sum(bool(s['code']) for c in chapters for s in c),'checked examples')
