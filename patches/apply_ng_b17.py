#!/usr/bin/env python3
"""NG-B17 idempotent, fail-soft: images (max 12) in Savollar, swipe carousel, crop, back-button layer.
Usage: apply_ng_b17.py index.html (exit 0 ok/already, 2 anchor missing -> file untouched)"""
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'id="ng-b17"' in s:
    print('already patched'); sys.exit(0)
a = "/*NG-B11*/['.es-bd.in'"
if s.count(a) != 1:
    print('ANCHOR MISSING/AMBIGUOUS (back layer list):', s.count(a)); sys.exit(2)
s = s.replace(a, "/*NG-B17*/['.ng-ov.on',shown,function(e){try{e.__ngClose&&e.__ngClose()}catch(x){}}],\n  " + a)
blk = open(os.path.join(here, 'ng-b17.html'), encoding='utf-8').read()
i = s.rfind('</body>')
if i < 0: print('no </body>'); sys.exit(2)
open(p, 'w', encoding='utf-8').write(s[:i] + blk + '\n' + s[i:])
print('patched')
