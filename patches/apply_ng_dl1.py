import sys
import os
# Foydalanish: python3 patches/apply_ng_dl1.py [index.html]
# Drive'dan kelgan yangi index.html ga yuklash/video/menyu tuzatishlarini qo'shadi (takroran ishlatsa ham xavfsiz).
HERE = os.path.dirname(os.path.abspath(__file__))
P = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'index.html')
BLOCK = os.path.join(HERE, 'ng-dl1.html')
s = open(P, encoding='utf-8').read()
orig_len = len(s)
if 'id="ng-dl-1"' in s:
    print('allaqachon qo\'llangan'); sys.exit(0)


def rep(old, new, name):
    global s
    n = s.count(old)
    if n != 1:
        print('XATO: %s -> %d marta topildi (fayl o\'zgarmadi)' % (name, n)); sys.exit(2)
    s = s.replace(old, new, 1)


# 1) "Orqaga" qatlamlari ro'yxatiga: 3 nuqta menyusi va video ko'rgich
rep("""  ['#chat-window.open',shown,function(){fn('closeChatWindow')}]
 ];""",
"""  ['#chat-window.open',shown,function(){fn('closeChatWindow')}],
  ['#cm-menu',shown,function(e){e.classList.remove('in');setTimeout(function(){try{e.remove()}catch(x){}},120)}],
  ['#msg-ctx-menu',shown,function(){fn('removeCtxMenu')}],
  ['#ng-vv.open',shown,function(){fn('ngCloseVideo')}]
 ];""", 'back layers')

# 2) Chatdagi video xabar: kichik <video controls> o'rniga rasm+play, bosilsa to'liq ekran ko'rgich
rep("""    return fwdLabel+`<div class="msg-media"><video class="msg-video" controls src="${m.mediaData}"></video></div>`;""",
"""    if(window.ngVideoBubble) return fwdLabel+window.ngVideoBubble(m);
    return fwdLabel+`<div class="msg-media"><video class="msg-video" controls src="${m.mediaData}"></video></div>`;""", 'video bubble')

# 3) Fayl yuklash: ilova ichida (logo + progress + bildirishnoma)
rep("""function downloadFile(dataUrl, fileName){
  const a=document.createElement('a');""",
"""function downloadFile(dataUrl, fileName){
  if(window.ngDownload){ try{ return window.ngDownload(dataUrl, fileName); }catch(e){} }
  const a=document.createElement('a');""", 'downloadFile')

# 4) Reels yuklash
rep("""  if(r.mediaUrl){
    const a = document.createElement('a');
    a.href = r.mediaUrl; a.download = 'reel_'+r.id+'.mp4';""",
"""  if(r.mediaUrl && window.ngDownload){
    window.ngDownload(r.mediaUrl, 'reel_'+r.id+'.mp4', 'video/mp4');
    return;
  }
  if(r.mediaUrl){
    const a = document.createElement('a');
    a.href = r.mediaUrl; a.download = 'reel_'+r.id+'.mp4';""", 'reel download')

# 5) Cloudinary'ga yuborish: haqiqiy progress + karta + bildirishnoma
rep("""async function uploadToStorage(dataUrlOrBlob, msgId, mediaType){
  try{""",
"""async function uploadToStorage(dataUrlOrBlob, msgId, mediaType){
  let _up=null;
  try{""", 'upload head')
rep("""    const resp = await fetch(url, {method:'POST', body:formData});
    if(!resp.ok){
      let why=''; try{ why=(await resp.json()).error.message; }catch(_){}
      throw new Error('Cloudinary '+resp.status+(why?': '+why:''));
    }
    const data = await resp.json();
    return data.secure_url;
  } catch(e){
    console.error('uploadToStorage:',e);""",
"""    const _lbl = realType==='image'?'Rasm':realType==='video'?'Video':realType==='voice'?'Ovozli xabar':realType==='audio'?'Musiqa':'Fayl';
    try{ if(window.ngUpStart) _up = window.ngUpStart(_lbl, blob.size); }catch(_){}
    let data;
    if(window._ngXhrPost){
      data = await window._ngXhrPost(url, formData, function(p){
        try{ if(_up) _up.p(p); }catch(_){}
        try{ setUploadProgress(50+p/2); }catch(_){}
      }, _up);
    } else {
      const resp = await fetch(url, {method:'POST', body:formData});
      if(!resp.ok){
        let why=''; try{ why=(await resp.json()).error.message; }catch(_){}
        throw new Error('Cloudinary '+resp.status+(why?': '+why:''));
      }
      data = await resp.json();
    }
    try{ if(_up) _up.done(); }catch(_){}
    return data.secure_url;
  } catch(e){
    try{ if(_up) _up.fail(e&&e.message); }catch(_){}
    console.error('uploadToStorage:',e);""", 'upload xhr')

# 6) Yangi blok (CSS + JS) — </body> dan oldin
blk = open(BLOCK, encoding='utf-8').read()
i = s.rfind('</body>')
if i < 0:
    print('XATO: </body> yoq'); sys.exit(2)
s = s[:i] + blk + '\n' + s[i:]

open(P, 'w', encoding='utf-8').write(s)
print('OK', orig_len, '->', len(s))
