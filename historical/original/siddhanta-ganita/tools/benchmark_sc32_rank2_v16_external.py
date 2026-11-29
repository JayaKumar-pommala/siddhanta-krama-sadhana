"""Run actual installed primecount/primesieve. No surrogate timings.
Command-line count-algorithm timings include process startup; not compared
as native-library timings. Use --threads for separate multicore reference.
"""
import argparse,ctypes as C,ctypes.util,json,os,shutil,statistics,subprocess,time
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--threads',type=int,default=1);p.add_argument('--timeout',type=float,default=30);a=p.parse_args()
R=Path(__file__).resolve().parents[1];D=R/'shared/dossiers/siddhanta-cakra/cycle-32/rank2-v16';j=json.loads((D/'benchmark.json').read_text());report={'threads':a.threads,'source':'actual installed libraries/CLI only','rank':{},'count':{},'missing':[]}
def lib(name):
 try:return C.CDLL(os.environ.get(name.upper()+'_LIB') or ctypes.util.find_library(name) or 'lib'+name+'.so')
 except OSError:return None
pc,ps=lib('primecount'),lib('primesieve');funcs={}
if pc:
 pc.primecount_set_num_threads.argtypes=[C.c_int];pc.primecount_set_num_threads(a.threads);pc.primecount_version.restype=C.c_char_p;report['primecount_version']=pc.primecount_version().decode();pc.primecount_nth_prime.argtypes=[C.c_int64];pc.primecount_nth_prime.restype=C.c_int64;pc.primecount_pi.argtypes=[C.c_int64];pc.primecount_pi.restype=C.c_int64;funcs['primecount_nth']=pc.primecount_nth_prime
else:report['missing'].append('libprimecount')
if ps:
 ps.primesieve_set_num_threads.argtypes=[C.c_int];ps.primesieve_set_num_threads(a.threads);ps.primesieve_nth_prime.argtypes=[C.c_int64,C.c_uint64];ps.primesieve_nth_prime.restype=C.c_uint64;funcs['primesieve_nth']=lambda n:ps.primesieve_nth_prime(n,0)
else:report['missing'].append('libprimesieve')
for name,v in j['results'].items():
 for key,fn in funcs.items():
  if key=='primesieve_nth' and name not in ('small','medium'):continue
  ts=[]
  for _ in range(3):
   t=time.perf_counter();got=[fn(n) for n in v['indices']];ts.append((time.perf_counter()-t)*1000);assert got==v['primes']
  report['rank'].setdefault(name,{})[key]={'median_ms':statistics.median(ts),'runs_ms':ts,'queries':len(got)}
  if pc and key=='primecount_nth':
   for n,p in zip(v['indices'],got):assert pc.primecount_pi(p)==n and pc.primecount_pi(p-1)==n-1
exe=shutil.which('primecount')
if not exe:report['missing'].append('primecount CLI')
else:
 report['primecount_cli_version']=subprocess.check_output([exe,'--version'],text=True,timeout=a.timeout).strip()
 if not pc:
  for name,v in j['results'].items():
   try:
    t=time.perf_counter();got=[int(subprocess.check_output([exe,str(n),'--nth-prime','--threads='+str(a.threads)],text=True,timeout=a.timeout).strip()) for n in v['indices']];assert got==v['primes']
    report['rank'].setdefault(name,{})['primecount_cli_nth']={'wall_ms_including_process_startup':(time.perf_counter()-t)*1000,'queries':len(got)}
   except (subprocess.TimeoutExpired,subprocess.CalledProcessError,ValueError,AssertionError) as e:report['rank'].setdefault(name,{})['primecount_cli_nth']={'status':'failed or timed out','error':str(e)}
 for name,v in j['results'].items():
  x=v['primes'][0];expected=v['indices'][0];row={}
  for alg in ('legendre','meissel','lehmer','lmo','deleglise-rivat','gourdon','primesieve'):
   if (alg=='legendre' and x>10**7) or (alg=='meissel' and x>10**9) or (alg=='primesieve' and x>10**9):row[alg]={'status':'skipped scale cap'};continue
   try:
    ts=[]
    for _ in range(3):
     t=time.perf_counter();s=subprocess.check_output([exe,str(x),'--'+alg,'--threads='+str(a.threads)],text=True,timeout=a.timeout);ts.append((time.perf_counter()-t)*1000);assert int(s.strip())==expected
    row[alg]={'status':'measured','median_wall_ms':statistics.median(ts),'runs_ms':ts}
   except (subprocess.TimeoutExpired,subprocess.CalledProcessError,ValueError,AssertionError) as e:row[alg]={'status':'failed or timed out','error':str(e)}
  report['count'][name]={'x':x,'pi':expected,'algorithms':row}
(D/'external.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
