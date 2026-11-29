"""SC32-R2: wheel-coprime quotient closure, bounded rank correction."""
import ctypes as C
from .rank import Rank, MAX_X
class Stats2(C.Structure):
    _fields_=[(k,C.c_uint64) for k in ('calls','updates','local_tests','peak_cells','local_span','local_marks','peak_bytes','local_attempts')]
class Rank2V1(Rank):
    def __init__(self):
        super().__init__()
        self.lib.sc32_rank2_v1_count.argtypes=[C.c_uint64,C.c_int,C.POINTER(C.c_uint64),C.POINTER(Stats2)];self.lib.sc32_rank2_v1_count.restype=C.c_int
        self.lib.sc32_rank2_v1_nth.argtypes=[C.c_uint64,C.c_int,C.c_int,C.POINTER(C.c_uint64),C.POINTER(Stats2)];self.lib.sc32_rank2_v1_nth.restype=C.c_int
    def _run2(self,name,n,wheel,stats,profile=None):
        if type(n) is not int or not 0<=n<=MAX_X or name=='nth' and not n:raise ValueError('outside supported input range')
        if type(wheel) is not int or wheel not in (30,210,2310):raise ValueError('invalid wheel')
        out=C.c_uint64();s=Stats2();args=[n,{30:1,210:2,2310:3}[wheel]]
        if profile is not None:args.append({'compressed':0,'local':1,'wide':2,'guided':3}[profile])
        if not getattr(self.lib,'sc32_rank2_v1_'+name)(*args,C.byref(out),C.byref(s)):raise ValueError('result exceeds chart limit or allocation failed')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
    def count(self,x,wheel=210,stats=False):return self._run2('count',x,wheel,stats)
    def nth(self,n,wheel=None,stats=False,strategy='guided'):
        if strategy not in ('compressed','local','wide','guided'):raise ValueError('invalid strategy')
        if wheel is None:
            if type(n) is not int:raise ValueError('outside supported input range')
            wheel=30 if n<1000 else 210 if n<100000 else 2310
        return self._run2('nth',n,wheel,stats,strategy)
