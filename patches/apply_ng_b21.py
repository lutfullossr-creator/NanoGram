#!/usr/bin/env python3
"""NG-B21 idempotent: never auto-translate user content (names, nicks, questions, answers, messages).
Usage: apply_ng_b21.py index.html"""
import sys, re
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'NG-B21' in s:
    print('already patched'); sys.exit(0)

# 1) tarjimon foydalanuvchi matni turgan joylarga umuman tegmaydi ("notranslate" belgisi kech qo'yilardi)
old = """var SKIP='script,style,textarea,input,[contenteditable],noscript,[translate="no"]';"""
if s.count(old) != 1:
    print('anchor missing: translator SKIP'); sys.exit(2)
USER = ('.chat-name,.chat-fullname,.chat-nick-small,.chat-win-name,.chat-preview,.ans-author,.q-author,.q-uname,.call-name,'
        '.profile-fullname,.profile-nick,.user-name2,.user-nick,.user-bio,.reel-username,.story-lbl,.sv-name,.vv-name,.rcd-nick,'
        '.icp-name,.im-notif-name,.gn-name,.username,.bt-name,.bt-title,.msg-file-name,.q-text,.q-body,.ans-text,.msg-bubble,'
        '.msg-reply-quote,.reel-caption,#cw-name,#call-name,#returning-name,#returning-nick,#lpm-nick,.ng-ptitle,[data-ng-name]')
s = s.replace(old, """var SKIP='script,style,textarea,input,[contenteditable],noscript,[translate="no"],""" + USER + """'; /* NG-B21 */""")

# 2) sinfi yo'q joylar: shablonning o'ziga translate="no"
a = '<div style="font-size:13px;color:var(--text);line-height:1.4">${preview}</div>'
if s.count(a) == 1:
    s = s.replace(a, a.replace('<div ', '<div translate="no" '))
TPL = re.compile(r'<(div|span|strong|b)(\s[^<>\\]*)?>(\$\{escHtml\((?:u|g|au|user|q|a)\.(?:nick|name|text)\b)')
def mark(m):
    attrs = m.group(2) or ''
    if 'translate=' in attrs:
        return m.group(0)
    return '<%s translate="no"%s>%s' % (m.group(1), attrs, m.group(3))
# JSON ichidagi o'yin kodlariga tegilmaydi
parts = re.split(r'(<script type="application/json"[^>]*>.*?</script>)', s, flags=re.S)
n = 0
for i in range(0, len(parts), 2):
    parts[i], k = TPL.subn(mark, parts[i]); n += k
open(p, 'w', encoding='utf-8').write(''.join(parts))
print('patched (%d templates)' % n)
