from math import gcd,isqrt
import mpmath as mp
from src.prime_expanded_elliptic import CM2,CM1

def coeffs(D,prec):
 with mp.workdps(prec):
  js=[]
  for a in range(1,isqrt(-D//3)+1):
   for b in range(-a,a+1):
    c,r=divmod(b*b-D,4*a)
    if r or c<a or gcd(gcd(a,b),c)!=1 or ((abs(b)==a or a==c) and b<0):continue
    q=mp.exp(mp.pi*mp.j*(-b+mp.j*mp.sqrt(-D))/a)
    E=1+240*sum(mp.mpf(sum(d**3 for d in range(1,k+1) if k%d==0))*q**k for k in range(1,100))
    j=E**3/(q*mp.fprod((1-q**k)**24 for k in range(1,100)));js.append(j)
  cs=[mp.mpc(1)]
  for j in js:
   out=[mp.mpc(0)]*(len(cs)+1)
   for i,c in enumerate(cs):out[i]-=j*c;out[i+1]+=c
   cs=out
  assert all(abs(c-mp.nint(c.real))<mp.mpf('1e-30') for c in cs),(D,cs)
  return tuple(int(mp.nint(c.real)) for c in cs)
for d,a,b in CM2:
 c=coeffs(d,90);assert c==coeffs(d,120)
 assert c==(b,a,1),(d,c,a,b)
for d,j in CM1.items():assert coeffs(d,90)==coeffs(d,120)==(-j,1),d
print("All 42 coefficient sets match independent numerical reconstruction at 90 and 120 decimal digits (validation only).")
