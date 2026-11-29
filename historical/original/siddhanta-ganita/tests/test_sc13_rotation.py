"""SC13 symmetry, fusion and unchanged independent verifier."""
import csv,unittest
from collections import defaultdict
from pathlib import Path
from itertools import product
from src.siddhanta_cakra.rotation import (rotate_residue,rotated_hits,rotate_tile,square_kernel,composition_routes,CM_KERNELS,orbit_index,orbit_residuals,RotatingCurveSearch,factors_from_hit)
from src.siddhanta_cakra.operations import Entry,tree_strip,index_entries,tile_coordinate,untile
from src.siddhanta_cakra.hybrid import _support,_small_factors,verify_hybrid
from src.siddhanta_cakra.native_search import NativeCurveSearch
from src.siddhanta_cakra.sc13_search import rotating_prime
from src.prime_classification import primes_through
from src.prime_expanded_elliptic import DISCRIMINANTS,expanded_orders,ProjectiveBackend

class TestSC13(unittest.TestCase):
    def test_rotations(self):
        for p in range(2,32):
            for a,b in product(range(p),repeat=2):
                for k in range(4):
                    self.assertEqual(rotated_hits(a,b,p,k),(a==b,(a+b)%p==0))
                    self.assertEqual(rotate_residue(*rotate_residue(a,b,p,k),p,-k),(a,b))
        for s in (9,10):
            for a,b in product(range(2*s),repeat=2):
                v=tile_coordinate(a,b,s)
                for k in range(4):self.assertEqual(untile(rotate_tile(rotate_tile(v,s,k),s,-k),s),(a,b))
    def test_composition_identities(self):
        for a,(s,f) in CM_KERNELS.items():self.assertEqual(a,-s*f*f)
        for s,paths in composition_routes().items():
            for a,b,c,f in paths:self.assertEqual(a*b*c,s*f*f)
    def test_orbits_unpaired_invalid(self):
        n=101;entries=[Entry(n,49,-3),Entry(n,155,-7),Entry(n,102,-4),Entry(n,37,-4),Entry(n,49,-3)]
        a,orbits=orbit_index(n,entries);self.assertEqual(a,index_entries(entries));self.assertEqual({m for o in orbits for m in (o.minus,o.plus) if m is not None},{49,155,102,37})
        levels=_support(97)
        for mode in ('paired','active','active_direct'):
            a,r=orbit_residuals(n,entries,levels,defaultdict(int),mode)
            self.assertEqual(r,tree_strip([e.order for e in entries],levels[-1][0]))
    def test_small_actual(self):
        levels=_support(97)
        for n in primes_through(251):
            if n<5:continue
            es=[Entry(n,m,D) for D in DISCRIMINANTS for m in expanded_orders(n,D)]
            for mode in ('paired','active','active_direct'):
                a,r=orbit_residuals(n,es,levels,defaultdict(int),mode)
                self.assertEqual(a,index_entries(es));self.assertEqual(r,tree_strip([e.order for e in es],levels[-1][0]))
    def test_archived_full_chart(self):
        path=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra/evidence/curve_order_chart.csv';rows=defaultdict(list);expected={}
        with path.open() as f:
            for r in csv.DictReader(f):
                n,m,D=int(r['n']),int(r['order']),int(r['D']);rows[n].append(Entry(n,m,D));expected[n,m]=int(r['residual'])
        levels=_support(100000)
        for n,es in rows.items():
            for mode in ('paired','active','active_direct'):
                a,r=orbit_residuals(n,es,levels,defaultdict(int),mode)
                self.assertEqual(a,index_entries(es));self.assertEqual(r,{m:expected[n,m] for nn,m in a})
    def test_known_hit(self):
        from math import gcd
        levels=_support(97);P=levels[-1][0]
        for v in range(1,5000):
            a,b=factors_from_hit(v,gcd(v,P),levels);c,d=_small_factors(v,levels)
            self.assertEqual((a,b),(tuple(c),d))
    def test_native_rotations(self):
        try:be=ProjectiveBackend()
        except (OSError,FileNotFoundError):self.skipTest('native build absent')
        old=NativeCurveSearch(be);new=RotatingCurveSearch(be,defaultdict(int),compose=True)
        # Small prime nonunit multipliers must use original fallback.
        for n in [p for p in primes_through(2000) if p>=7][:300]:
            for D in DISCRIMINANTS:self.assertEqual(new.orders(n,D),old.orders(n,D),(n,D))
    def test_complete_proof(self):
        n=3564709057769235019330224731840047492457
        for kw in ({},{'lazy_rank':True},{'first_ring':13},{'mode':'paired'}):
            s,c,stats=rotating_prime(n,trial_limit=10000,rho_evaluations=0,**kw)
            self.assertEqual(s,'prime');self.assertTrue(verify_hybrid(c));self.assertGreater(stats['orbits'],0)
        self.assertEqual(rotating_prime(341)[0],'composite')
