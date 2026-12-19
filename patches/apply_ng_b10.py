#!/usr/bin/env python3
"""Run bosilganda natija oynasi darhol ochiladi. Idempotent, fail-soft (exit 2 = anchor yo'q)."""
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'NG-B10' in s:
    print('already patched'); sys.exit(0)
old = "S.rn.onclick=function(){run()};"
if s.count(old) != 1:
    print('ANCHOR MISSING', s.count(old)); sys.exit(2)
new = ("S.rn.onclick=function(){/*NG-B10*/if(/^(html?|svg)$/.test(S.ext)){S.tab='out';view();S.st.textContent='\u23f3'}"
       "requestAnimationFrame(function(){setTimeout(function(){run();if(S.st.textContent==='\u23f3')S.st.textContent=''},0)})};")
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('patched')
