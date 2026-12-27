#!/usr/bin/env python3
"""NG-B23: obuna serverga saqlanadi, javoblar jonli yangilanadi, guruhni o'chirishda xabarlar ham o'chadi."""
import sys, os
path = sys.argv[1]
s = open(path, encoding='utf-8').read()
if 'id="ng-b23"' in s:
    print('NG-B23: allaqachon qo\'llangan'); sys.exit(0)

# guruh o'chirilganda avval xabarlar, keyin guruh (qoida egani guruh yozuvidan taniydi)
old = """    window.fbDB.ref('tx_groups/'+gid).remove();
    window.fbDB.ref('tx_gmsgs/'+gid).remove();"""
new = """    const _rmG=()=>window.fbDB.ref('tx_groups/'+gid).remove().catch(()=>{}); /* NG-B23 */
    window.fbDB.ref('tx_gmsgs/'+gid).remove().then(_rmG,_rmG);"""
if s.count(old) != 1:
    print('NG-B23: deleteGroup topilmadi (%d)' % s.count(old)); sys.exit(2)
s = s.replace(old, new)

block = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ng-b23.html'), encoding='utf-8').read()
i = s.rfind('</body>')
if i < 0:
    print('NG-B23: </body> topilmadi'); sys.exit(2)
s = s[:i] + block + s[i:]
open(path, 'w', encoding='utf-8').write(s)
print('NG-B23: qo\'llandi')
