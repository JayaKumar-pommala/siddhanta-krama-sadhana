import unittest, random
from math import gcd,prod
from src.siddhanta_cakra.determination import Determination,MODES,basis_primes,signed_trace_pass,trace_value,shared_support
from src.prime_classification import is_prime_bounded,primes_through
from src.prime_dual_certificates import quadratic_power,jacobi

class SC18Test(unittest.TestCase):
    def test_exact_dense_and_boundaries(self):
        e=Determination(1021);vals=list(range(2,20000))+[961,967,1021,1031,1021**2,1031**2,1021**2-1,1021**2+1]
        expected=[is_prime_bounded(n) for n in vals]
        for m in MODES:
            r=e.run(vals,m)
            for n,x,y in zip(vals,r,expected):
                if n<=1021**2:self.assertEqual(x==1,y,(n,m,x)) if m!='gmp_control' else self.assertEqual(x in (1,2),y)
                self.assertFalse(x==1 and not y)
        e.close()
    def test_independent_contexts(self):
        a=Determination(1021);b=Determination(10000)
        n=1009*1009+2 # search a prime in different exact coverage domains
        while n<=1021**2 or not is_prime_bounded(n):n+=2
        self.assertEqual(a.run([n],'support'),b'\x02');self.assertEqual(b.run([n],'support'),b'\x01')
        a.close();b.close()
    def test_signed_trace_theorem_and_pair_arithmetic(self):
        for p in primes_through(20000):
            if p<=961:continue
            for x in (2,3,4,5):
                self.assertTrue(signed_trace_pass(p,x),(p,x))
                k=(p-jacobi(x*x-1,p))//2
                a,b=quadratic_power((x,1),k,x*x-1,p)
                self.assertEqual((a,b),(jacobi(2*(x+1),p)%p,0))
                self.assertEqual(trace_value(2*x,k,p),2*a%p)
    def test_composite_and_candidate_contract(self):
        e=Determination();values=[-1,0,1,2,4,1000000007,1000000007**2,1000000007*1000000009,3215031751,3825123056546413051]
        r=e.run(values,'rotated_directional');self.assertEqual(r[:6],bytes([3,3,3,1,0,2]));self.assertEqual(r[6:],bytes([0]*4))
        self.assertEqual(e.run([1000000007**2],'support'),b'\x02');e.close()
    def test_shared_and_rotated_support(self):
        rng=random.Random(18);P=prod(primes_through(10000));ns=[rng.randrange(2,10**40) for _ in range(150)]
        self.assertEqual(shared_support(ns,P),[gcd(n,P) for n in ns])
        for r in range(30030):self.assertEqual(gcd(r,30030)==1,gcd(min(r,30030-r),30030)==1)
    def test_native_profiles_preserve_known_primes(self):
        e=Determination();rng=random.Random(1801);ns=[rng.randrange(10**8,10**12)|1 for _ in range(10000)]
        ps=[n for n in ns if is_prime_bounded(n)]
        for m in MODES:self.assertTrue(all(s in (1,2) for s in e.run(ps,m)),m)
        e.close()
    def test_basis_and_native_representation(self):
        for b in (2,31,1021,10000,100000):self.assertEqual(basis_primes(b),tuple(primes_through(b)))
        r=random.Random(11);ns=[r.randrange(10**8,2**64)|1 for _ in range(5000)]
        e=Determination();self.assertEqual(e.run(ns,'rotated_native'),e.run(ns,'rotated_directional'));e.close()
if __name__=='__main__':unittest.main()
