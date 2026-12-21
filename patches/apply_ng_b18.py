#!/usr/bin/env python3
"""NG-B18 idempotent, fail-soft: no Google Translate for ru/en (app dictionary only), translated day labels and
'ago' text, code viewer: local file cache + Run queued while loading, nicer file buttons.
Usage: apply_ng_b18.py index.html (exit 0 ok/already, 2 anchor missing -> file untouched)"""
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'id="ng-b18"' in s:
    print('already patched'); sys.exit(0)
def rep(s, old, new, n=1):
    c = s.count(old)
    if c != n:
        print('ANCHOR MISSING/AMBIGUOUS (%d != %d):' % (c, n), old[:80].replace('\n', ' ')); sys.exit(2)
    return s.replace(old, new)

# 1) ru/en: only the app's own dictionaries (Google was re-translating translated text -> mixed languages)
s = rep(s, "var gt=target||((code==='ru'||code==='en')?code:null);\n  if(!gt) return;",
           "var gt=target||null;\n  if(!gt){ clearCk(); return; }")
# 2) day labels / dates / 'ago'
s = rep(s, "if(same(d,n)) lab='Bugun'; else if(same(d,y)) lab='Kecha';",
           "if(same(d,n)) lab=(window.ngL?ngL('Bugun','Today','Сегодня'):'Bugun'); else if(same(d,y)) lab=(window.ngL?ngL('Kecha','Yesterday','Вчера'):'Kecha');")
s = rep(s, "toLocaleDateString('uz-UZ',{day:'numeric',month:'long'",
           "toLocaleDateString(({ru:'ru-RU',en:'en-US'})[typeof currentLang!=='undefined'?currentLang:'uz']||'uz-UZ',{day:'numeric',month:'long'", 2)
s = rep(s, "return 'Bugun'; var y=new Date(n-864e5); if(d.toDateString()===y.toDateString()) return 'Kecha';",
           "return (window.ngL?ngL('Bugun','Today','Сегодня'):'Bugun'); var y=new Date(n-864e5); if(d.toDateString()===y.toDateString()) return (window.ngL?ngL('Kecha','Yesterday','Вчера'):'Kecha');")
s = rep(s, "ago+' oldin'", "ago", 2)
s = rep(s, "timeAgo(_onSt.last)+' oldin'; }", "timeAgo(_onSt.last); }")
s = rep(s, "ago + ' oldin</span>'", "ago + '</span>'")
# 2b) leftover dictionary gaps (Google no longer fills them)
s = rep(s, 'var RAW={', 'var RAW={"Reyting": ["Rating", "Рейтинг"], "Game": ["Games", "Игры"], ')
# 3) code viewer
s = rep(s, "var tx=await(await fetch(url)).text();", "var tx=await window._ngFTxt(url);")
s = rep(s, "S.g.textContent='';\n    try{if(TXC[url]!=null)",
           "S.g.textContent='';S.ld=1;S.pr=0;S.rn.style.display=/^(html?|m?js)$/.test(S.ext)?'':'none';\n    try{if(TXC[url]!=null)")
s = rep(s, "    if(S.tk!==tk)return;\n    var pv=/^(html?|svg|md|markdown|csv)$/.test(S.ext);",
           "    if(S.tk!==tk)return;S.ld=0;\n    var pv=/^(html?|svg|md|markdown|csv)$/.test(S.ext);")
s = rep(s, r"log('i','Katta fayl: avtomatik tekshiruv o\u02BBchirilgan');S.lw=0;liveOn()}",
           r"log('i','Katta fayl: avtomatik tekshiruv o\u02BBchirilgan');S.lw=0;liveOn();if(S.pr){S.pr=0;S.rn.onclick()}}")
s = rep(s, "S.rn.onclick=function(){/*NG-B10*/", "S.rn.onclick=function(){if(S.ld){S.pr=1;S.st.textContent='\u23F3';return}/*NG-B10*/")
s = rep(s, "var m=mk(rec,url); var k2=arr.indexOf(local);", "var m=mk(rec,url); try{ window._ngFPut&&_ngFPut(url,blob); }catch(e){} var k2=arr.indexOf(local);")
# 4) file bubble buttons: icons
DL = '<svg class="ngf-i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12"/><path d="M7 11l5 5 5-5"/><path d="M5 20h14"/></svg>'
PL = '<svg class="ngf-i" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.2v13.6a1 1 0 0 0 1.5.86l11-6.8a1 1 0 0 0 0-1.72l-11-6.8A1 1 0 0 0 8 5.2z"/></svg>'
s = rep(s, "\u2B07 ${window.ngL?ngL('Yuklab olish','Download','Скачать'):'Yuklab olish'}", DL + "${window.ngL?ngL('Yuklab olish','Download','Скачать'):'Yuklab olish'}", 2)
s = rep(s, "\u25B6 ${window.ngL?ngL('Ochish','Open','Открыть'):'Ochish'}", PL + "${window.ngL?ngL('Ochish','Open','Открыть'):'Ochish'}")
blk = open(os.path.join(here, 'ng-b18.html'), encoding='utf-8').read()
i = s.rfind('</body>')
if i < 0: print('no </body>'); sys.exit(2)
open(p, 'w', encoding='utf-8').write(s[:i] + blk + '\n' + s[i:])
print('patched')
