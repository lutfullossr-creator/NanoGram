#!/usr/bin/env python3
"""Idempotent, fail-soft: complete ru/en dictionary additions, names never auto-translated, login improvements.
Usage: apply_ng_b7.py index.html (exit 0 ok/already, 2 anchor missing -> file untouched)"""
import sys, os, re, json
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from ng_b7_data import ENTRIES, RULES
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'id="ng-b7"' in s:
    print('already patched'); sys.exit(0)
def once(s, old, new):
    if s.count(old) != 1:
        print('ANCHOR MISSING/AMBIGUOUS:', old[:70], s.count(old)); sys.exit(2)
    return s.replace(old, new)
# dictionary (RAW holds [en, ru]); existing keys declared later win, so new ones never override old
raw = ''.join(json.dumps(u, ensure_ascii=False) + ': ' + json.dumps([e, r], ensure_ascii=False) + ', ' for u, e, r in ENTRIES)
s = once(s, 'var RAW={', 'var RAW={' + raw)
rules = ''.join(json.dumps([rx, [e, r]], ensure_ascii=False) + ', ' for rx, e, r in RULES)
s = once(s, 'RULES=[', 'RULES=[' + rules)
# the in-app translator must never touch protected (name / message) elements
s = once(s, "var SKIP='script,style,textarea,input,[contenteditable],noscript';",
            "var SKIP='script,style,textarea,input,[contenteditable],noscript,[translate=\"no\"]';")
blk = open(os.path.join(here, 'ng-b7.html'), encoding='utf-8').read()
i = s.rfind('</body>')
if i < 0: print('no </body>'); sys.exit(2)
s = s[:i] + blk + '\n' + s[i:]
open(p, 'w', encoding='utf-8').write(s)
print('patched')
