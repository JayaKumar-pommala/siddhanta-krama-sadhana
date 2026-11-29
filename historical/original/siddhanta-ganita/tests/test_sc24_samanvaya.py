import unittest, random
from src.siddhanta_cakra.samanvaya import Samanvaya, MODES
from src.siddhanta_cakra.laya import Laya
from src.siddhanta_cakra.gati import Gati
from src.prime_classification import is_prime_bounded

def trace(n,t,e):
    a,b=2%n,t%n
    for bit in bin(e)[2:]:
        c=(a*b-t)%n
        a,b=(c,(b*b-2)%n) if bit=='1' else ((a*a-2)%n,c)
    return a

class SC24Tests(unittest.TestCase):
    def test_schedule(self):
        with_cleanup=Samanvaya();self.addCleanup(with_cleanup.close)
        for n in range(1023,1023+840*2,2):
            if n%3==0 or n%5==0 or n%7==0:continue
            e=n//2;f=e+1;code=with_cleanup.lib.sc24_schedule_probe(n%840)
            self.assertEqual(code&7,3 if e%6==3 else 0)
            self.assertEqual(code>>3,3 if f%3==0 else 5 if f%10==5 else 7 if f%14==7 else 0)
    def test_sevenfold(self):
        w=Samanvaya();self.addCleanup(w.close)
        for n in range(19,500,2):
            prime=is_prime_bounded(n)
            for t in (4,6,8,12,16):
                for e in (7,21,35,49,77,105):
                    for s in (-1,1):
                        got=w.lib.sc24_trace_probe(n,t,e,s);old=trace(n,t,e)==(2*s)%n
                        self.assertTrue(not got or old,(n,t,e,s))
                        if prime:self.assertEqual(bool(got),old,(n,t,e,s))
    def test_profiles(self):
        w=Samanvaya();old=Laya();g=Gati();self.addCleanup(w.close);self.addCleanup(old.close);self.addCleanup(g.close)
        r=random.Random(240119);b=w.pack(list(range(20000))+[r.getrandbits(64) for _ in range(50000)]+[2**64-i for i in range(1,200)])
        ref=old.run_buffer(b,'both_extended');labels=g.run_buffer(b,'mr')
        self.assertEqual(w.run_buffer(b,'sync'),ref)
        for mode in MODES:
            v=w.run_buffer(b,mode)
            self.assertEqual([x in (1,2) for x in v],[x==1 for x in labels],mode)
            self.assertTrue(all(not (x in (1,2)) or y in (1,2) for x,y in zip(v,ref)),mode)
