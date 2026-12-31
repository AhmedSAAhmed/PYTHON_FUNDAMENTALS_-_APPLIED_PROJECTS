"""Run each distinct student snippet in a disposable working directory."""
from pathlib import Path
import json, contextlib, io, tempfile, traceback

course = json.loads(Path('src/course.json').read_text(encoding='utf8'))
mapping = json.loads(Path('src/map.json').read_text(encoding='utf8'))
def run(source,answers=''):
    output=io.StringIO()
    values=iter(answers.splitlines())
    with tempfile.TemporaryDirectory() as folder,contextlib.chdir(folder),contextlib.redirect_stdout(output):
        exec(source,{'input':lambda *a:next(values),'__name__':'lab'})
    return output.getvalue().rstrip('\n')

for t in course['tasks']:
    run(t['starter'])
    run(t['solution']+'\n'+t['tests'])
for m in course['lessons']:
    assert run(m['lab'],m['inputs'])==m['output']
for b in course['bugs']:
    try:
        failed=run(b['bad'])
    except Exception as e:
        failed=type(e).__name__
    assert failed==b['failure'] and failed!=b['out'],b['id']
    assert run(b['good'])==b['out']
for t in course['optional']:
    assert run(t['code'])==t['out']
for t in course['traces']:
    run(t['code'])
for c in set(m['code'] for m in mapping):
    run(c)
print('Passed lesson, exercise, bug, extension, trace and reading code checks.')
