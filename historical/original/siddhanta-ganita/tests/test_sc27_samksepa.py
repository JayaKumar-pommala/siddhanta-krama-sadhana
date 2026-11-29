import random,unittest,math
from src.siddhanta_cakra.samksepa import Samksepa,MODES
from src.siddhanta_cakra.ekikrta import Ekikrta
from src.prime_classification import is_prime_bounded
class SC27Tests(unittest.TestCase):
    def test_products(self):
        a=Samksepa();self.addCleanup(a.close);r=random.Random(2701)
        for n in [2,3,2**32-1,2**63,2**64-1]+[r.randrange(2,2**64) for _ in range(30000)]:
            x=r.randrange(n);y=r.randrange(n);self.assertEqual(a.lib.sc27_product_probe(x,y,n),x*y%n)
            self.assertEqual(a.lib.sc27_product_probe(n-1,n-1,n),1)
    def test_trace(self):
        a=Samksepa();self.addCleanup(a.close);r=random.Random(2702)
        for t in range(4,17,2):
            for n in [19,21,101,2**63+1,2**64-1]+[r.getrandbits(64)|1 for _ in range(100)]:
                for e in (1,2,15,16,31,32,63,64,r.randrange(1,2**64)):
                    def pair(k):
                        if k==0:return 2,t
                        u,v=pair(k//2);c=(u*v-t)%n
                        return (c,(v*v-2)%n) if k&1 else ((u*u-2)%n,c)
                    ref=pair(e)[0]
                    for m in (0,1,2,3):self.assertEqual(a.lib.sc27_trace_probe(n,t,e,m),ref)
    def test_power(self):
        a=Samksepa();self.addCleanup(a.close);r=random.Random(2703)
        for n in list(range(3,10000,2))+[r.getrandbits(64)|1 for _ in range(10000)]:
            e=n//2;s=1 if n%8 in (1,7) else -1
            rhythm=3 if n%3==1 and n%4==3 else 0
            if rhythm:
                z=pow(2,e//3,n);ref=z==s%n or (z*z+s*z+1)%n==0
            else:
                j=e;d=0
                while j%2==0:j//=2;d+=1
                z=pow(2,j,n);ref=True
                for _ in range(d):
                    w=z*z%n
                    if w==1 and z not in (1,n-1):ref=False;break
                    z=w
                ref=ref and z==s%n
            for m in (0,1):self.assertEqual(bool(a.lib.sc27_power_probe(n,rhythm,m)),ref)
    def test_batch_equivalence(self):
        a=Samksepa();self.addCleanup(a.close);b=Ekikrta();self.addCleanup(b.close);r=random.Random(2704)
        ns=list(range(20000))+list(range(999900,1000200))+list(range(99999900,100000200))+[2**64-1,2**64-59,4294967291**2]+[r.getrandbits(64) for _ in range(50000)]
        buf=a.pack(ns);ref=b.run_buffer(buf,'fused_small_prefix')
        for mode in MODES:self.assertEqual(a.run_buffer(buf,mode),ref,mode)
