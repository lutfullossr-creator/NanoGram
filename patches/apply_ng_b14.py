#!/usr/bin/env python3
"""O'yinlar oynasi navigatsiya ostigacha. Idempotent, fail-soft."""
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'id="ng-b14"' in s:
    print('already patched'); sys.exit(0)
blk = open(os.path.join(here, 'ng-b14.html'), encoding='utf-8').read()
i = s.rfind('</body>')
if i < 0: print('no </body>'); sys.exit(2)
open(p, 'w', encoding='utf-8').write(s[:i] + blk + '\n' + s[i:])
print('patched')
