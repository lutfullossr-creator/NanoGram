#!/usr/bin/env python3
"""Idempotent, fail-soft (exit 2 = anchor missing, file untouched). usage: apply_ng_b8.py index.html"""
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'id="ng-b8"' in s:
    print('already patched'); sys.exit(0)
def once(s, old, new):
    if s.count(old) != 1:
        print('ANCHOR MISSING/AMBIGUOUS:', old[:80].replace('\n', '\\n'), s.count(old)); sys.exit(2)
    return s.replace(old, new)
# 1) media yuborish: avval telefon xotirasiga, keyin yuklash (base64 fallback yo'q)
STARTS = ["    const _big=file.size>5*1024*1024;", "    const dataUrl=await readFileAsDataURL(fileOrBlob, setUploadProgress);"]
a = -1
for st in STARTS:
    if s.count(st) == 1: a = s.find(st); break
e_marker = "    notif('✅ Yuborildi!','success',1500);\n"
b = s.find(e_marker, a) if a >= 0 else -1
if a < 0 or b < 0:
    print('ANCHOR MISSING: handleMediaFile'); sys.exit(2)
seg = s[a:b + len(e_marker)]
if 'fbSendGroupMsg(gid, gMsgObj)' not in seg or 'uploadToStorage(fileOrBlob, msgId, uploadType)' not in seg:
    print('handleMediaFile body changed'); sys.exit(2)
tov = "(typeof _toUid!=='undefined'?_toUid:currentChatUserId)"
gid = "(typeof _gid0!=='undefined'?_gid0:currentGroupId)"
new = ("    hideUploadProgress();\n"
       "    await window._ngSendMediaFlow({file:file,type:type,fileOrBlob:fileOrBlob,audioDuration:audioDuration,key:key,gid:" + gid + "||null,to:" + tov + "});\n")
s = s[:a] + new + s[b + len(e_marker):]
# 2) shifrni qayta tekshirish: har peer uchun bir marta
s = once(s, "if(fail(t)){ try{ await e2eGetSharedKey(peer,true); t=await e2eDecrypt(enc,peer); }catch(e){} }",
            "if(fail(t)&&!(window._ngKeyTried=window._ngKeyTried||{})[peer]){ window._ngKeyTried[peer]=1; try{ await e2eGetSharedKey(peer,true); t=await e2eDecrypt(enc,peer); }catch(e){} }")
# 3) media oldindan yuklash: faqat rasm, tez tarmoqda, oxirgi 12 ta; video yo'q
s = once(s, "(arr||[]).slice(-40).forEach(function(m){", "if(window.ngSlow&&ngSlow()) return; (arr||[]).slice(-12).forEach(function(m){")
s = once(s, "var t=m.mediaType; if(t!=='image'&&t!=='video') return;", "var t=m.mediaType; if(t!=='image') return;")
# 4) chatdagi video: sekin tarmoqda avtomatik yuklanmaydi
s = once(s, 'preload="metadata" muted playsinline webkit-playsinline onloadedmetadata="ngVbMeta(this)"',
            'preload="\'+(window.ngSlow&&ngSlow()?\'none\':\'metadata\')+\'" muted playsinline webkit-playsinline onloadedmetadata="ngVbMeta(this)"')
# 5) b7 kuzatuvchisi yengillashtiriladi
s = once(s, "function push(n){ if(n.nodeType!==1) return; q.push(n);",
            "function push(n){ if(n.nodeType!==1||q.indexOf(n)>-1) return; if(q.length>150){ q=[document.body]; } else q.push(n);")
s = once(s, "push(ms[i].target.parentElement); } })\n    .observe(document.body,{childList:true,subtree:true,characterData:true});", "push(ms[i].target.parentElement); } })\n    .observe(document.body,{childList:true,subtree:true});")
# 6) fayl bubble: nomdagi ' " \ onclick'ni buzmasin
NM = "const _nm=escHtml(m.fileName||'file');"
if s.count(NM) == 1:
    s = s.replace(NM, "const _nm=escHtml(String(m.fileName||'file').replace(/[\\\\'\"]/g,'\\u2019'));")
else:
    print('warn: _nm anchor not found, skipped')
blk = open(os.path.join(here, 'ng-b8.html'), encoding='utf-8').read()
i = s.rfind('</body>')
if i < 0: print('no </body>'); sys.exit(2)
s = s[:i] + blk + '\n' + s[i:]
open(p, 'w', encoding='utf-8').write(s)
print('patched')
