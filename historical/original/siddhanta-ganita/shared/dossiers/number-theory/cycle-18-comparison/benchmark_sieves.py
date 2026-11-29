"""Comparison of ordinary sieve families on identical count-only workload."""
import sys,time,statistics,json,math
from pathlib import Path
sys.path.insert(0,sys.argv[1]);from src.prime_classification import odd_prime_flags
from src.prime_proofs import segmented_prime_count

def euler(n):
 a=bytearray(n+1);ps=[]
 for i in range(2,n+1):
  if not a[i]:ps.append(i)
  for p in ps:
   z=i*p
   if z>n:break
   a[z]=1
   if i%p==0:break
 return len(ps)

def atkin(n):
 a=bytearray(n+1);b=math.isqrt(n)
 for x in range(1,b+1):
  xx=x*x
  for y in range(1,b+1):
   yy=y*y;z=4*xx+yy
   if z<=n and z%12 in (1,5):a[z]^=1
   z=3*xx+yy
   if z<=n and z%12==7:a[z]^=1
   z=3*xx-yy
   if x>y and z<=n and z%12==11:a[z]^=1
 for p in range(5,b+1):
  if a[p]:a[p*p::p*p]=b'\0'*((n-p*p)//(p*p)+1)
 return a.count(1)+(n>=2)+(n>=3)

def sundaram(n):
 k=(n-1)//2;a=bytearray(b'\1')*(k+1);a[0]=0
 for i in range(1,(math.isqrt(n)-1)//2+1):
  z=2*i*(i+1);step=2*i+1
  if z<=k:a[z::step]=b'\0'*((k-z)//step+1)
 return a.count(1)+(n>=2)
# verify all small ranges, including the small edge of odd n.
for n in range(2,500):
 ref=odd_prime_flags(n).count(1)+1
 assert euler(n)==atkin(n)==sundaram(n)==ref,(n,euler(n),atkin(n),sundaram(n),ref)
p=Path(__file__).parent/'modern_prime_benchmark.json';j=json.loads(p.read_text());out={}
for name,f in [('Cycle17_full',lambda n:odd_prime_flags(n).count(1)+1),('Cycle17_segmented',lambda n:segmented_prime_count(2,n)),('Euler_linear',euler),('Atkin_simple',atkin),('Sundaram_sliced',sundaram)]:
 ts=[]
 for _ in range(3):
  t=time.perf_counter();c=f(1000000);ts.append(time.perf_counter()-t);assert c==78498
 out[name]={'count':c,'median_seconds':statistics.median(ts),'samples_seconds':ts};print(name,out[name])
j['sieve_family_1000000']=out;p.write_text(json.dumps(j,indent=2)+'\n')
