#!/usr/bin/env python3
"""Idempotent: media bubbles always render. Usage: apply_ng_b5.py index.html"""
import sys, os
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'id="ng-b5"' in s:
    print('already patched'); sys.exit(0)
blk = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ng-b5.html'), encoding='utf-8').read()
i = s.rfind('</body>')
if i < 0: print('no </body>'); sys.exit(2)
open(p, 'w', encoding='utf-8').write(s[:i] + blk + '\n' + s[i:])
print('patched')
