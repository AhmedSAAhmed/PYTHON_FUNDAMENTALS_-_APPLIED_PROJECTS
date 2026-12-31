"""Ahmed Salama | Verify exports, lesson data and project packages."""
import hashlib,json,tempfile,zipfile,subprocess,sys
from pathlib import Path
import nbformat as nb
def read(file):
    return json.loads(Path(file).read_text(encoding='utf8'))

assert hashlib.sha256(Path('sources.json').read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='f05327f1c4f172d0a68b0490166fb8309f1dc1b01edc967c25c41082a068805d'
course=read('src/course.json')
mapping=read('public/map.json')
assert mapping==read('src/map.json')
assert len(mapping)==327==len({m['id'] for m in mapping})
assert [(m['heading'],m['source']) for m in mapping]==[(h,p['url']+'#'+a) for p in read('sources.json') for a,h in p['sec']]
labs={}
for p in Path('notebooks').rglob('*.ipynb'):
    n=nb.read(p,4)
    nb.validate(n)
    assert all(not c.get('outputs') and c.get('execution_count') is None for c in n.cells)
    labs[p.relative_to('notebooks').with_suffix('').as_posix()]={c.id for c in n.cells}
supplement={n for n in labs if n.startswith(("supplementary/","exam-preparation/","go-further/","toolkit/"))}
assert len(supplement)==78 and sum("/solutions/" in n for n in supplement)==39
assert all(Path("notebooks",n+".py").exists() for n in supplement)
assert len(labs)-len(supplement)==48
for m in mapping:
    assert m['cell'] in labs[m['notebook']]
assert len(set(t['title'] for t in course['tasks']))==120
for t in course['tasks']:
    exec(t['solution'].split('\n\nprint')[0]+'\n'+t['tests'].split("\nprint")[0],{})
for l in course['lessons']:
    assert sum(map(int,l['timing'].split()))==120
for f in Path('public/downloads').glob('*.zip'):
    with zipfile.ZipFile(f) as z, tempfile.TemporaryDirectory() as tmp:
        assert z.testzip() is None
        z.extractall(tmp)
        if 'solution' in f.name or 'broken' in f.name:
            r=subprocess.run([sys.executable,'-m','unittest'],cwd=tmp,capture_output=True)
            if 'broken' in f.name:
                assert r.returncode and b'AssertionError' in r.stderr,r.stderr
            else:
                assert not r.returncode,r.stderr
        if 'starter' in f.name or 'milestones' in f.name:
            for main in Path(tmp).rglob('main.py'):
                subprocess.run([sys.executable,'main.py'],cwd=main.parent,input=b'quit\n',check=True,capture_output=True)
assert len(list(Path('public/downloads').glob('*.zip')))==19
print('Validated 327 reading entries, 48 + 78 notebooks, 120 solutions and 19 archives.')
