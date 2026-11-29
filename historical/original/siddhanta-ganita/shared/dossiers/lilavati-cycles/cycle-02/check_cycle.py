"""Independent exact validation of this proposal against visible baseline."""
from fractions import Fraction as F
from pathlib import Path
import sys
# Pass path to extracted baseline repository; no assumption of latest release.
sys.path.insert(0,sys.argv[1])
from src.lilavati_procedures import reverse_operations, lamp_shadow
from src.kuttaka import kuttaka
from two_shadow import two_shadow_height
assert F(14)*F(3,2)*3==63  # arithmetic after textual zero-context restoration only
ops=[('multiply',3),('self_share',F(3,4)),('divide',7),('self_share',F(-1,3)),('square',None),('subtract',52),('root',None),('add',8),('divide',10)]
assert reverse_operations(2,ops)==28
assert two_shadow_height(12,8,12,52)==(156,(104,156),(96,144))
count=0
for g in range(1,5):
 for extra in range(1,11):
  H=g+extra
  for b in range(1,11):
   for move in range(1,5):
    s1,s2=lamp_shadow(g,H,b),lamp_shadow(g,H,b+move)
    t=move+s2-s1
    assert two_shadow_height(g,s1,s2,t)==(H,(b+s1,b+move+s2),(b,b+move))
    count+=1
print('two-shadow exact configurations:',count)
r=kuttaka(221,195,65);assert (r.multiplier,r.quotient)==(5,6)
count=0
for a in range(1,26):
 for b in range(1,26):
  for c in range(-10,11):
   possible=[x for x in range(b) if (a*x+c)%b==0]
   try:r=kuttaka(a,b,c)
   except ValueError:assert not possible
   else:assert possible and r.multiplier==possible[0] and a*r.multiplier+c==b*r.quotient
   count+=1
print('kuttaka exact configurations:',count)
for params in [(12,8,8,52),(12,8,12,4),(0,8,12,52)]:
 try:two_shadow_height(*params)
 except ValueError:pass
 else:raise AssertionError('invalid geometry accepted')
print('original examples and three boundary checks passed')
