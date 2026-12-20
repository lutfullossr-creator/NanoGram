#!/usr/bin/env python3
"""Ilovalarim: yangilash yuklanayotgan bo'lsa tugma 'Yuklanmoqda' holatini ko'rsatadi (qayta yuklamaydi). Idempotent, fail-soft."""
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'NG-B12' in s:
    print('already patched'); sys.exit(0)
old = "set(_ngt('ngx_497'),null,'refresh');btn.onclick=function(){/* NG-STORE-1 */"
if s.count(old) != 1:
    print('ANCHOR MISSING', s.count(old)); sys.exit(2)
new = ("set(_ngt('ngx_497'),null,'refresh');/*NG-B12*/try{if(window.NGNative&&NGNative.apkRunning&&NGNative.apkRunning()){window.__esBtn={set:set,info:info,n:a.name};NGNative.installApk(url,a.name)}}catch(e){}"
       "btn.onclick=function(){/* NG-STORE-1 */")
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('patched')
