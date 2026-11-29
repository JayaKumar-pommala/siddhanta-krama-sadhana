import unittest
from dataclasses import replace
from math import gcd
from pathlib import Path
import json, random
from src.prime_trace_certificates import *
from src.prime_dual_certificates import quadratic_power,dual_prime_certificate
from tools.verify_dual_certificates import dual

class TraceTests(unittest.TestCase):
    def test_trace_recurrence(self):
        for n in range(2,40):
            for t in range(-3,12):
                a,b=2%n,t%n
                for k in range(32):
                    self.assertEqual(quadratic_trace(t,k,n),a)
                    a,b=b,(t*b-a)%n
    def test_norm_one_trace(self):
        for n in range(3,65,2):
            for D in range(1,min(n,7)):
                if gcd(D,n)!=1:continue
                for t in range(1,6):
                    den=(t*t-D)%n
                    if gcd(den,n)!=1:continue
                    inv=pow(den,-1,n);x=(t*t+D)*inv%n;y=2*t*inv%n
                    for k in (0,1,2,7,n+1,127):
                        a,b=quadratic_power((x,y),k,D,n)
                        self.assertEqual(quadratic_trace(2*x,k,n),2*a%n)
                        self.assertEqual(gcd(2*a-2,n)==1,gcd(gcd(a-1,b),n)==1)
    def test_native(self):
        if not (Path(__file__).resolve().parents[1]/'native/libsgprime.so').exists():self.skipTest('optional native library')
        g=NativeTraceBackend();rng=random.Random(21)
        for bits in (16,64,128,256,512,1024):
            for i in range(20):
                n=rng.getrandbits(bits)|3;t=rng.randrange(-n,n);e=rng.getrandbits(bits)
                self.assertEqual(g.trace(t,e,n),quadratic_trace(t,e,n))
                self.assertEqual(g.pair_trace(t,3,5,e,n),2*quadratic_power((t,3),e,5,n)[0]%n)
        self.assertFalse(g.plus_order(9,0,2,1,0))
        self.assertFalse(g.plus_order(1009,2,2,1,0))
        for row in json.loads((Path(__file__).resolve().parents[1]/'data/prime_dual_certificates_benchmark.json').read_text())['sample']:
            if row['certificate']:
                cert=dual(row['certificate']);self.assertTrue(verify_trace_certificate(cert,plus_check=g.plus_order))
    def test_archived_and_tampered(self):
        for r in json.loads((Path(__file__).resolve().parents[1]/'data/prime_dual_certificates_benchmark.json').read_text())['sample']:
            if not r['certificate']:continue
            cert=dual(r['certificate']);self.assertTrue(verify_trace_certificate(cert));self.assertTrue(verify_dual_certificate(cert))
            self.assertFalse(verify_trace_certificate(replace(cert,D=0)))
            self.assertFalse(verify_trace_certificate(replace(cert,plus=())))
            q,e,x,y,ch=cert.plus[0]
            self.assertFalse(verify_trace_certificate(replace(cert,plus=((q,e,1,0,ch),)+cert.plus[1:])))
            self.assertFalse(verify_trace_certificate(replace(cert,plus=cert.plus+(cert.plus[0],))))
    def test_rho_budgets(self):
        for n in (77,91,8051,1009*1013,100003*100019):
            for batched in (False,True):
                for cap in (0,1,20,5000):
                    b=PreparationBudget(cap);d=bounded_rho(n,b,batched=batched)
                    self.assertTrue(0<=b.remaining<=cap)
                    if d:self.assertTrue(1<d<n and n%d==0)
    def test_shared_generation(self):
        for n in range(3,300,2):
            for isdual in (False,True):
                c,stats=shared_budget_certificate(n,rho_evaluations=300,trial_limit=100,dual=isdual)
                self.assertLessEqual(stats['rho_evaluations'],300)
                if c:
                    self.assertTrue(is_prime_bounded(n))
                    self.assertTrue(verify_trace_certificate(c) if isinstance(c,DualCertificate) else verify_recursive_certificate(c))
                elif not is_prime_bounded(n):self.assertIsNone(c)
    def test_trace_composite_guard(self):
        for n in range(9,150,2):
            if is_prime_bounded(n):continue
            c=dual_prime_certificate(101)
            self.assertFalse(verify_trace_certificate(replace(c,n=n)))
