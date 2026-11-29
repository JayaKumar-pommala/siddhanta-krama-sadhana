"""Ten local on-demand verification workers; not remote AI agents or schedules.
Run from repository root: PYTHONPATH=. python tools/run_sc_workers.py
Performance benchmarks run separately, sequentially, to avoid CPU contention.
"""
import os,sys,json,time,subprocess
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
ROOT=Path(__file__).resolve().parents[1]
TASKS=[('SC-01','test_sc01_diagonals_and_unpaired'),('SC-02','test_sc02_intersection_and_exceptions'),('SC-03','test_sc03_remainder_tree'),('SC-04','test_sc04_tile9'),('SC-05','test_sc05_tile10_and_preserve_associations'),('SC-06','test_sc06_recursive_budget_guard'),('SC-07','test_sc07_alternative_order_retention'),('SC-08','test_sc08_radial_layer'),('SC-09','test_sc09_exact_certificate_and_corruption'),('SC-10','test_sc10_refusal_and_public_contract')]
def worker(task):
    cycle,method=task;t=time.perf_counter()
    env=dict(os.environ,PYTHONPATH=str(ROOT)+os.pathsep+str(ROOT/'tests'))
    r=subprocess.run([sys.executable,'-m','unittest','-v','test_siddhanta_cakra.TestCakra.'+method],cwd=ROOT,env=env,capture_output=True,text=True,timeout=60)
    return {'cycle':cycle,'worker_pid':os.getpid(),'test':method,'passed':r.returncode==0,'seconds':time.perf_counter()-t,'output':r.stdout+r.stderr}
def main():
    with ProcessPoolExecutor(max_workers=10) as pool:results=list(pool.map(worker,TASKS))
    output={'mode':'on-demand local verification workers','worker_processes_observed':len({r['worker_pid'] for r in results}),'workers':results,'all_passed':all(r['passed'] for r in results)}
    p=ROOT/'shared/dossiers/siddhanta-cakra/data/worker_run.json';p.write_text(json.dumps(output,indent=2)+'\n');print(json.dumps(output,indent=2))
    if not output['all_passed']:sys.exit(1)
if __name__=='__main__':main()
