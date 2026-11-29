import random, math, unittest
from src.siddhanta_cakra.purna import Purna, MODES32
from src.prime_classification import is_prime_bounded

class SC32Tests(unittest.TestCase):
    def setUp(self):
        self.m=Purna();self.addCleanup(self.m.close)
    def test_resolved_factors(self):
        # For a passing signed/rhythm state, the extracted support already
        # decides the full valuation of 2 and the selected rhythm prime.
        m=self.m;r=random.Random(32001)
        for n in list(range(1023,8000,2))+[r.getrandbits(64)|1 for _ in range(20000)]:
            if math.gcd(n,210)!=1 or n==2**64-1:continue
            c=m.lib.sc25_lookup_probe(m.handle,n,1)
            if c<=0:continue
            x=(c>>1)&15;p=(c>>6)&7;t=c>>9;sign=1 if c&32 else -1
            A=m.lib.sc30_power_probe(n,p)
            if A:
                for ell in {2,p}-{0}:
                    E=n-1;f=1
                    while E%ell==0:E//=ell;f*=ell
                    if f>1:self.assertEqual(A%f==0,math.gcd(pow(2,(n-1)//ell,n)-1,n)==1,(n,p,ell))
            if x:
                B=m.lib.sc30_trace_probe(n,2*x,sign,t)
                if not B:continue
                def trace(e):
                    a,b=2,2*x
                    for bit in bin(e)[2:]:
                        c=(a*b-2*x)%n;a,b=(c,(b*b-2)%n) if bit=='1' else ((a*a-2)%n,c)
                    return a
                for ell in {2,t}-{0}:
                    E=n+1;f=1
                    while E%ell==0:E//=ell;f*=ell
                    if f>1:self.assertEqual(B%f==0,math.gcd(trace((n+1)//ell)-2,n)==1,(n,t,ell))
    def test_profiles(self):
        m=self.m;r=random.Random(32002);ns=list(range(12000))+[r.getrandbits(64) for _ in range(40000)]+[2**64-1,2**64-59,4294967291**2,124134067,181602691,178076491]
        for A,B in [(2**18,3**12),(3**12,2**18),(2**18,5**8),(2**18,7**7),(2**10*3**7,5**6*7**4),(2**9*5**7,3**8*7**4)]:
            M=A*B;first=1+A*((-2*pow(A,-1,B))%B);ns.extend(first+M*r.randrange(1,(2**64-first)//M) for _ in range(3000))
        for f in (2**12*3**8,2**10*5**7,2**7*3**5*7**4,3**12*5**6):
            for sign in (-1,1):ns.extend(r.randrange(1,2**64//f)*f+sign for _ in range(1000))
        b=m.pack(ns);ref,old=m.run_buffer(b,'remaining',True);labels=[is_prime_bounded(n) for n in ns]
        for mode in MODES32:
            a,c=m.run_buffer(b,mode,True);self.assertEqual([x in (1,2) for x in a],labels)
            self.assertTrue(all(x!=1 or y==1 for x,y in zip(ref,a)),mode)
            self.assertLess(c['extra_witness_calls'],old['extra_witness_calls'])
        self.assertEqual(m.run_buffer(b,'radical'),m.run_buffer(b,'selective'))
    def test_buffer_and_bound(self):
        for limit in (1021,10000):
            m=Purna(limit);self.addCleanup(m.close)
            ns=[0,1,2,3,61,1021]+list(range(limit*limit-100,limit*limit+100))+[2**64-59]
            ref=m.run(ns,'remaining')
            for mode in MODES32:
                got=m.run(ns,mode)
                self.assertTrue(all(a==b or a==2 and b==1 for a,b in zip(ref,got)))
                self.assertEqual([v in (1,2) for v in got],[is_prime_bounded(n) for n in ns])
        self.assertEqual(self.m.run([]),b'')
        with self.assertRaises(OverflowError):self.m.run([2**64])
