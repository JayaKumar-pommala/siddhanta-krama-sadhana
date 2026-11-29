"""Identical raw buffers, exact labels before timing, pass-only verification afterwards."""
import json,random,time,statistics,hashlib,sys,platform
from pathlib import Path
from src.siddhanta_cakra.micro import Micro,MODES
from src.siddhanta_cakra.maha import Maha
from src.prime_classification import is_prime_bounded
D=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra';dest=D/'cycle-20';dest.mkdir(exist_ok=True)
old=json.loads((D/'cycle-19/final_benchmark.json').read_text());old18=json.loads((D/'cycle-18/benchmark.json').read_text())
t=time.perf_counter();m=Micro(layout=None);setup=time.perf_counter()-t;a=Maha();r=random.Random(20020)
out={'seed':20020,'platform':platform.platform(),'python':sys.version,'setup_seconds_all_layouts':setup,'results':{}}
def save():(dest/'benchmark.json').write_text(json.dumps(out,indent=2))
profiles=list(MODES)
contexts={};cold={}
for layout in range(8):
 times=[]
 for _ in range(5):
  t=time.perf_counter();z=Micro(layout=layout);times.append(time.perf_counter()-t);z.close()
 contexts[layout]=Micro(layout=layout);cold[str(layout)]={'seconds':statistics.median(times),'runs':times,'table_bytes':contexts[layout].table_bytes}
out['selected_setup']=cold;out['all_layout_table_bytes']=m.table_bytes

def run(name,ns,labels=None,modes=None,rounds=5,decimal=False):
 modes=modes or profiles;t=time.perf_counter();buf=m.pack(ns);packing=time.perf_counter()-t
 if labels is None:labels=m.run_buffer(buf,'mr_raw')
 labels=bytes(x==1 for x in labels);times={k:[] for k in modes};answers={};loops=max(1,min(20,100000//len(ns)))
 if decimal:
  t=time.perf_counter();enc=a.encode(ns);decimal_pack=time.perf_counter()-t;times['sc19_decimal']=[]
 for i in range(rounds):
  for k in (modes if i%2==0 else modes[::-1]):
   t=time.perf_counter()
   engine=contexts[MODES[k]%10] if MODES[k]<90 else m
   for _ in range(loops):answers[k]=engine.run_buffer(buf,k)
   times[k].append((time.perf_counter()-t)/loops)
  if decimal:
   t=time.perf_counter()
   for _ in range(loops):answers['sc19_decimal']=a.run_encoded(enc,'split_wheel')
   times['sc19_decimal'].append((time.perf_counter()-t)/loops)
 passed={i for v in answers.values() for i,x in enumerate(v) if x in (1,2)};t=time.perf_counter();validated={i:is_prime_bounded(ns[i]) for i in passed};validation=time.perf_counter()-t
 ref=answers['sc19_raw'];rows={k:{'seconds':statistics.median(times[k]),'runs':times[k],'passes':v.count(1)+v.count(2),'exact':v.count(1),'false_positive':sum(not validated[i] for i,x in enumerate(v) if x in (1,2)),'false_negative':sum(y and x not in (1,2) for x,y in zip(v,labels)),'status_differences_from_sc19':sum(x!=y for x,y in zip(v,ref))} for k,v in answers.items()}
 out['results'][name]={'count':len(ns),'known_primes':sum(labels),'packed_seconds':packing,'raw_bytes':len(buf)*8,'decimal_encoding_seconds':decimal_pack if decimal else None,'pass_only_validation_seconds':validation,'independent_passes_checked':len(passed),'sha256_native_u64':hashlib.sha256(buf.tobytes()).hexdigest(),'profiles':rows};save();print(name,len(ns),sum(labels),[(k,round(v['seconds']*1000,3),v['false_positive'],v['false_negative']) for k,v in rows.items()],flush=True)
run('development_100k',[r.getrandbits(64) for _ in range(100000)],rounds=3)
sel=['sc19_raw','direction_full','direction_bitmap','direction_odd','direction_nested','direction_wide','direction_fused','reverse_full','gmp_raw','mr_raw']
run('fresh_random_u64',[r.getrandbits(64) for _ in range(1000000)],modes=sel,decimal=True)
run('fresh_random_odd_u64',[r.getrandbits(64)|1 for _ in range(1000000)],modes=sel,decimal=True)
run('dense_1m',list(range(2,1000001)),modes=sel,decimal=True)
for name in ('mixed_64bit','adversarial','fresh_carmichael'):
 rows=old['results'][name].get('inputs') or old18['results'][name]['inputs'];rows=[x for x in rows if 0<=int(x['n'])<2**64]
 ns=[int(x['n']) for x in rows];labels=[x['prime'] for x in rows]
 run(name,ns,labels,modes=profiles,rounds=5,decimal=True)
ps=[];x=2**32-5
while len(ps)<2000:
 if is_prime_bounded(x):ps.append(x)
 x-=2
ns=[ps[i]*ps[-i-1] for i in range(1000)]
run('fresh_close_semiprimes',ns,[0]*len(ns),modes=sel,rounds=5,decimal=True)
m.close();a.close()
for z in contexts.values():z.close()
