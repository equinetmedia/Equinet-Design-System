#!/usr/bin/env python3
"""Package every skill in skills/ as dist/<name>.skill for upload to claude.ai (Settings > Capabilities > Skills,
or an organisation's skill catalogue).   python tools/package-skills.py

A .skill file is a zip whose single top-level folder is the skill. Before packaging, each SKILL.md is checked the way
the uploader checks it: frontmatter present, `name` matching the folder, a `description` under 1024 characters, and
no unquoted ': ' inside the description (the YAML error that stopped a skill loading on 2026-09-26 and 2026-12-01).
Caches and outputs are left out. Exit 1 on any problem; nothing is written for a skill that fails.
"""
import os, re, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {'__pycache__', '.pytest_cache', 'out', 'node_modules'}
VERSION = open(os.path.join(ROOT, 'VERSION')).read().strip()

def check(name, text):
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if not m: return ['no frontmatter']
    fm, errs = m.group(1), []
    n = re.search(r'^name:\s*"?([^"\n]+)"?\s*$', fm, re.M)
    if not n or n.group(1).strip() != name: errs.append(f'name must be "{name}"')
    d = re.search(r'^description:\s*(.*)$', fm, re.M)
    if not d: return errs + ['no description']
    raw = d.group(1).strip()
    quoted = raw[:1] in '\'"' and raw[-1:] == raw[:1]
    body = raw[1:-1] if quoted else raw
    if len(body) > 1024: errs.append(f'description is {len(body)} characters (max 1024)')
    if not quoted and ': ' in body: errs.append("description holds ': ' unquoted: wrap it in single quotes")
    return errs

def main():
    os.makedirs(os.path.join(ROOT, 'dist'), exist_ok=True); bad = 0
    for name in sorted(os.listdir(os.path.join(ROOT, 'skills'))):
        src = os.path.join(ROOT, 'skills', name)
        if not os.path.isfile(os.path.join(src, 'SKILL.md')): continue
        errs = check(name, open(os.path.join(src, 'SKILL.md'), encoding='utf-8').read())
        if errs:
            bad += 1; print(f'FAIL {name}: ' + '; '.join(errs)); continue
        out = os.path.join(ROOT, 'dist', f'{name}.skill')
        with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
            for dp, dn, fn in os.walk(src):
                dn[:] = [d for d in dn if d not in SKIP_DIRS]
                for f in fn:
                    if f.endswith('.pyc') or f == '.DS_Store': continue
                    p = os.path.join(dp, f); z.write(p, os.path.join(name, os.path.relpath(p, src)))
        print(f'PASS {name} -> dist/{name}.skill (design system {VERSION})')
    sys.exit(1 if bad else 0)

main()
