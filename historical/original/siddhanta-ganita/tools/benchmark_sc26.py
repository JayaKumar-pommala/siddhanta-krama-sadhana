"""SC26 matched batch query benchmark. External exact labels before timing, passed-only check after."""
import json,random,time,statistics as S,hashlib,sys,platform
from pathlib import Path
from src.siddhanta_cakra.gati import Gati
from src.siddhanta_cakra.bahu import Bahu,MODES
from src.prime_classification import is_prime_bounded
D=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra';dest=D/'cycle-26';r=random.Random(260071);g=Gati();f=Bahu();out={'seed':260071,'platform':platform.platform(),'python':sys.version,'results':{}}
def save():(dest/'benchmark.json').write_text(json.dumps(out,indent=2))
def run(name,ns,labels=None):
 buf=g.pack(ns);labels=bytes(x==1 for x in g.run_buffer(buf,'mr')) if labels is None else bytes(labels)
 modes=['scalar','group','gmp','mr'];times={k:[] for k in modes};answers={};loops=max(1,min(20,30000//len(ns)))
 def call(k):return g.run_buffer(buf,k) if k in ('gmp','mr') else f.run_buffer(buf,k)
 for turn in range(5):
  for k in (modes if turn%2==0 else modes[::-1]):
   t=time.perf_counter()
   for _ in range(loops):v=call(k)
   times[k].append((time.perf_counter()-t)/loops);answers[k]=v
 passed={i for v in answers.values() for i,x in enumerate(v) if x in (1,2)};t=time.perf_counter();check={n:is_prime_bounded(n) for n in {ns[i] for i in passed}};val=time.perf_counter()-t
 rows={k:{'seconds':S.median(times[k]),'runs':times[k],'passes':v.count(1)+v.count(2),'exact':v.count(1),'false_positive':sum(not check[ns[i]] for i,x in enumerate(v) if x in (1,2)),'false_negative':sum(y and x not in (1,2) for x,y in zip(v,labels)),'status_diff_scalar':sum(x!=y for x,y in zip(v,answers['scalar'])) if k in MODES else None} for k,v in answers.items()}
 out['results'][name]={'count':len(ns),'known_primes':sum(labels),'sha256_native_u64':hashlib.sha256(buf.tobytes()).hexdigest(),'validation_seconds':val,'independently_checked_pass_occurrences':len(passed),'distinct_passes_validated':len(check),'profiles':rows};save();print(name,len(ns),sum(labels),[(k,round(v['seconds']*1000,3),v['false_positive'],v['false_negative'],v['status_diff_scalar']) for k,v in rows.items()],flush=True)
ns=[r.getrandbits(64) for _ in range(1000000)];run('fresh_random_u64',ns)
run('fresh_odd_u64',[r.getrandbits(64)|1 for _ in range(1000000)])
run('dense_small',list(range(2,1000002)))
run('large_consecutive',list(range(10**18+1,10**18+1000001)))
run('large_stride_840',[10**18+1+840*i for i in range(200000)])
run('large_stride_210',[10**18+1+210*i for i in range(200000)])
start=37*((10**18)//37);run('all_composite_stride',[start+37*i for i in range(200000)],[0]*200000)
pool=ns[:512];run('repeated_shuffled',[r.choice(pool) for _ in range(200000)])
run('adjacent_repeats',[x for x in ns[:20000] for _ in range(10)])
old=json.loads((D/'cycle-19/final_benchmark.json').read_text());old18=json.loads((D/'cycle-18/benchmark.json').read_text())
for name in ('mixed_64bit','adversarial','fresh_carmichael'):
 rows=old['results'][name].get('inputs') or old18['results'][name]['inputs'];rows=[x for x in rows if 0<=int(x['n'])<2**64];run(name,[int(x['n']) for x in rows],[x['prime'] for x in rows])
p=1000003;start=p*1000000000000;run('large_common_factor',[start+p*i for i in range(200000)],[0]*200000)
g.close();f.close();save()
