"""Generate only immutable coprimality coordinates, never prime-index answers."""
from math import gcd
from pathlib import Path
out=['/* Generated coprimality coordinate tables (not prime counts). */']
for W in (30,210,2310,30030):
 a=[0];v=[]
 for i in range(1,max(W,2048)+1):
  ok=gcd(i,W)==1;a.append(a[-1]+ok)
  if ok and i<=2048:v.append(i)
 def emit(name,ls,typ="uint16_t"):
  out.append(f'static const {typ} {name}[]={{')
  for j in range(0,len(ls),24):out.append(','.join(map(str,ls[j:j+24]))+',')
  out.append('};')
 emit(f'prefix11_{W}',a);emit(f'coords11_{W}',v);emit(f'inv11_{W}',[0 if x==1 else (2**32-1)//x for x in v],"uint32_t")
 out.append(f'#define PHI11_{W} {a[W]}')
Path(__file__).resolve().parents[1].joinpath('native/derived/sc32_rank2_v11_wheels.inc').write_text('\n'.join(out)+'\n')
