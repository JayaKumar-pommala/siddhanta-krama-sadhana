"""SC-01..10: arithmetic correctness, geometry, scheduling and verifier guards."""
import unittest
from math import prod,gcd,isqrt
from itertools import product
from pathlib import Path
from dataclasses import replace
from src.siddhanta_cakra.operations import *
from src.siddhanta_cakra import chart_certificate
from src.prime_expanded_elliptic import verify_elliptic_certificate,EllipticCertificate
from src.prime_classification import EXACT_LIMIT,primes_through
from src.prime_elliptic_certificates import cm_candidate_orders

class TestCakra(unittest.TestCase):
    def test_sc01_diagonals_and_unpaired(self):
        for n,t,p in product(range(1,16),range(-10,11),[2,3,5,7,11]):
            self.assertEqual(diagonal_hits(n,t,p),((n+1-t)%p==0,(n+1+t)%p==0))
        self.assertEqual(pair_groups([4,8,10,16],9),[(4,16),(8,),(10,)])
        self.assertEqual(grouped_strip([(49,77),(121,)], [7,11]),{49:1,77:1,121:1})
    def test_sc02_intersection_and_exceptions(self):
        ps=tuple(primes_through(97));P=prod(ps)
        for n in primes_through(199):
            if n<5:continue
            entries={}
            for D in (-3,-4,-7,-8,-11,-19,-43,-67,-163):
                for m in cm_candidate_orders(n,D):entries.setdefault(m,[]).append(Entry(n,m,D))
            for m,es in entries.items():
                self.assertEqual(strip_support(m,intersection_support(es,ps,gcd(n-1,P))),strip_support(m,P))
        # Invalid relation supplies no exclusion; all prime support is retained.
        self.assertEqual(strip_support(49,intersection_support([Entry(10,49,-3)],ps,1)),1)
        with self.assertRaises(ValueError):intersection_support([Entry(10,11,-3),Entry(10,12,-3)],ps,1)
    def test_sc03_remainder_tree(self):
        for P in range(1,91):
            for ms in ([1,2,4,6,12],[7,7,49,77,121],[],[P],[25,35,105]):
                self.assertEqual(shared_remainders(P,ms),[P%m for m in ms])
                self.assertEqual(tree_strip(ms,P),{m:strip_support(m,P) for m in ms})
        with self.assertRaises(ValueError):shared_remainders(3,[0])
    def test_sc04_tile9(self):
        for a,b in product(range(27),repeat=2):self.assertEqual(untile(tile_coordinate(a,b,9),9),(a,b))
    def test_sc05_tile10_and_preserve_associations(self):
        for a,b in product(range(31),repeat=2):self.assertEqual(untile(tile_coordinate(a,b,10),10),(a,b))
        es=[Entry(101,100,-3),Entry(101,100,-4),Entry(101,100,-3),Entry(103,100,-4)]
        self.assertEqual(index_entries(es),{(101,100):(-4,-3),(103,100):(-4,)})
        with self.assertRaises(ValueError):untile((0,0,10,1),10)
    def test_sc06_recursive_budget_guard(self):
        # Outside bounded test, known prime; prove or refuse, never unsupported claim.
        n=10**30-11
        c,s=chart_certificate(n,trial_limit=100,max_nodes=1,rho_evaluations=0)
        self.assertLessEqual(s['nodes'],1);self.assertEqual(s['rho_evaluations'],0)
        if c:self.assertTrue(verify_elliptic_certificate(c))
        c,s=chart_certificate((10**16+61)**2,trial_limit=100,max_nodes=1,rho_evaluations=0)
        self.assertIsNone(c)
    def test_sc07_alternative_order_retention(self):
        cs=[(41,82,-3),(41,82,-4),(43,86,-7),(43,86,-7)]
        for policy in ('smallest','radial'):self.assertEqual(set(rank_candidates(101,cs,policy)),set(cs))
        with self.assertRaises(ValueError):rank_candidates(101,cs,'invented')
    def test_sc08_radial_layer(self):
        self.assertEqual(radial_layer(1009,53),4)
        with self.assertRaises(ValueError):radial_layer(101,101)
    def test_sc09_exact_certificate_and_corruption(self):
        # Archived first large parent; this is actual proof generation, not a mock.
        n=3564709057769235019330224731840047492457
        for p in ('tree','paired'):
            c,s=chart_certificate(n,trial_limit=100000,max_nodes=128,rho_evaluations=0,preparation=p)
            self.assertIsNotNone(c);self.assertTrue(verify_elliptic_certificate(c))
            self.assertFalse(verify_elliptic_certificate(replace(c,q=c.n)))
    def test_sc10_refusal_and_public_contract(self):
        self.assertEqual(chart_certificate(101,trial_limit=10)[0],None) # bounded leaf is not a certificate
        with self.assertRaises(ValueError):chart_certificate(101,preparation='unsupported')
        with self.assertRaises(ValueError):chart_certificate(101,trial_limit=1)
        with self.assertRaises(ValueError):chart_certificate(101,rho_evaluations=-1)
if __name__=='__main__':unittest.main()
