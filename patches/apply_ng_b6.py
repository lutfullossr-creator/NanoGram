#!/usr/bin/env python3
"""Idempotent, fail-soft: chess/draughts 15-fold repetition, battles + game stars kept offline.
Usage: apply_ng_b6.py index.html (exit 0 ok/already, 2 anchor missing -> file untouched)"""
import sys, re, json
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'ng_bt_b' in s:
    print('already patched'); sys.exit(0)
def rep(s, old, new):
    if s.count(old) != 1:
        print('ANCHOR MISSING/AMBIGUOUS:', old[:70], s.count(old)); sys.exit(2)
    return s.replace(old, new)
LS = "(function(k){try{return JSON.parse(localStorage.getItem(k)||'{}')||{}}catch(e){return {}}})"
# --- battles offline ---
s = rep(s, "var B={},V={},W={},sel={},att=false",
        "var B=" + LS + "('ng_bt_b'),V=" + LS + "('ng_bt_v'),W=" + LS + "('ng_bt_w'),sel={},att=false")
s = rep(s, "if(att||!window.fbDB) return; att=true;",
        "if(att||!window.fbDB) return; att=true; try{ if(Object.keys(B).length) draw(); }catch(e){}")
s = rep(s, "first=false; B=nb; draw();",
        "first=false; B=nb; try{ var _k=Object.keys(nb).sort(function(a,c){return (nb[c].time||0)-(nb[a].time||0)}).slice(0,10),_o={}; _k.forEach(function(i){_o[i]=nb[i]}); localStorage.setItem('ng_bt_b',JSON.stringify(_o)); }catch(e){} draw();")
s = rep(s, "ref('tx_bvotes').on('value',function(sn){ V=sn.val()||{}; draw(); },function(){});",
        "ref('tx_bvotes').on('value',function(sn){ V=sn.val()||{}; try{ var _j=JSON.stringify(V); if(_j.length<400000) localStorage.setItem('ng_bt_v',_j); }catch(e){} draw(); },function(){});")
s = rep(s, "ref('tx_bviews').on('value',function(sn){ W=sn.val()||{}; draw(); },function(){});",
        "ref('tx_bviews').on('value',function(sn){ W=sn.val()||{}; try{ var _j=JSON.stringify(W); if(_j.length<400000) localStorage.setItem('ng_bt_w',_j); }catch(e){} draw(); },function(){});")
# --- games doc ---
m = re.search(r'(<script type="application/json" id="ng-games-src">)(.*?)(</script>)', s, re.S)
if not m: print('games src missing'); sys.exit(2)
g = json.loads(m.group(2))
def grep(old, new, cnt=1):
    global g
    if g.count(old) != cnt:
        print('GAMES ANCHOR', old[:60], g.count(old)); sys.exit(2)
    g = g.replace(old, new)
grep("else if (g.pos[key] >= 3) {", "else if (g.pos[key] >= 15) {")
grep("N.hm>=100||this.insuf(N)||n>=3){this.done=true;this.end=2;this.why=n>=3?GT('g_85')", "N.hm>=100||this.insuf(N)||n>=15){this.done=true;this.end=2;this.why=n>=15?GT('g_85')")
grep('"g_85":"Uch marta takrorlandi"', '"g_85":"15 marta takrorlandi"')
grep('"g_85":"Threefold repetition"', '"g_85":"15-fold repetition"')
grep('"g_85":"Троекратное повторение"', '"g_85":"15-кратное повторение"')
grep("r_repeat:'Threefold repetition'", "r_repeat:'15-fold repetition'")
grep("r_repeat:'Троекратное повторение'", "r_repeat:'15-кратное повторение'")
grep("r_repeat:'Pozitsiya 3 marta takrorlandi'", "r_repeat:'Pozitsiya 15 marta takrorlandi'")
grep(" let S={};", " let S=(function(){try{return JSON.parse(localStorage.getItem('ng_gstar')||'{}')||{}}catch(e){return {}}})();")
grep("HOST.db().ref('tx_gstar').on('value',sn=>{S=(sn&&sn.val())||{};paintStars()},()=>{})",
     "HOST.db().ref('tx_gstar').on('value',sn=>{S=(sn&&sn.val())||{};try{localStorage.setItem('ng_gstar',JSON.stringify(S))}catch(e){}paintStars()},()=>{})")
js = json.dumps(g, ensure_ascii=False).replace('</', '<\\/')
s = s[:m.start(2)] + js + s[m.end(2):]
open(p, 'w', encoding='utf-8').write(s)
print('patched')
