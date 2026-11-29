"""Calibration from V4 chart outputs only; no lookup table in query kernel."""
import numpy as np, json,math
from pathlib import Path
from src.siddhanta_cakra.rank2_v4 import Rank2V4
r=Rank2V4(); ranges=[(32,10000),(10000,10000000),(10000000,4118054813)];rows=[]
for lo,hi in ranges:
 # spaced calibration ranks, no reference algorithm involved
 ns=sorted(set(round(math.exp(t)) for t in np.linspace(math.log(lo),math.log(hi),64)))
 ps=[r.nth(n) for n in ns];t=(2*np.log(ns)-math.log(lo)-math.log(hi))/(math.log(hi)-math.log(lo));co=np.polynomial.chebyshev.chebfit(t,np.array(ps)/ns,8)
 rows.append({'lo':lo,'hi':hi,'coefficients':co.tolist(),'calibration':list(zip(ns,ps))})
 print(lo,hi,'fit',max(abs(np.polynomial.chebyshev.chebval(t,co)*ns-ps)),flush=True)
p=Path(__file__).resolve().parents[1];d=p/'shared/dossiers/siddhanta-cakra/cycle-32/rank2-v5';d.mkdir(parents=True,exist_ok=True);(d/'calibration.json').write_text(json.dumps(rows,indent=2));(p/'native/derived/sc32_rank2_v5_fit.inc').write_text('/* Empirical chart-derived scheduling coefficients; not rank answers. */\nstatic const double fitv5[3][9]={\n'+''.join('{'+','.join(format(x,'.17g') for x in a['coefficients'])+'},\n' for a in rows)+'};\n')
