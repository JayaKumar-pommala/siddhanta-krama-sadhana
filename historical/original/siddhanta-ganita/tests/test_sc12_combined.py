import unittest
from itertools import product
from math import prod
from src.siddhanta_cakra.combined import ChartOptions,chart_residuals
from src.siddhanta_cakra.operations import Entry,tree_strip,index_entries
from src.siddhanta_cakra.sc12_search import combined_prime,verify_hybrid
from src.prime_expanded_elliptic import DISCRIMINANTS,expanded_orders
from src.prime_classification import primes_through
from dataclasses import replace

def metrics():return dict(tile_entries=0,diagonal_lookups=0,mask_intersections=0,paired_orders=0,remainder_roots=0)
class TestSC12(unittest.TestCase):
    def test_all_arithmetic(self):
        ps=tuple(primes_through(97));P=prod(ps)
        for n in primes_through(149):
            if n<5:continue
            entries=[Entry(n,m,D) for D in DISCRIMINANTS for m in expanded_orders(n,D)]
            expected=tree_strip([e.order for e in entries],P)
            for d,o,e,t,s in product((False,True),repeat=5):
                opts=ChartOptions(directions=d,opposition=o,exclusion=e,tiles=t,shared=s)
                assoc,out=chart_residuals(n,entries,ps,opts,metrics())
                self.assertEqual(assoc,index_entries(entries));self.assertEqual(out,expected)
    def test_invalid_norm_and_unpaired(self):
        ps=(2,3,5,7,11,13);entries=[Entry(101,49,-3),Entry(101,49,-7),Entry(101,155,-4)]
        assoc,out=chart_residuals(101,entries,ps,ChartOptions.all(),metrics())
        self.assertEqual(out,tree_strip([49,155],prod(ps)))
    def test_actual_all_path(self):
        s,c,m=combined_prime(3564709057769235019330224731840047492457,trial_limit=10000,rho_evaluations=0,options=ChartOptions.all())
        self.assertEqual(s,'prime');self.assertTrue(verify_hybrid(c))
        self.assertGreater(m['tile_entries'],0);self.assertGreater(m['diagonal_lookups'],0);self.assertGreater(m['mask_intersections'],0);self.assertGreater(m['paired_orders'],0)
    def test_archived_full_chart(self):
        import csv
        from collections import defaultdict
        from pathlib import Path
        path=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra/evidence/curve_order_chart.csv'
        rows=defaultdict(list);expected={}
        with path.open() as f:
            for r in csv.DictReader(f):
                n,m,D=int(r['n']),int(r['order']),int(r['D'])
                rows[n].append(Entry(n,m,D));expected[n,m]=int(r['residual'])
        ps=tuple(primes_through(100000))
        self.assertEqual(sum(map(len,rows.values())),598)
        self.assertEqual(len(expected),408)
        for n,entries in rows.items():
            assoc,out=chart_residuals(n,entries,ps,ChartOptions.all(),metrics())
            self.assertEqual(assoc,index_entries(entries))
            self.assertEqual(out,{m:expected[n,m] for nn,m in assoc})
    def test_dispatch(self):
        for n,s in [(1,'neither'),(341,'composite'),(347,'prime')]:
            self.assertEqual(combined_prime(n,options=ChartOptions.all())[0],s)
