"""Comparison only: modern algorithms kept separate from production code."""
import sys, json, ctypes as C, ctypes.util, random, time, statistics, platform, math
from pathlib import Path
import sympy
from sympy.external.ntheory import is_strong_bpsw_prp
from sympy.ntheory import primetest
root=Path(sys.argv[1]); sys.path.insert(0,str(root))
from src.prime_classification import is_prime_bounded, EXACT_LIMIT, _round, odd_prime_flags
from src.prime_proofs import RecursiveCertificate, verify_recursive_certificate, classify_prime_extended, segmented_prime_count
class MPZ(C.Structure):
    _fields_=[('alloc',C.c_int),('size',C.c_int),('limbs',C.c_void_p)]
g=C.CDLL(ctypes.util.find_library('gmp'))
init=g.__gmpz_init; init.argtypes=[C.POINTER(MPZ)];init.restype=None
clear=g.__gmpz_clear;clear.argtypes=[C.POINTER(MPZ)];clear.restype=None
setstr=g.__gmpz_set_str;setstr.argtypes=[C.POINTER(MPZ),C.c_char_p,C.c_int];setstr.restype=C.c_int
prob=g.__gmpz_probab_prime_p;prob.argtypes=[C.POINTER(MPZ),C.c_int];prob.restype=C.c_int

def gmp(n,reps=25):
    z=MPZ();init(C.byref(z))
    try:
        assert setstr(C.byref(z),str(n).encode(),10)==0
        return prob(C.byref(z),reps)
    finally:clear(C.byref(z))

def mr16(n):
    if n<4:return n in (2,3)
    if n%2==0:return False
    d=n-1;s=0
    while not d&1:d>>=1;s+=1
    rng=random.Random(1729) # reproducible base selection, not security-grade
    return all(_round(n,rng.randrange(2,n-1),d,s) for _ in range(16))

def jacobi(a,n):
    a%=n;r=1
    while a:
        while not a&1:
            a//=2
            if n%8 in (3,5):r=-r
        a,n=n,a
        if a%4==n%4==3:r=-r
        a%=n
    return r if n==1 else 0

def ss8(n):
    if n<4:return n in (2,3)
    if n%2==0:return False
    rng=random.Random(1729)
    for _ in range(8):
        a=rng.randrange(2,n-1);j=jacobi(a,n)
        if j==0 or pow(a,(n-1)//2,n)!=j%n:return False
    return True

def fermat(n):return n in (2,3) or n>3 and pow(2,n-1,n)==1

def cert(d):return RecursiveCertificate(int(d['n']),tuple((int(r['q']),r['exponent'],r['witness'],cert(r['child']) if r['child'] else None) for r in d['factors']))

def bench(f,n,loops=100,reps=5):
    result=f(n); ts=[]
    for _ in range(reps):
        t=time.perf_counter_ns()
        for i in range(loops):f(n)
        ts.append((time.perf_counter_ns()-t)/loops/1000)
    return {'result':result,'median_us':statistics.median(ts),'samples_us':ts,'loops':loops}
base=json.loads((root/'data/prime_proofs_benchmark.json').read_text())
old=json.loads((root/'data/prime_classification_benchmark.json').read_text())
methods={'Cycle17_bounded':is_prime_bounded,'SymPy_isprime':sympy.isprime,'BPSW':is_strong_bpsw_prp,'GMP25':gmp,'MR16_seeded':mr16,'SolovayStrassen8_seeded':ss8,'Fermat_base2':fermat}
rows=[]; inputs=[]
for row in old['standalone']:
    if row['decision']['status']=='prime' and row['exponent'] in [12,18,20,24]:inputs.append((int(row['n']),None))
for row in base['proofs']:
    if row['verified'] and len(row['n']) in [30,40]:inputs.append((int(row['n']),cert(row['certificate'])))
for row in base['structured_generation']:
    inputs.append((int(row['n']),cert(row['certificate'])))
for n,c in inputs:
    assert is_prime_bounded(n) if c is None else verify_recursive_certificate(c)
    result={k:bench(f,n,loops=50 if n.bit_length()>200 else 150) for k,f in methods.items() if k!='Cycle17_bounded' or n<EXACT_LIMIT}
    if c:result['Cycle17_verify_existing_certificate']=bench(lambda _:verify_recursive_certificate(c),n,loops=20)
    rows.append({'n':str(n),'digits':len(str(n)),'reference':'bounded theorem' if not c else 'verified recursive certificate','measurements':result})
    print('digits',len(str(n)),{k:round(v['median_us'],2) for k,v in result.items()},flush=True)
# Independently sieve contiguous range; validate all implemented screens (fixed seeded witnesses deliberately not proof).
limit=100000;flags=odd_prime_flags(limit)
range_results={}
for name,f in methods.items():
    t=time.perf_counter();fp=fn=0
    for n in range(2,limit+1):
        expected=n==2 or bool(n%2 and flags[n//2]);actual=bool(f(n))
        fp+=actual and not expected;fn+=expected and not actual
    range_results[name]={'seconds':time.perf_counter()-t,'false_positive':fp,'false_negative':fn}
    print(name,range_results[name],flush=True)
# Adversarial known composites, including actual theorem boundaries; no trusting another probable test.
composites=[(341,11),(561,3),(2047,23),(1373653,829),(25326001,2251),(3215031751,151),(341550071728321,10670053),(3825123056546413051,149491),(318665857834031151167461,399165290221),(3317044064679887385961981,1287836182261)]
challenges=[]
for n,p in composites:
    assert n%p==0 and 1<p<n
    v={k:f(n) for k,f in methods.items() if k!='Cycle17_bounded' or n<EXACT_LIMIT}
    challenges.append({'n':str(n),'factor':str(p),'results':v})
# Reopen all previously unresolved/general candidates and run actual proof again once; distinguish PRP pass.
proofs=[]
for r in base['sample_candidates']:
    n=int(r['n']);t=time.perf_counter();status,method,c=classify_prime_extended(n);elapsed=time.perf_counter()-t
    if status=='prime' and n>=EXACT_LIMIT: assert c and verify_recursive_certificate(c)
    proofs.append({'digits':r['digits'],'n':r['n'],'status':status,'seconds':elapsed,'GMP25':gmp(n),'SymPy':bool(sympy.isprime(n))})
# time generation of flags/count (not export); native Python vs NumPy vectorized odd marking.
import numpy as np
def numpy_count(limit):
    a=np.ones((limit+1)//2,dtype=np.bool_);a[0]=False
    for p in range(3,math.isqrt(limit)+1,2):
        if a[p//2]:a[p*p//2::p]=False
    return int(np.count_nonzero(a))+(limit>=2)
range_counts=[]
for limit in [10**7,10**8]:
    rr={}
    for name,f in [('Cycle17_full',lambda n:odd_prime_flags(n).count(1)+1),('Cycle17_segmented',lambda n:segmented_prime_count(2,n)),('NumPy_odd',numpy_count)]:
        ts=[];v=None
        for i in range(3):
            t=time.perf_counter();v=f(limit);ts.append(time.perf_counter()-t)
        assert v=={10**7:664579,10**8:5761455}[limit]
        rr[name]={'count':v,'median_seconds':statistics.median(ts),'samples_seconds':ts}
    range_counts.append({'limit':limit,'methods':rr});print('sieve',limit,rr,flush=True)
out={'python':sys.version,'platform':platform.platform(),'sympy':sympy.__version__,'gmp':C.c_char_p.in_dll(g,'__gmp_version').value.decode(),'notes':'Standalone microseconds per call, median of 5 repeated batches; GMP includes Python ctypes and conversion. Seeded random-base tests are reproducible experiments not proof or security RNG. Proof verification is not generation. Range screen timings include validation; sieve counts not exported. Above deterministic bound PRP passes are not proof.','standalone':rows,'screen_range_100000':range_results,'adversarial':challenges,'general_proof_retest':proofs,'range_counts':range_counts}
Path(__file__).with_name('modern_prime_benchmark.json').write_text(json.dumps(out,indent=2,default=lambda a:bool(a)))
