#!/usr/bin/env python3
"""NG-B22: guruh a'zolari o'chib ketishi, tahrirlangan xabar yangilanmasligi, bloklash va suhbat ro'yxati."""
import sys, os
path = sys.argv[1]
s = open(path, encoding='utf-8').read()
if 'id="ng-b22"' in s:
    print('NG-B22: allaqachon qo\'llangan'); sys.exit(0)

R = [
 # postlar yordamchisi guruhlarnikini bosib yozardi — nomi o'zgartiriladi
 ("function _ngArr(v){ if(!v||typeof v!=='object') return [];", "function _ngPArr(v){ if(!v||typeof v!=='object') return [];"),
 ("let arr=_ngArr(snap.val()); if(sorter)", "let arr=_ngPArr(snap.val()); if(sorter)"),
 ("NGP.posts[uid]=_ngArr(r[0].val());", "NGP.posts[uid]=_ngPArr(r[0].val());"),
 ("NGP.albums[uid]=_ngArr(r[1].val())", "NGP.albums[uid]=_ngPArr(r[1].val())"),
 # ochilgan matn keshi shifrlangan matnga bog'lanadi (tahrir ko'rinsin)
 ("var c=id?pget(id):null; if(c!=null) return c;\n    var t=await e2eDecrypt(enc,peer);",
  "var tag=String(enc).slice(-28), c=id?pget(id):null; if(c!=null&&c.v===tag) return c.t; /* NG-B22 */\n    var old=c==null?null:(typeof c==='string'?c:c.t);\n    var t=await e2eDecrypt(enc,peer);"),
 ("if(fail(t)){ return (m.mediaType||m.hasMedia||m.mediaUrl)?lbl(m):t; }\n    if(id&&t!==enc) pset(id,t);",
  "if(fail(t)){ if(old!=null) return old; return (m.mediaType||m.hasMedia||m.mediaUrl)?lbl(m):t; }\n    if(id&&t!==enc) pset(id,{v:tag,t:t});"),
 # bloklangan odamdan kelgan bildirishnoma jim o'chiriladi
 ("if(!entry) return;\n    _inboxData[snap.key] = entry;",
  "if(!entry) return;\n    if(typeof isBlocked==='function'&&isBlocked(entry.from)){ try{ window.fbDB.ref('tx_inbox/'+cu.id+'/'+snap.key).remove().catch(()=>{}); }catch(_){} return; }\n    _inboxData[snap.key] = entry;"),
]
for old, new in R:
    if s.count(old) != 1:
        print('NG-B22: topilmadi (%d): %s' % (s.count(old), old[:70])); sys.exit(2)
    s = s.replace(old, new)

block = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ng-b22.html'), encoding='utf-8').read()
i = s.rfind('</body>')
if i < 0:
    print('NG-B22: </body> topilmadi'); sys.exit(2)
s = s[:i] + block + s[i:]
open(path, 'w', encoding='utf-8').write(s)
print('NG-B22: qo\'llandi')
