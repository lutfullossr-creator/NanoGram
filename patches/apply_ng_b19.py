#!/usr/bin/env python3
"""NG-B19 idempotent: activity log, block, announcements. Usage: apply_ng_b19.py index.html"""
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'id="ng-b19"' in s:
    print('already patched'); sys.exit(0)
i = s.rfind('</body>')
if i < 0: print('no </body>'); sys.exit(2)
blk = open(os.path.join(here, 'ng-b19.html'), encoding='utf-8').read()
open(p, 'w', encoding='utf-8').write(s[:i] + blk + '\n' + s[i:])
print('patched')
