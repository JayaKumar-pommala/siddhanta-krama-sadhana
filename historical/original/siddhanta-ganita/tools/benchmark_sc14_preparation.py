import csv,json,time,statistics
from pathlib import Path
from collections import defaultdict
from src.siddhanta_cakra.operations import Entry
from src.siddhanta_cakra.rotation import orbit_residuals
from src.siddhanta_cakra.dynamic import dynamic_residuals
from src.siddhanta_cakra.hybrid import _support
R=Path(__file__).resolve().parents[1];SC=R/'shared/dossiers/siddhanta-cakra';rows=defaultdict(list);expected={}
with (SC/'evidence/curve_order_chart.csv').open() as f:
    for r in csv.DictReader(f):
        n,m,D=int(r['n']),int(r['order']),int(r['D']);rows[n].append(Entry(n,m,D));expected[n,m]=int(r['residual'])
lv=_support(100000);times=defaultdict(list);metrics={}
for i in range(7):
    configs=['active','paired','dynamic','audit'];configs=configs[::-1] if i%2 else configs
    for mode in configs:
        st=defaultdict(int);out={};t=time.perf_counter()
        for n,es in rows.items():
            a,r=(orbit_residuals(n,es,lv,st,mode) if mode in ('active','paired') else dynamic_residuals(n,es,lv,st,audit=mode=='audit'))
            out.update({(n,m):v for m,v in r.items()})
        times[mode].append(time.perf_counter()-t);assert out==expected;metrics[mode]=dict(st)
result={k:dict(seconds=v,median=statistics.median(v),metrics=metrics[k]) for k,v in times.items()}
(SC/'cycle-14/preparation.json').write_text(json.dumps(result,indent=2));print({k:round(v['median']*1000,3) for k,v in result.items()})
