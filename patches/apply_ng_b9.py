#!/usr/bin/env python3
"""Idempotent, fail-soft (exit 2 = anchor missing, file untouched). usage: apply_ng_b9.py index.html"""
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'id="ng-b9"' in s:
    print('already patched'); sys.exit(0)
def opt(s, old, new):
    if s.count(old) == 1: return s.replace(old, new)
    print('warn: anchor skipped', old[:60], s.count(old)); return s
# kod ko'ruvchi: katta faylni blob URL orqali ishga tushirish, katta faylda avtomatik tekshiruvni o'tkazib yuborish
s = opt(s, "S.ran=1;log('i','▶ '+S.name);S.f.srcdoc=d;",
 "S.ran=1;log('i','▶ '+S.name);if(d.length>150000){try{if(S.bu)URL.revokeObjectURL(S.bu);S.bu=URL.createObjectURL(new Blob([d],{type:'text/html'}));S.f.removeAttribute('srcdoc');S.f.src=S.bu}catch(x){S.f.srcdoc=d}}else{S.f.removeAttribute('src');S.f.srcdoc=d}")
s = opt(s, "if(!stay&&check(1)){", "if(!stay&&S.txt.length<300000&&check(1)){")
s = opt(s, "check();S.lw=0;liveOn()}", "if(S.txt.length<300000)check();else log('i','Katta fayl: avtomatik tekshiruv o\\u02BBchirilgan');S.lw=0;liveOn()}")
blk = open(os.path.join(here, 'ng-b9.html'), encoding='utf-8').read()
i = s.rfind('</body>')
if i < 0: print('no </body>'); sys.exit(2)
s = s[:i] + blk + '\n' + s[i:]
open(p, 'w', encoding='utf-8').write(s)
print('patched')
