"""SC32-R2-V2: query-local invariant coordinate reuse and compact odd index map."""
import ctypes as C
from .rank2_v1 import Rank2V1, Stats2, MAX_X
class StatsV2(C.Structure):
    _fields_=Stats2._fields_+[(k,C.c_uint64) for k in ('map_positions','map_reused')]
class Rank2V2(Rank2V1):
    def __init__(self):
        super().__init__()
        for name in ('count','nth'):
            f=getattr(self.lib,'sc32_rank2_v2_'+name);f.argtypes=[C.c_uint64,C.c_int,C.c_int,C.POINTER(C.c_uint64),C.POINTER(StatsV2)];f.restype=C.c_int
    def _v2(self,name,n,wheel,profile,stats):
        if type(n) is not int or not 0<=n<=MAX_X or name=='nth' and not n:raise ValueError('outside supported input range')
        if type(wheel) is not int or wheel not in (30,210,2310):raise ValueError('invalid wheel')
        out=C.c_uint64();s=StatsV2()
        if not getattr(self.lib,'sc32_rank2_v2_'+name)(n,{30:1,210:2,2310:3}[wheel],profile,C.byref(out),C.byref(s)):raise ValueError('result exceeds chart limit or allocation failed')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
    def count(self,x,wheel=210,stats=False,compact=True):return self._v2('count',x,wheel,int(compact),stats)
    def nth(self,n,wheel=None,stats=False,strategy='compact'):
        if strategy not in ('reuse','compact','wide','adaptive','tight','tight_wide','tight_adaptive','balanced','balanced_tight'):raise ValueError('invalid strategy')
        if type(n) is not int:raise ValueError('outside supported input range')
        if wheel is None:wheel=30 if n<1000 else 210 if n<100000 else 2310
        return self._v2('nth',n,wheel,{'reuse':0,'compact':1,'wide':2,'adaptive':3,'tight':4,'tight_wide':5,'tight_adaptive':6,'balanced':7,'balanced_tight':8}[strategy],stats)
