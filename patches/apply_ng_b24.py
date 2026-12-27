#!/usr/bin/env python3
"""NG-B24: xavfsizlik — foydalanuvchilar ro'yxati faqat kirganlarga, guruhlar faqat a'zolarga (qoidalar v4 bilan)."""
import sys, os
path = sys.argv[1]
s = open(path, encoding='utf-8').read()
if 'id="ng-b24"' in s:
    print('NG-B24: allaqachon qo\'llangan'); sys.exit(0)

edits = [
    # 1) eski nusxadagi memberMap/kickedMap serverdagisini bosib ketmasin
    ('fbSaveGroup',
     "const rest=Object.assign({},plain); delete rest.members; delete rest.kicked;",
     "const rest=Object.assign({},plain); delete rest.members; delete rest.kicked; delete rest.memberMap; delete rest.kickedMap; /* NG-B24 */"),
    # 2) havola/nom orqali qo'shilish: avval o'zini a'zolar ro'yxatiga yozadi
    ('qo\'shilish',
     "window.fbDB.ref('tx_groups/'+g.id+'/members').transaction(function(cur){ var a=_ngArr(cur); if(a.indexOf(uid)<0) a.push(uid); return a; })",
     "window.fbDB.ref('tx_groups/'+g.id+'/memberMap/'+uid).set(g.isPublic?true:(k||'')).catch(function(){}) /* NG-B24 */\n            .then(function(){ return window.fbDB.ref('tx_groups/'+g.id+'/members').transaction(function(cur){ var a=_ngArr(cur); if(a.indexOf(uid)<0) a.push(uid); return a; }); })"),
    # 3) taklif havolasidagi kod darhol saqlanadi (aks holda havola ishlamaydi)
    ('taklif kodi',
     "if(!S.code){ S.code=g.inviteCode||newCode(); refreshSave(); }",
     "if(!S.code){ S.code=g.inviteCode||newCode(); refreshSave(); }\n      if(!g.inviteCode&&window.fbDB){ g.inviteCode=O.code=S.code; window.fbDB.ref('tx_groups/'+gid+'/inviteCode').set(S.code).catch(function(){}); refreshSave(); } /* NG-B24 */"),
]
for name, old, new in edits:
    if s.count(old) != 1:
        print('NG-B24: %s topilmadi (%d)' % (name, s.count(old))); sys.exit(2)
    s = s.replace(old, new)

block = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ng-b24.html'), encoding='utf-8').read()
i = s.rfind('</body>')
if i < 0:
    print('NG-B24: </body> topilmadi'); sys.exit(2)
s = s[:i] + block + s[i:]
open(path, 'w', encoding='utf-8').write(s)
print('NG-B24: qo\'llandi')
