"""Independent exact checks; standard-library reference routines only in tests."""
import unittest
from fractions import Fraction
from itertools import permutations, product
from math import gcd, isqrt, comb, perm
from src.kuttaka import kuttaka
from src.chakravala import chakravala, bhavana, State
from src.karani import Karani, add_roots, square_pair, root_of_binomial_square
from src.combinatorics import (choice_count, arrangement_count, fixed_digit_count,
                               fixed_digit_sum, positive_digit_sum_count)
from src.prosody import prastara, nashta, uddishta, lagakriya, pattern_count, adhvayoga
from src.lilavati_math import (geometric_power, geometric_sum, progression_first,
                               progression_increment, circle_measures, full_chord,
                               diameter_from_chord, brick_count)

class Advanced(unittest.TestCase):
    def test_kuttaka_exhaustive(self):
        for a in range(1,31):
            for b in range(1,31):
                for c in range(-10,11):
                    if c%gcd(a,b):
                        with self.assertRaises(ValueError): kuttaka(a,b,c)
                        continue
                    s=kuttaka(a,b,c)
                    self.assertEqual(a*s.multiplier+c,b*s.quotient)
                    self.assertEqual(s.multiplier_step,b//gcd(a,b))
                    self.assertTrue(0<=s.multiplier<s.multiplier_step)
                    self.assertFalse(any((a*x+c)%b==0 for x in range(s.multiplier)))
    def test_lilavati_example(self):
        z=kuttaka(221,195,65)
        self.assertEqual((z.multiplier,z.quotient),(5,6))
        self.assertEqual(z.quotients,(1,7))
        self.assertEqual(z.ascent,((35,5),(40,35)))
    def test_chakravala(self):
        for D in range(2,501):
            if isqrt(D)**2==D: continue
            r=chakravala(D)
            self.assertEqual(r.solution.x**2-D*r.solution.y**2,1)
            self.assertGreater(r.solution.y,0)
            for s in r.states: self.assertEqual(s.x*s.x-D*s.y*s.y,s.k)
        self.assertEqual(chakravala(61).solution,State(1766319049,226153980,1))
        self.assertEqual(chakravala(67).solution,State(48842,5967,1))
    def test_chakravala_limits(self):
        with self.assertRaises(ValueError): chakravala(16)
        with self.assertRaises(RuntimeError): chakravala(61,0)
        self.assertEqual(bhavana(2,State(1,1,-1),State(1,1,-1)),State(3,2,1))
    def test_karani(self):
        self.assertEqual(add_roots(Karani(2),Karani(8)),(Karani(18),))
        self.assertEqual(add_roots(Karani(2),Karani(8,-1)),(Karani(2,-1),))
        self.assertEqual(add_roots(Karani(2),Karani(3)),(Karani(2),Karani(3)))
        self.assertEqual(Karani(2).multiply(Karani(8,-1)),Karani(16,-1))
        self.assertEqual(Karani(2).divide(Karani(8)),Karani(Fraction(1,4)))
        with self.assertRaises(ZeroDivisionError): Karani(2).divide(Karani(0))
        for a in range(1,20):
            for b in range(1,20):
                for sign in (-1,1):
                    s,c=square_pair(Karani(a),Karani(b,sign))
                    x,y=root_of_binomial_square(s,c)
                    self.assertEqual(square_pair(x,y),(s,c))
        with self.assertRaises(ValueError): root_of_binomial_square(2,Karani(2))
    def test_choices(self):
        for n in range(31):
            for r in range(n+2):
                self.assertEqual(choice_count(n,r),comb(n,r))
                self.assertEqual(arrangement_count(n,r),perm(n,r))
    def test_digit_arrangements(self):
        for digits in [(2,8),(3,9,8),(1,1,2,2),(5,5,5,4,8),(1,2,3,4,5,6)]:
            rows=set(permutations(digits))
            self.assertEqual(fixed_digit_count(digits),len(rows))
            self.assertEqual(fixed_digit_sum(digits),sum(int(''.join(map(str,r))) for r in rows))
        self.assertEqual(positive_digit_sum_count(13,5),495)
        for n in range(1,5):
            counts={}
            for row in product(range(1,10),repeat=n): counts[sum(row)]=counts.get(sum(row),0)+1
            for total in range(n,n+9): self.assertEqual(positive_digit_sum_count(total,n),counts[total])
        with self.assertRaises(ValueError): positive_digit_sum_count(14,5)
    def test_prosody(self):
        for n in range(13):
            rows=list(prastara(n))
            self.assertEqual(len(rows),pattern_count(n)); self.assertEqual(len(set(rows)),len(rows))
            counts=[0]*(n+1)
            for i,row in enumerate(rows,1):
                self.assertEqual(uddishta(row),i); self.assertEqual(nashta(n,i),row)
                counts[row.count('L')]+=1
            self.assertEqual(lagakriya(n),tuple(counts))
            self.assertEqual(adhvayoga(n),2*len(rows)-1)
        self.assertEqual(list(prastara(3)),['GGG','LGG','GLG','LLG','GGL','LGL','GLL','LLL'])
    def test_series(self):
        for r in range(-3,5):
            for n in range(31):
                self.assertEqual(geometric_power(r,n),r**n)
                self.assertEqual(geometric_sum(2,r,n),sum(2*r**i for i in range(n)))
        self.assertEqual(geometric_sum(2,3,7),2186)
        self.assertEqual(progression_first(105,7,3),6)
        self.assertEqual(progression_increment(105,7,6),3)
    def test_geometry(self):
        self.assertEqual(circle_measures(7,'sthula'),(22,Fraction(77,2),154,Fraction(539,3)))
        self.assertEqual(full_chord(10,1),Karani(36))
        self.assertEqual(diameter_from_chord(6,1),10)
        self.assertEqual(brick_count(40,3,Fraction(1,8)),960)

if __name__=='__main__': unittest.main()
