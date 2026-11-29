"""Cold chart constructor time (including Python basis construction); no query timing."""
import json,time,statistics
from pathlib import Path
from src.siddhanta_cakra.ekikrta import Ekikrta
from src.siddhanta_cakra.samanvaya import Samanvaya
r={}
for c in (Samanvaya,Ekikrta):
    times=[]
    for _ in range(9):
        t=time.perf_counter();h=c();times.append(time.perf_counter()-t);h.close()
    r[c.__name__]={'runs_seconds':times,'median_seconds':statistics.median(times)}
h=Ekikrta();r['extra_table_bytes']=h.lib.sc25_table_bytes();h.close()
p=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra/cycle-25/setup.json';p.write_text(json.dumps(r,indent=2));print(r)
