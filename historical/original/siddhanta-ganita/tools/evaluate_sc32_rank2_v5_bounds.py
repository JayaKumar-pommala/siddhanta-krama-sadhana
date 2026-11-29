"""Reference-only evaluation of published stronger bounds on V5 holdout.
No bound is used by native SC queries; 50-digit numerical evaluation.
"""
from pathlib import Path
import json,mpmath as mp,statistics
mp.mp.dps=50
p=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra/cycle-32/rank2-v5'
d=json.loads((p/'holdout.json').read_text());rows=[]
for group,v in d['results'].items():
 for n,prime,st in zip(v['indices'],v['primes'],v['modes']['V5_tight']['queries']):
  if n<3:continue
  L=mp.log(n);l=mp.log(L);h=L+l-1+(l-2)/L
  du=n*h;dl=n*(h-mp.mpf('0.1')/L)
  axl=n*(h-(l*l-6*l+mp.mpf('11.25'))/(2*L*L))
  axu=n*(h-(l*l-6*l+mp.mpf('10.667'))/(2*L*L)) if n>=46254381 else n*(h-(l*l-6*l)/(2*L*L)) if n>=3468 else None
  r={'group':group,'n':n,'prime':prime,'v5_initial_x':st['initial_x'],'v5_error':abs(st['initial_x']-prime),'dusart_lower':int(mp.floor(dl)),'dusart_upper':int(mp.ceil(du)) if n>=688383 else None,'axler_lower':int(mp.floor(axl)),'axler_upper':int(mp.ceil(axu)) if axu is not None else None}
  if n>=688383:assert dl<=prime<=du
  assert axl<prime
  if axu is not None:assert prime<axu
  for b in ('dusart','axler'):
   if r[b+'_upper'] is not None:r[b+'_width']=r[b+'_upper']-r[b+'_lower'];r[b+'_mid_error']=abs((r[b+'_upper']+r[b+'_lower'])//2-prime)
  rows.append(r)
(p/'bounds_reference.json').write_text(json.dumps({'precision_digits':50,'rows':rows},indent=2))
for group in d['results']:
 q=[r for r in rows if r['group']==group and r['dusart_upper'] is not None and r['axler_upper'] is not None]
 if q:print(group,len(q),{k:statistics.median(r[k] for r in q) for k in ('dusart_width','axler_width','dusart_mid_error','axler_mid_error','v5_error')})
