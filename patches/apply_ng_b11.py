#!/usr/bin/env python3
"""Orqaga tugmasi: Ilovalarim (App Store) va kod ko'ruvchi oynalari ham yopiladi. Idempotent, fail-soft."""
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'NG-B11' in s:
    print('already patched'); sys.exit(0)
old = "  ['#ng-vv.open',shown,function(){fn('ngCloseVideo')}]\n ];"
if s.count(old) != 1:
    print('ANCHOR MISSING', s.count(old)); sys.exit(2)
new = ("  ['#ng-vv.open',shown,function(){fn('ngCloseVideo')}],\n"
       "  /*NG-B11*/['.es-bd.in',shown,function(){try{window.EdiStore&&EdiStore.close()}catch(e){}}],\n"
       "  ['#ngc.on',shown,function(){var b=document.getElementById('ngc-b');if(b)b.click()}]\n ];")
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('patched')
