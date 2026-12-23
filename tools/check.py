#!/usr/bin/env python3
"""Check every lesson.

  python3 tools/check.py                # all lessons
  python3 tools/check.py edit-mode      # only these slugs

For each lesson it runs every <Code file="*.py"> block in REAL Blender: the bpy module from PyPI
(pip install bpy==5.3.1 in a Python 3.13 virtual environment; point BPY_PYTHON at its python, default
/tmp/bpy3.13/bin/python). Each block starts from Blender's factory-default scene (the default cube,
camera and light), so a script that works here works when pasted into a fresh Blender's Text Editor.
<Code check="skip"> is left out; <Code check="chain"> runs straight after the block before it, in the
same Blender session (for a script split into parts). A block may print; it fails on any exception.
The checker then runs the lesson's own assertions: a line '# check: <python expression>' inside a
block is evaluated after the block and must be true (the expression is not shown specially; it is a
normal comment to readers).

It also checks that every <Fig name> exists, every <Quiz> answer index is in range, every <Nodes>
has rows, there are at least 3 exercises with solutions, and every video id is in src/data/videos.js.
"""
import re, subprocess, sys, os, pathlib, json, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
LES, FIGS = ROOT / 'src/pages/lessons', ROOT / 'src/figs'
BPY = os.environ.get('BPY_PYTHON', '/tmp/bpy3.13/bin/python')
CODE = re.compile(r'<Code\b([^>]*)>(.*?)</Code>', re.S)
FENCE = re.compile(r'```python[^\n]*\n(.*?)\n```', re.S)
VIDEOS = set(re.findall(r"^\s*['\"]?([\w-]{11})['\"]?\s*:", (ROOT / 'src/data/videos.js').read_text(), re.M))

RUNNER = r'''
import bpy, sys, json, traceback
blocks = json.load(open(sys.argv[-1]))
out = []
for i, b in enumerate(blocks):
    if not b['chain']:
        bpy.ops.wm.read_factory_settings(use_empty=False)
    g = {'__name__': '__main__'}
    try:
        exec(compile(b['code'], b['file'], 'exec'), g)
        if b['file'].endswith('.py') and 'def register' in b['code'] and 'register' in g and '__main__' not in b['code']:
            pass
        for chk in b['checks']:
            if not eval(chk, g):
                out.append(f"{b['file']}: check failed: {chk}")
    except BaseException as e:
        out.append(f"{b['file']}: {type(e).__name__}: {e}\n" + ''.join(traceback.format_exc().splitlines(True)[-4:]))
print('@@RESULT@@' + json.dumps(out))
'''

def fm_list(fm, key):
    m = re.search(rf'^{key}:\s*\n((?:[ \t]+-.*\n?)+)', fm, re.M)
    return re.findall(r'-\s*"?([\w-]+)"?', m.group(1)) if m else []

def blocks_of(src, errs):
    out = []
    for m in CODE.finditer(src):
        props = dict(re.findall(r'(\w+)="([^"]*)"', m.group(1)))
        name = props.get('file', '')
        if not name.endswith('.py') or props.get('check') == 'skip': continue
        f = FENCE.findall(m.group(2))
        if len(f) != 1: errs.append(f'Code {name}: needs exactly one python fence'); continue
        checks = re.findall(r'#\s*check:\s*(.+)$', f[0], re.M)
        out.append({'file': name, 'code': f[0], 'chain': props.get('check') == 'chain', 'checks': checks})
    return out

def run_blender(blocks, errs):
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as t: json.dump(blocks, t)
    with tempfile.NamedTemporaryFile('w', suffix='.py', delete=False) as r: r.write(RUNNER)
    try:
        p = subprocess.run([BPY, r.name, t.name], capture_output=True, text=True, timeout=900, cwd=tempfile.gettempdir())
    except subprocess.TimeoutExpired:
        errs.append('Blender run timed out'); return
    finally:
        pass
    m = re.search(r'@@RESULT@@(.*)', p.stdout)
    if not m: errs.append('Blender did not finish:\n' + (p.stderr or p.stdout)[-2500:]); return
    errs += json.loads(m.group(1))

def check(path):
    src, errs = path.read_text(), []
    fm = src.split('---', 2)[1] if src.startswith('---') else ''
    vids = re.findall(r'^video:\s*"?([\w-]+)', fm, re.M) + fm_list(fm, 'more') + re.findall(r'<Video id="([\w-]+)"', src)
    if not re.search(r'^video:', fm, re.M): errs.append('no main video in frontmatter')
    errs += [f'video {v} is not in videos.js' for v in vids if v not in VIDEOS]
    for name in re.findall(r'<Fig name="([^"]+)"', src):
        if not (FIGS / f'{name}.svg').exists(): errs.append(f'missing figure {name}')
    if '<Fig' not in src: errs.append('no figure')
    for qm in re.finditer(r'<Quiz q=\{(\[.*?\])\}\s*/>', src, re.S):
        for i, (o, a) in enumerate(re.findall(r'o:\s*\[(.*?)\]\s*,\s*a:\s*(\d+)', qm.group(1), re.S)):
            n = len(re.findall(r"'(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\"", o))
            if int(a) >= n: errs.append(f'quiz question {i + 1}: answer {a} but {n} options')
    if '<Quiz' not in src: errs.append('no quiz')
    for tag in re.finditer(r'<(?:Fig|Nodes)\b.*?/>', src, re.S):
        if '\\"' in tag.group(0): errs.append('a component attribute contains \\" (MDX cannot escape quotes there; use curly quotes)')
    if src.count('<details>') < 3: errs.append('fewer than 3 exercises with solutions')
    for nd in re.finditer(r'<Nodes\b(.*?)/>', src, re.S):
        if 'rows={[' not in nd.group(1): errs.append('a <Nodes> has no rows')
    body = src.split('---', 2)[2] if src.startswith('---') else src
    for comp in ('Fig', 'Nodes', 'Steps', 'Callout', 'Quiz', 'Code', 'Video'):
        if f'<{comp}' in body and f"import {comp} from" not in body: errs.append(f'uses <{comp}> without importing it')
    blocks = blocks_of(src, errs)
    if blocks: run_blender(blocks, errs)
    return errs, len(blocks)

def main():
    slugs = sys.argv[1:]
    paths = [LES / f'{s}.mdx' for s in slugs] if slugs else sorted(LES.glob('*.mdx'))
    bad = 0
    for p in paths:
        errs, n = check(p)
        if errs:
            bad += 1
            print(f'✗ {p.stem}: {len(errs)} problem(s)')
            for e in errs: print('   ' + e.replace('\n', '\n   '))
        else:
            print(f'✓ {p.stem}: {n} script(s) ran in Blender; figures, quiz, exercises and videos fine')
    print(f'{len(paths) - bad} of {len(paths)} lessons pass')
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()
