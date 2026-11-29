import unittest,csv
from collections import defaultdict
from pathlib import Path
from src.siddhanta_cakra.dynamic import DynamicCurveSearch,dynamic_residuals
from src.siddhanta_cakra.rotation import RotatingCurveSearch
from src.siddhanta_cakra.native_search import NativeCurveSearch
from src.siddhanta_cakra.hybrid import _support,verify_hybrid
from src.siddhanta_cakra.operations import Entry,index_entries,tree_strip
from src.siddhanta_cakra.sc14_search import dynamic_prime
from src.prime_expanded_elliptic import DISCRIMINANTS,ProjectiveBackend,expanded_orders
from src.prime_classification import primes_through

class TestSC14(unittest.TestCase):
    def test_root_orientation(self):
        try: be=ProjectiveBackend()
        except (OSError,FileNotFoundError): self.skipTest('native unavailable')
        stats=defaultdict(int);a=NativeCurveSearch(be);b=DynamicCurveSearch(be,stats)
        for n in [p for p in primes_through(2000) if p>=7][:300]:
            for D in DISCRIMINANTS:self.assertEqual(a.orders(n,D),b.orders(n,D),(n,D))
        self.assertEqual(stats['descent_original'],2*stats['descent_actual'])
    def test_small_and_unpaired(self):
        lv=_support(97)
        for n in primes_through(251):
            if n<5:continue
            es=[Entry(n,m,D) for D in DISCRIMINANTS for m in expanded_orders(n,D)]
            for rows in (es,es[::3]):
                for audit in (False,True):
                    a,r=dynamic_residuals(n,rows,lv,defaultdict(int),audit=audit)
                    self.assertEqual(a,index_entries(rows));self.assertEqual(r,tree_strip([e.order for e in rows],lv[-1][0]))
    def test_archive_and_stages(self):
        path=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra/evidence/curve_order_chart.csv';rows=defaultdict(list);expected={}
        with path.open() as f:
            for r in csv.DictReader(f):
                n,m,D=int(r['n']),int(r['order']),int(r['D']);rows[n].append(Entry(n,m,D));expected[n,m]=int(r['residual'])
        lv=_support(100000)
        for n,es in rows.items():
            for audit in (False,True):
                a,r=dynamic_residuals(n,es,lv,defaultdict(int),audit=audit)
                self.assertEqual(a,index_entries(es));self.assertEqual(r,{m:expected[n,m] for nn,m in a})
                seen={}
                for j in range(0,len(es),7):
                    fresh=[e for e in es[j:j+7] if e.order not in seen];_,r=dynamic_residuals(n,fresh,lv,defaultdict(int),audit=audit);seen.update(r)
                self.assertEqual(seen,{m:expected[n,m] for nn,m in a})
    def test_proof(self):
        n=3564709057769235019330224731840047492457
        for kw in ({},{'audit_hits':True},{'stage_size':7},{'stage_size':14},{'stage_size':14,'feedback':True},{'paired_neighbors':False}):
            s,c,st=dynamic_prime(n,trial_limit=10000,rho_evaluations=0,mode='dynamic',**kw)
            self.assertEqual(s,'prime');self.assertTrue(verify_hybrid(c))
        self.assertEqual(dynamic_prime(341)[0],'composite')
