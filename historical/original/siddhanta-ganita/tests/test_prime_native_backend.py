"""Cycle19: optional C/GMP regression tests; no silent dependency changes."""
import ctypes as C
import os
from pathlib import Path
import random
import unittest
from src.prime_native_backend import NativePrimeBackend, MR_LIMIT, U64_LIMIT
from src.prime_classification import is_prime_bounded, odd_prime_flags
from src.prime_multipoint_products import shared_interval_product

LIB = Path(__file__).resolve().parents[1] / 'native/libsgprime.so'

@unittest.skipUnless(LIB.exists(), 'build optional backend: make -C native')
class TestNativePrimeBackend(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.backend = NativePrimeBackend(LIB)
        cls.lib = cls.backend.lib
        cls.lib.sg_poly_values.argtypes = [C.POINTER(C.c_uint64), C.c_size_t,
             C.POINTER(C.c_uint64), C.c_size_t, C.c_uint64, C.POINTER(C.c_uint64)]
        cls.lib.sg_poly_values.restype = C.c_int
        cls.lib.sg_interval_product.argtypes = [C.c_uint64,C.c_uint64,C.c_uint64,C.POINTER(C.c_uint64)]
        cls.lib.sg_interval_product.restype = C.c_int

    def test_modular_polynomial(self):
        rng=random.Random(1901)
        # Include repeated points, composite moduli, and 3-word packing.
        for n in (2, 3, 4, 15, 341, 65536, 10**12, 10**18, 2**64-1, 2**64-59):
            for a_len, p_len in ((1,1),(5,3),(24,19),(68,31),(257,129),(40,80)):
                a=[rng.randrange(n) for _ in range(a_len)]
                if a_len>1:a[-1]=0 if a_len%2==0 else n-1
                p=[rng.randrange(n) for _ in range(p_len)]; p[-1]=p[0]
                A=(C.c_uint64*a_len)(*a);P=(C.c_uint64*p_len)(*p);V=(C.c_uint64*p_len)()
                self.assertEqual(self.lib.sg_poly_values(A,a_len,P,p_len,n,V),0)
                expected=[]
                for x in p:
                    y=0
                    for c in reversed(a):y=(y*x+c)%n
                    expected.append(y)
                self.assertEqual(list(V),expected)

    def test_interval_products(self):
        # Direct candidate multiplication independent of both shared implementations.
        from math import gcd
        rng=random.Random(1902)
        for _ in range(240):
            b=rng.randrange(0,2000);n=rng.choice([2,15,341,65536,10**18,2**64-1,rng.randrange(2,10**6)])
            m=rng.choice([0,1,2,3,5,8,17,70]);r=C.c_uint64()
            self.assertEqual(self.lib.sg_interval_product(b,n,m,C.byref(r)),0)
            expect=1
            for i in range(1,b+1):
                if gcd(i,30)==1:expect=expect*i%n
            self.assertEqual(r.value,expect)
            self.assertEqual(r.value,shared_interval_product(b,n,blocks=m or None))

    def test_full_small(self):
        flags=odd_prime_flags(10000)
        for n in range(10001):
            want=n==2 or (n>=3 and n%2 and bool(flags[n//2]))
            self.assertEqual(self.backend.derived_is_prime(n),bool(want))
            self.assertEqual(self.backend.modern_is_prime(n),bool(want))

    def test_boundaries(self):
        for n in (-1,0,1,2,3,5,7,49,77,341,561,2047,1373653,25326001,4759123141,3215031751,341550071728321,10**12+39,999999999989,2**64-1):
            self.assertEqual(self.backend.derived_is_prime(n),is_prime_bounded(n))
            self.assertEqual(self.backend.modern_is_prime(n),is_prime_bounded(n))
        with self.assertRaises(ValueError):self.backend.derived_is_prime(U64_LIMIT)
        with self.assertRaises(ValueError):self.backend.modern_is_prime(MR_LIMIT)
        with self.assertRaises(TypeError):self.backend.derived_is_prime(7.0)
        self.assertEqual(self.backend.modern_is_prime(MR_LIMIT-1),False)
        self.assertEqual(self.lib.sg_cycle14_gmp(b'invalid'),-2)
