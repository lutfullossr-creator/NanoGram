#!/usr/bin/env python3
"""Idempotent, fail-soft: dl 'wait' state, upload retry, decrypt keep, media prefetch.
Usage: apply_ng_b3.py index.html (exit 0 ok/already, 2 anchor missing -> file untouched)"""
import sys, os
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'id="ng-b3"' in s:
    print('already patched'); sys.exit(0)
blk = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ng-b3.html'), encoding='utf-8').read()
def rep(s, old, new):
    if s.count(old) != 1:
        print('ANCHOR MISSING/AMBIGUOUS:', old[:70], s.count(old)); sys.exit(2)
    return s.replace(old, new)
s = rep(s, "else if(o.s==='cancel'){ drop(o.id,0); }",
        "else if(o.s==='wait'){ setP(it,(o.p>=0?o.p:-1),'Internet kutilmoqda\u2026 qaytgach davom etadi'); }\n  else if(o.s==='cancel'){ drop(o.id,0); }")
s = rep(s, "      m.text = await e2eDecrypt(m.text,peer);\n    }\n    out.push(m);",
        "      m.text = window._ngDecKeep ? await window._ngDecKeep(m,peer) : await e2eDecrypt(m.text,peer);\n    }\n    out.push(m);")
i = s.rfind('</body>')
if i < 0: print('no </body>'); sys.exit(2)
s = s[:i] + blk + '\n' + s[i:]
open(p, 'w', encoding='utf-8').write(s)
print('patched')
