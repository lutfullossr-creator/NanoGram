#!/usr/bin/env python3
"""Idempotent, fail-soft: profile posts/stories persisted in app storage and shown instantly.
Usage: apply_ng_b4.py index.html (exit 0 ok/already, 2 anchor missing -> file untouched)"""
import sys, os
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'id="ng-b4"' in s:
    print('already patched'); sys.exit(0)
blk = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ng-b4.html'), encoding='utf-8').read()
old = "const loaded=isSelf?!!h.p:(posts!==undefined);"
if s.count(old) != 1:
    print('ANCHOR MISSING/AMBIGUOUS', s.count(old)); sys.exit(2)
s = s.replace(old, "const loaded=isSelf?(!!h.p||posts!==undefined):(posts!==undefined);")
i = s.rfind('</body>')
if i < 0: print('no </body>'); sys.exit(2)
s = s[:i] + blk + '\n' + s[i:]
open(p, 'w', encoding='utf-8').write(s)
print('patched')
