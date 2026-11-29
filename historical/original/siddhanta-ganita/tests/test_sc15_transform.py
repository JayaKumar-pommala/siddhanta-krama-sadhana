import unittest
from collections import defaultdict
from math import gcd
from src.siddhanta_cakra.transform import (diagonal_axes,inverse_axes,transform_hits,transport_axes,scale_curve_point,CharacterChart,TransformCurveSearch,neighbor_support,ROOT_PARAMETERS,CLASS_PARAMETERS)
from src.siddhanta_cakra.native_search import NativeCurveSearch
from src.siddhanta_cakra.hybrid import _support,verify_hybrid
from src.siddhanta_cakra.sc15_search import transformational_prime
from src.prime_expanded_elliptic import ProjectiveBackend,DISCRIMINANTS
from src.prime_classification import primes_through
from src.prime_dual_certificates import jacobi
class TestSC15(unittest.TestCase):
    def test_diagonals(self):
        for p in range(2,36):
            for a in range(p):
                for b in range(p):
                    self.assertEqual(transform_hits(a,b,p),(a==b,(a+b)%p==0))
                    if p%2:self.assertEqual(inverse_axes(*diagonal_axes(a,b,p),p),(a,b))
                    else:self.assertEqual(diagonal_axes(a,b,p),diagonal_axes(a+p//2,b+p//2,p))
    def test_transport(self):
        from src.prime_expanded_elliptic import elliptic_mul
        for p in (5,7,11,13):
            for a in range(p):
                for b in range(p):
                    orig=transform_hits(a,b,p)
                    for trans in (False,True):
                        for reflect in (False,True):
                            (u,v),(h,k)=transport_axes(a,b,p,shift=(3,4),scale=2,transpose=trans,reflect=reflect)
                            self.assertEqual((v==k,u==h),orig[::-1] if reflect else orig)
            for A,B in ((1,1),(0,2),(3,0)):
                if (4*A**3+27*B**2)%p==0:continue
                for x in range(p):
                    for y in range(p):
                        if (y*y-x**3-A*x-B)%p:continue
                        C,D,X,Y=scale_curve_point(A,B,x,y,2,p)
                        self.assertEqual((Y*Y-X**3-C*X-D)%p,0)
                        for k in (2,3,5):
                            P=elliptic_mul(k,(x,y),A,p);Q=elliptic_mul(k,(X,Y),C,p)
                            self.assertEqual(Q,None if P is None else (4*P[0]%p,8*P[1]%p))
        with self.assertRaises(ValueError):transport_axes(1,2,6,scale=2)
    def test_characters(self):
        for n in range(3,1000,2):
            c=CharacterChart(n,defaultdict(int))
            for a in ROOT_PARAMETERS:self.assertEqual(c.character(a),jacobi(a,n),(n,a))
    def test_orders(self):
        try:be=ProjectiveBackend()
        except (OSError,FileNotFoundError):self.skipTest('native unavailable')
        a=NativeCurveSearch(be);st=defaultdict(int);b=TransformCurveSearch(be,st)
        for n in [p for p in primes_through(2000) if p>=7][:300]:
            for D in DISCRIMINANTS:self.assertEqual(a.orders(n,D),b.orders(n,D),(n,D))
        self.assertGreater(st['basis_compositions'],0)
        for n in [p for p in primes_through(1000) if p>=7][:100]:
            for D in DISCRIMINANTS:self.assertEqual(list(a.curves(n,D)),list(b.curves(n,D)),(n,D))
        self.assertEqual(len(CLASS_PARAMETERS),29)
        self.assertLessEqual(st['descent_unique'],st['descent_actual'])
    def test_neighbors(self):
        lv=_support(1000);P=lv[-1][0];qs=list(range(3,1000,2));st=defaultdict(int)
        self.assertEqual(neighbor_support(qs,lv,st),{v:gcd(P,v) for q in qs for v in (q-1,q+1)})
    def test_proof(self):
        try:be=ProjectiveBackend()
        except (OSError,FileNotFoundError):self.skipTest('native unavailable')
        n=3564709057769235019330224731840047492457
        for kw in ({},{'character':False},{'basis_compose':False},{'basis_compose':'class'},{'stage_size':14,'feedback':True},{'transpose_neighbors':True}):
            s,c,st=transformational_prime(n,trial_limit=10000,rho_evaluations=0,backend=be,native_search=True,**kw)
            self.assertEqual(s,'prime');self.assertTrue(verify_hybrid(c))
