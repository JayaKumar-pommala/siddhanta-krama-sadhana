"""Untimed arithmetic analysis of the reproducible fresh prime-only sample."""
import random,json
from pathlib import Path
from src.siddhanta_cakra.gati import Gati
r=random.Random(230027);ns=[r.getrandbits(64) for _ in range(1000000)];g=Gati();p=[n for n,x in zip(ns,g.run_buffer(g.pack(ns),'mr')) if x==1];b,_,_=g.probe(g.pack(p));g.close()
a={'prime_count':len(p),'power_triple_eligible':0,'trace_triple_odd_eligible':0,'trace_triple_extended_eligible':0,'trace_quintuple_odd_eligible':0,'trace_triple_odd_ladder_products_saved':0,'trace_extended_ladder_products_saved_before_tail':0}
for n,k in zip(p,b):
 e=n//2;a['power_triple_eligible']+=bool(e&1 and e%3==0)
 if k==255 or k<4:continue
 e=n//2+1;s=(e&-e).bit_length()-1;d=e>>s
 if d%3==0:
  a['trace_triple_extended_eligible']+=1;a['trace_extended_ladder_products_saved_before_tail']+=2*(d.bit_length()-(d//3).bit_length())
  if e&1:a['trace_triple_odd_eligible']+=1;a['trace_triple_odd_ladder_products_saved']+=2*(d.bit_length()-(d//3).bit_length())
 elif e&1 and e%5==0:
  a['trace_quintuple_odd_eligible']+=1;a['trace_extended_ladder_products_saved_before_tail']+=2*(e.bit_length()-(e//5).bit_length())
path=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra/cycle-23/benchmark.json';data=json.loads(path.read_text());data['prime_sample_arithmetic_analysis']=a;path.write_text(json.dumps(data,indent=2));print(a)
