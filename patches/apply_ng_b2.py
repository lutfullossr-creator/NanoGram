#!/usr/bin/env python3
"""Idempotent, fail-soft patcher: offline media restore, reels snapshot, theme flash, XO replay.
Usage: apply_ng_b2.py index.html   (exit 0 = ok/already, exit 2 = anchor missing, file untouched)"""
import sys, json, re, os
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'id="ng-b2"' in s:
    print('already patched'); sys.exit(0)
here = os.path.dirname(os.path.abspath(__file__))
blk = open(os.path.join(here, 'ng-b2.html'), encoding='utf-8').read()

def rep(s, old, new):
    if s.count(old) != 1:
        print('ANCHOR MISSING/AMBIGUOUS:', old[:70], s.count(old)); sys.exit(2)
    return s.replace(old, new)

# 1) IDB load -> restore media
s = rep(s, "if(c.length && !(DB.messages[key]||[]).length){ DB.messages[key]=c; renderChatWindow(key); }",
           "if(c.length && !(DB.messages[key]||[]).length){ DB.messages[key]=(window._ngMedRestore?window._ngMedRestore(c):c); renderChatWindow(key); }")
# 2) snapshot restore -> restore media
s = rep(s, "for(var k in p.messages) if(!DB.messages[k]) DB.messages[k]=p.messages[k]; }",
           "for(var k in p.messages) if(!DB.messages[k]){ DB.messages[k]=p.messages[k]; (p.messages[k]||[]).forEach(function(m){ if(m&&!m.mediaData&&(m.hasMedia||m.mediaType)&&/^https?:/.test(m.mediaUrl||'')) m.mediaData=m.mediaUrl; }); } }")
s = rep(s, "for(var gk in p.gmsgs) if(!DB.groupMessages[gk]) DB.groupMessages[gk]=p.gmsgs[gk]; }",
           "for(var gk in p.gmsgs) if(!DB.groupMessages[gk]){ DB.groupMessages[gk]=p.gmsgs[gk]; (p.gmsgs[gk]||[]).forEach(function(m){ if(m&&!m.mediaData&&(m.hasMedia||m.mediaType)&&/^https?:/.test(m.mediaUrl||'')) m.mediaData=m.mediaUrl; }); } }")
# 3) snapshot must keep mediaUrl: check _ngClean keeps it (only mediaData/dataUrl dropped) - nothing to do
# 4) theme: system must not force dark
s = rep(s, "applyTheme(savedTheme === 'light');",
           "applyTheme(savedTheme==='light'||savedTheme==='dark'?savedTheme:'system');")
# 5) early theme script
early = ("<body>\n<script id=\"ng-theme0\">(function(){try{var m=localStorage.getItem('nanogramTheme');var L;"
         "if(m==='light')L=true;else if(m==='dark')L=false;else{try{L=window.NanoNative&&NanoNative.isDark?!NanoNative.isDark():matchMedia('(prefers-color-scheme: light)').matches}catch(e){L=false}}"
         "var h=document.documentElement;h.style.background=L?'#f0f4f8':'#000';"
         "var b=document.body;b.style.transition='none';if(L)b.classList.add('light-mode');"
         "setTimeout(function(){b.style.transition=''},600)}catch(e){}})();</script>")
s = rep(s, "<body>\n", early + "\n") if s.count("<body>\n") == 1 else rep(s, "<body>", early)
# 6) b2 block before </body>
i = s.rfind('</body>')
if i < 0: print('no </body>'); sys.exit(2)
s = s[:i] + blk + '\n' + s[i:]
# 7) XO replay inside games doc
m = re.search(r'(<script type="application/json" id="ng-games-src">)(.*?)(</script>)', s, re.S)
if not m: print('games src missing'); sys.exit(2)
g = json.loads(m.group(2))
old = "st(s.w===null?`${GF(GT('g_100'),[who(s.t)])}`:res(s.w))},\n move(i){const s=this.s;if(s.w!==null||s.b[i]!==null)return;"
if g.count(old) != 1: print('xo anchor', g.count(old)); sys.exit(2)
new = ("st(s.w===null?`${GF(GT('g_100'),[who(s.t)])}`:res(s.w));\n"
       "  if(s.w!==null&&NET.mode==='local'){const b=document.createElement('button');b.className='btn big';b.id='xo-again';b.style.cssText='margin-top:18px;display:block;margin-left:auto;margin-right:auto';"
       "b.textContent=({uz:'Qayta o\\u02bbynash',ru:'\\u0418\\u0433\\u0440\\u0430\\u0442\\u044c \\u0441\\u043d\\u043e\\u0432\\u0430'})[LG]||'Play again';"
       "b.onclick=()=>{snd('nav');try{if(BOT.on){closeOv();BOT.me=1-BOT.me;botNames();BOT.done=false;BOT.plies=0;BOT.tok++}}catch(e){}run()};$('#stage').appendChild(b)}},\n move(i){const s=this.s;if(s.w!==null||s.b[i]!==null)return;")
g = g.replace(old, new)
js = json.dumps(g, ensure_ascii=False).replace('</', '<\\/')
s = s[:m.start(2)] + js + s[m.end(2):]
open(p, 'w', encoding='utf-8').write(s)
print('patched')
