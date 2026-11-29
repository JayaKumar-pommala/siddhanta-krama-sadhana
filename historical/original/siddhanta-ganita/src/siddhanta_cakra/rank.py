"""SC32-R: exact arbitrary rank, derived quotient exclusion chart."""
import ctypes as C
from pathlib import Path
MAX_X=100_000_000_000
class Stats(C.Structure):
    _fields_=[(k,C.c_uint64) for k in ('calls','updates','local_tests','peak_cells')]
class Rank:
    def __init__(self):
        self.lib=C.CDLL(str(Path(__file__).resolve().parents[2]/'native/libscrank.so'))
        for name in ('count','nth','nth_secant'):
            f=getattr(self.lib,'sc32_rank_'+name);f.argtypes=[C.c_uint64,C.c_int,C.POINTER(C.c_uint64),C.POINTER(Stats)];f.restype=C.c_int
    def _run(self,name,n,wheel,stats):
        if type(n) is not int or not 0<=n<=MAX_X or (name.startswith('nth') and not n):raise ValueError('outside supported input range')
        if type(wheel) is not int or wheel not in (0,30,210,2310):raise ValueError('invalid wheel')
        out=C.c_uint64();s=Stats();m={0:0,30:1,210:2,2310:3}[wheel]
        if not getattr(self.lib,'sc32_rank_'+name)(n,m,C.byref(out),C.byref(s)):raise ValueError('result exceeds chart limit or allocation failed')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
    def count(self,x,wheel=210,stats=False):return self._run('count',x,wheel,stats)
    def nth(self,n,wheel=210,stats=False,strategy='secant'):
        if strategy not in ('secant','bracket'):raise ValueError('invalid search strategy')
        return self._run('nth_secant' if strategy=='secant' else 'nth',n,wheel,stats)
