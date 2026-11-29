"""Independent post-timing rhythm eligibility counts on the known-prime subset."""
import random,json
from pathlib import Path
from src.siddhanta_cakra.samanvaya import Samanvaya
from src.siddhanta_cakra.gati import Gati
r=random.Random(240029);g=Gati();w=Samanvaya();ns=[r.getrandbits(64) for _ in range(1000000)];labels=g.run_buffer(g.pack(ns),'mr');primes=[n for n,x in zip(ns,labels) if x==1];b,p,t=g.probe(g.pack(primes));o=dict(primes=len(primes),eligible_table_directions=0,power_triple=0,trace_triple=0,trace_fifth=0,trace_seventh=0,seventh_ladder_products_saved_before_terminal=0)
for n,bucket in zip(primes,b):
    code=w.lib.sc24_schedule_probe(n%840)
    o['power_triple']+=int(code&7==3)
    if bucket==255 or bucket//4==0:continue
    o['eligible_table_directions']+=1
    a=code>>3
    if a in (3,5,7):o[{3:'trace_triple',5:'trace_fifth',7:'trace_seventh'}[a]]+=1
    if a==7:
        e=n//2+1;o['seventh_ladder_products_saved_before_terminal']+=2*(e.bit_length()-(e//7).bit_length())
g.close();w.close();path=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra/cycle-24/analysis.json';path.write_text(json.dumps(o,indent=2));print(o)
