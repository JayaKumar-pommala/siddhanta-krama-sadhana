"""Compare current proof engines on the archived Cycle 17 sample, plus small scan."""
import json, platform
from dataclasses import asdict
from pathlib import Path
from time import perf_counter
from math import prod,isqrt
from src.prime_dual_certificates import dual_prime_certificate, verify_dual_certificate, residue_classes
from src.prime_proofs import recursive_prime_certificate,verify_recursive_certificate
from src.prime_classification import odd_prime_flags

ROOT=Path(__file__).resolve().parents[1]
def main():
    j=json.loads((ROOT/'data/prime_proofs_benchmark.json').read_text()); rows=[]
    for r in j['sample_candidates']:
        n=int(r['n']);t=perf_counter();old=recursive_prime_certificate(n);oldtime=perf_counter()-t
        if old:assert verify_recursive_certificate(old)
        t=perf_counter();c=dual_prime_certificate(n);newtime=perf_counter()-t
        vtime=None;fm=fp=M=None;rs=None
        if c:
            t=perf_counter();assert verify_dual_certificate(c);vtime=perf_counter()-t
            fm=prod(q**e for q,e,*_ in c.minus);fp=prod(q**e for q,e,*_ in c.plus);M,rs=residue_classes(fm,fp)
        rows.append(dict(n=str(n),digits=r['digits'],old_proved=bool(old),dual_proved=bool(c),old_seconds=oldtime,dual_seconds=newtime,verification_seconds=vtime,Fminus=fm,Fplus=fp,modulus=M,residues=rs,certificate=asdict(c) if c else None))
        print(r['digits'],bool(old),bool(c),round(oldtime,4),round(newtime,4),flush=True)
    limit=10000;flags=odd_prime_flags(limit);t=perf_counter();proved=0;inconclusive=0
    for n in range(3,limit+1,2):
        c=dual_prime_certificate(n,trial_limit=100,rho_steps=1000)
        if c:
            assert flags[n//2] and verify_dual_certificate(c),n
            proved+=1
        elif flags[n//2]:inconclusive+=1
    elapsed=perf_counter()-t
    result=dict(platform=platform.platform(),python=platform.python_version(),budget={'old_rho_steps_global':100000,'dual_rho_steps_per_side':100000,'dual_child_rho_steps_per_call':20000,'trial_limit':10000,'max_residue_checks':64},sample=rows,small_scan={'odd_inputs':(limit-1)//2,'proved':proved,'prime_inconclusive':inconclusive,'false_prime_certificates':0,'seconds':elapsed})
    (ROOT/'data/prime_dual_certificates_benchmark.json').write_text(json.dumps(result,indent=2)+'\n');print(result['small_scan'])
if __name__=='__main__':main()
