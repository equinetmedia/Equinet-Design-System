"""End-to-end: build the worked examples, package them, then run verify.py on the output.
    EQUINET_REPO=/path/to/repo python build_examples.py out_dir"""
import sys
from example_perception_gap import GRAPHICS, SLUG
from package_page import build
out = sys.argv[1] if len(sys.argv) > 1 else 'out'
items = [dict(key=k, desktop=f(), mobile=f(True), file=SLUG[k], placement='(example)') for k, f in GRAPHICS.items()]
for it in items:
    for g in (it['desktop'], it['mobile']):
        for w in g.warn: print('WARN', w)
print(build(items, out, '2026-12-01', 'Perception gap: worked examples (2026-12 style)',
            'Generated twins of five reference files in assets/infographics/.'))
