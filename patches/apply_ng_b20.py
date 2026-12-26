#!/usr/bin/env python3
"""NG-B20 idempotent: save answers one by one. Usage: apply_ng_b20.py index.html"""
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'id="ng-b20"' in s:
    print('already patched'); sys.exit(0)
old = "window.fbDB.ref('tx_answers/'+qid).set(answers||null).catch(()=>{});"
if s.count(old) != 1:
    print('anchor missing: fbSaveAnswers'); sys.exit(2)
s = s.replace(old, "if(window._ngSaveAns){ window._ngSaveAns(qid,answers); return; } /* NG-B20 */\n  " + old)
i = s.rfind('</body>')
if i < 0: print('no </body>'); sys.exit(2)
blk = open(os.path.join(here, 'ng-b20.html'), encoding='utf-8').read()
open(p, 'w', encoding='utf-8').write(s[:i] + blk + '\n' + s[i:])
print('patched')
