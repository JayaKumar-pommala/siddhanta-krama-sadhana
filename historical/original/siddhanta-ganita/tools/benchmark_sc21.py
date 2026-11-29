"""Disjoint training and held-out datasets. Exact labels before timing; independent validation of passed inputs after timing."""
import time,statistics as S,random,json,hashlib,platform,sys
from pathlib import Path
from src.siddhanta_cakra.gati import Gati,MODES
from src.siddhanta_cakra.micro import Micro
from src.prime_classification import is_prime_bounded
D=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra';dest=D/'cycle-21';dest.mkdir(exist_ok=True)
r=random.Random(21021);g=Gati();m=Micro();out={'seed':21021,'platform':platform.platform(),'python':sys.version,'results':{}}
def save():(dest/'benchmark.json').write_text(json.dumps(out,indent=2))
def runmode(buf,k):return m.run_buffer(buf,'direction_odd') if k=='sc20' else g.run_buffer(buf,k)
def measure(buf,k,loops=1):
 t=time.perf_counter()
 for _ in range(loops):v=runmode(buf,k)
 return (time.perf_counter()-t)/loops,v
train=[r.getrandbits(64)|1 for _ in range(200000)];b=g.pack(train);buckets,p,t=g.probe(b);policy=[0]*32;stats={}
for j in range(32):
 inds=[i for i,x in enumerate(buckets) if x==j];ns=g.pack(train[i] for i in inds)
 if len(ns)<100:continue
 a=[];c=[]
 for turn in range(5):
  for k in (('power','trace') if turn%2==0 else ('trace','power')):
   tm,_=measure(ns,k,3);(a if k=='power' else c).append(tm)
 policy[j]=int(S.median(c)<.9*S.median(a) and sum(x<y for x,y in zip(c,a))>=4)
 stats[j]={'count':len(ns),'power_passes':sum(p[i] for i in inds),'trace_passes':sum(t[i] for i in inds),'power_seconds':S.median(a),'trace_seconds':S.median(c),'trace_first':bool(policy[j])}
g.set_policy(policy);out['training']={'count':len(train),'eligible':sum(x!=255 for x in buckets),'policy':policy,'buckets':stats};save();print('TRAIN',out['training'],flush=True)
def run(name,ns,labels=None,modes=None,rounds=5):
 modes=modes or ['sc20','power','trace','adaptive','extra_power','extra_trace','extra_adaptive','ui_power','mont_power','extra_ui_power','extra_mont_power','gmp','mr']
 buf=g.pack(ns);labels=bytes(x==1 for x in g.run_buffer(buf,'mr')) if labels is None else bytes(labels)
 timings={k:[] for k in modes};answers={};loops=max(1,min(30,100000//len(ns)))
 for turn in range(rounds):
  for k in (modes if turn%2==0 else modes[::-1]):
   tm,ans=measure(buf,k,loops);timings[k].append(tm);answers[k]=ans
 passed={i for ans in answers.values() for i,x in enumerate(ans) if x in (1,2)}
 t0=time.perf_counter();checked={i:is_prime_bounded(ns[i]) for i in passed};vt=time.perf_counter()-t0
 rows={k:{'seconds':S.median(timings[k]),'runs':timings[k],'passes':v.count(1)+v.count(2),'exact':v.count(1),'false_positive':sum(not checked[i] for i,x in enumerate(v) if x in (1,2)),'false_negative':sum(y and x not in (1,2) for x,y in zip(v,labels)),'status_diff_sc20':sum(x!=y for x,y in zip(v,answers['sc20']))} for k,v in answers.items()}
 out['results'][name]={'count':len(ns),'known_primes':sum(labels),'sha256_native_u64':hashlib.sha256(buf.tobytes()).hexdigest(),'validation_seconds':vt,'independently_checked_passes':len(passed),'profiles':rows};save();print(name,len(ns),sum(labels),[(k,round(v['seconds']*1000,3),v['false_positive'],v['false_negative']) for k,v in rows.items()],flush=True)
run('development',train,rounds=3)
sel=['sc20','power','trace','adaptive','extra_power','extra_adaptive','ui_power','mont_power','extra_ui_power','extra_mont_power','gmp','mr']
run('fresh_random_u64',[r.getrandbits(64) for _ in range(1000000)],modes=sel)
odd=[r.getrandbits(64)|1 for _ in range(1000000)];run('fresh_odd_u64',odd,modes=sel)
run('prime_only',[n for n in odd if is_prime_bounded(n)][:10000],modes=sel)
run('dense_1m',list(range(2,1000001)),modes=['sc20','power','extra_power','adaptive','gmp','mr'],rounds=3)
old=json.loads((D/'cycle-19/final_benchmark.json').read_text());old18=json.loads((D/'cycle-18/benchmark.json').read_text())
for name in ('mixed_64bit','adversarial','fresh_carmichael'):
 rows=old['results'][name].get('inputs') or old18['results'][name]['inputs'];rows=[x for x in rows if 0<=int(x['n'])<2**64];run(name,[int(x['n']) for x in rows],[x['prime'] for x in rows],rounds=5)
ps=[];x=2**32-5
while len(ps)<4000:
 if is_prime_bounded(x):ps.append(x)
 x-=2
run('close_semiprimes',[ps[i]*ps[-i-1] for i in range(2000)],[0]*2000,rounds=5)
setup=[]
for _ in range(5):
 t0=time.perf_counter();z=Gati();setup.append(time.perf_counter()-t0);z.close()
out['setup_seconds']=S.median(setup);out['extra_chart_bytes']=1517+2021+190747//8+1;save();g.close();m.close()
