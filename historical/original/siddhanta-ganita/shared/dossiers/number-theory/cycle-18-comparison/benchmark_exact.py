import sys,ctypes as C,subprocess,statistics,time,json
from pathlib import Path
p=Path(__file__).resolve().parent
sys.path.insert(0,sys.argv[1]);from src.prime_classification import is_prime_bounded,odd_prime_flags,EXACT_LIMIT
subprocess.run(['gcc','-O3','-shared','-fPIC',str(p/'exact_gmp.c'),'-lgmp','-o',str(p/'exact_gmp.so')],check=True)
g=C.CDLL(str(p/'exact_gmp.so'));f=g.exact_gmp;f.argtypes=[C.c_char_p];f.restype=C.c_int
j=json.loads((p/'modern_prime_benchmark.json').read_text());flags=odd_prime_flags(100000);t=time.perf_counter();errors=0
for n in range(2,100001):errors+=f(str(n).encode())!=int(n==2 or bool(n%2 and flags[n//2]))
j['exact_GMP_range_100000']={'seconds':time.perf_counter()-t,'errors':errors};assert not errors
for r in j['standalone']:
 n=int(r['n'])
 if n>=EXACT_LIMIT:continue
 assert f(str(n).encode())==1
 ts=[]
 for _ in range(5):
  t=time.perf_counter_ns()
  for _ in range(300):f(str(n).encode())
  ts.append((time.perf_counter_ns()-t)/300/1000)
 r['measurements']['GMP_exact_bounded']={'result':1,'median_us':statistics.median(ts),'samples_us':ts,'loops':300}
 print(r['digits'],statistics.median(ts))
for r in j['adversarial']:
 n=int(r['n']);a=f(str(n).encode());assert a==(0 if n<EXACT_LIMIT else -1);r['results']['GMP_exact_bounded']=a
j['notes']+=' Exact GMP comparison uses same finite bounds and bases, including string conversion, parsing and allocation; C compiled with gcc -O3. -1 means unsupported.'
(p/'modern_prime_benchmark.json').write_text(json.dumps(j,indent=2)+'\n')
