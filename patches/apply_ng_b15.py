#!/usr/bin/env python3
"""NG-B15 idempotent, fail-soft: no double file send, no auto re-send, manual retry in chat,
Cloudinary 'bin' fallback, hidden in-app upload card. Usage: apply_ng_b15.py index.html
(exit 0 ok/already, 2 anchor missing -> file untouched)"""
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'id="ng-b15"' in s:
    print('already patched'); sys.exit(0)
def once(s, old, new):
    if s.count(old) != 1:
        print('ANCHOR MISSING/AMBIGUOUS:', old[:80].replace('\n', ' '), s.count(old)); sys.exit(2)
    return s.replace(old, new)

# --- NG-CODE-1: its own file retry layer caused the duplicate send -> pass straight through, purge old queue
s = once(s, "if(!H||typeof pendingAttachType==='undefined'||pendingAttachType!=='file'",
            "if(!H||true||typeof pendingAttachType==='undefined'||pendingAttachType!=='file'")
s = once(s, "    LIVE[r.id]=r;run1(r);\n", "    del(r.id);\n")

# --- b8: no automatic retry; failed items stay in the chat with a manual retry button
s = once(s, "var DBN='ng_outbox', ST='o', active={};", "var DBN='ng_outbox', ST='o', active={}, FAILED={};")
s = once(s, "if(!local){ local=mk(rec,burl); local._ngUp=1; arr.push(local); } else { local.mediaData=burl; local._ngUp=1; }",
            "if(!local){ local=mk(rec,burl); local._ngUp=1; arr.push(local); } else { local.mediaData=burl; local._ngUp=1; }\n    delete local._ngFail; delete FAILED[rec.id]; (window._ngNH=window._ngNH||{})[rec.id]=rec.name;")
old_fail = """        rec.tries=(rec.tries||0)+1;
        if(rec.tries>=6||navigator.onLine!==false&&rec.tries>=3){ del(rec.id); var k=arr.indexOf(local); if(k>-1) arr.splice(k,1); rerender(rec); try{ notif('Fayl yuborilmadi','error',4000); }catch(e){} return; }
        put(rec); try{ notif('Yuborilmadi \u2014 internet kelganda o\\u02BBzi yuboriladi','error',4500); }catch(e){}
        return;"""
new_fail = """        rec.tries=(rec.tries||0)+1; rec.failed=1; FAILED[rec.id]=rec; local._ngFail=1; put(rec);
        rerender(rec); decorate();
        return;"""
s = once(s, old_fail, new_fail)
old_resume = """  function resume(){
    all().then(function(a){ a.forEach(function(r){ if(r&&r.blob&&!active[r.id]) run(r,r.blob); }); }).catch(function(){});
  }"""
new_resume = """  function T(u,e,r){ try{ return window.ngL?ngL(u,e,r):u; }catch(x){ return u; } }
  function decorate(){
    try{ Object.keys(FAILED).forEach(function(id){
      var el=document.querySelector('[data-mid="'+id+'"]'); if(!el||el.querySelector('.ng-failbar')) return;
      el.setAttribute('data-ngfail','1');
      var b=document.createElement('div'); b.className='ng-failbar'; b.setAttribute('translate','no');
      b.innerHTML='<span>\\u26A0 '+T('Yuborilmadi','Not sent','Не отправлено')+'</span><button type="button" onclick="event.stopPropagation();ngRetryMedia(\\''+id+'\\')">'+T('Qayta urinish','Retry','Повторить')+'</button><button type="button" class="x" onclick="event.stopPropagation();ngDropMedia(\\''+id+'\\')">\\u2715</button>';
      (el.querySelector('.msg-bubble')||el).appendChild(b);
    }); }catch(e){}
  }
  window._ngDecor=decorate;
  window.ngRetryMedia=function(id){ var r=FAILED[id]; if(!r||!r.blob||active[id]) return; delete FAILED[id]; run(r,r.blob); };
  window.ngDropMedia=function(id){ var r=FAILED[id]; delete FAILED[id]; if(!r) return; try{ var a=list(r); for(var i=a.length-1;i>=0;i--) if(a[i]&&a[i].id===id) a.splice(i,1); }catch(e){} del(id); rerender(r); };
  /* avtomatik qayta yuborish YO'Q: faqat xatoli yuborilmalar chatda ko'rsatiladi */
  function restore(){
    all().then(function(a){ a.forEach(function(r){
      if(!r||!r.blob||active[r.id]) return; r.failed=1; FAILED[r.id]=r;
      try{ var arr=list(r); if(!arr.some(function(x){ return x&&x.id===r.id; })){ var l=mk(r,URL.createObjectURL(r.blob)); l._ngUp=1; l._ngFail=1; arr.push(l); } rerender(r); }catch(e){}
    }); decorate(); }).catch(function(){});
  }"""
s = once(s, old_resume, new_resume)
s = once(s, "setTimeout(function(){ purge(); resume(); },5000);\n  window.addEventListener('online',function(){ setTimeout(resume,1500); });",
            "setTimeout(function(){ purge(); restore(); },5000);")
s = once(s, "var blob=o.fileOrBlob, rec={id:'m_'+Date.now()+'_'+Math.random().toString(36).slice(2,6),type:o.type,",
            "var blob=o.fileOrBlob, rec={id:'m_'+Date.now()+'_'+Math.random().toString(36).slice(2,6),type:o.type,")

# --- upload: no raw server text in toast; fewer internal network retries; hide in-app card (native notification stays)
s = once(s, "try{ notif('Yuklash xatosi: '+(e&&e.message||'noma\\u02BClum'),'error',6000); }catch(_){}",
            "try{ notif(window.ngL?ngL('Yuborilmadi','Not sent','Не отправлено'):'Yuborilmadi','error',3500); }catch(_){}")
s = once(s, "if(/Bekor/.test(m)||/Cloudinary 4\\d\\d/.test(m)||++tries>12) throw e;",
            "if(/Bekor/.test(m)||/Cloudinary 4\\d\\d/.test(m)||++tries>2) throw e;")
s = once(s, "var id=uid('u'), it=card(id,'up',label), n=NN(), last=-1, lt=0;",
            "var id=uid('u'), it=card(id,'up',label), n=NN(), last=-1, lt=0;\n  try{ it.el.style.display='none'; }catch(e){}")

blk = open(os.path.join(here, 'ng-b15.html'), encoding='utf-8').read()
i = s.rfind('</body>')
if i < 0: print('no </body>'); sys.exit(2)
open(p, 'w', encoding='utf-8').write(s[:i] + blk + '\n' + s[i:])
print('patched')
