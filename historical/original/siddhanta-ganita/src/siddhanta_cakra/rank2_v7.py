"""V7: triangular late-row contraction, using exact low-chart states."""
import ctypes as C
from .rank2_v6 import Rank2V6,StatsV6,MAX_X
MODES={'tail':0,'grouped_tail':1,'word_tail':2,'divide_tail':3}
class StatsV7(C.Structure):
    _fields_=StatsV6._fields_+[(k,C.c_uint64) for k in ('tail_rows','tail_sources','tail_terms','tail_groups','tail_outputs')]
class Rank2V7(Rank2V6):
    def __init__(self):
        super().__init__()
        for name in ('count','nth'):
            f=getattr(self.lib,'sc32_rank2_v7_'+name);f.argtypes=[C.c_uint64,C.c_int,C.c_int,C.POINTER(C.c_uint64),C.POINTER(StatsV7)];f.restype=C.c_int
    def _v7(self,name,n,wheel,stats,strategy):
        if type(n) is not int or not 0<=n<=MAX_X or (name=='nth' and not n):raise ValueError('outside supported range')
        if wheel is None:wheel=30 if n<1000 else 210 if n<100000 else 30030 if n>=500000000 else 2310
        if type(wheel) is not int or wheel not in (30,210,2310,30030,510510):raise ValueError('invalid wheel')
        if strategy not in MODES:raise ValueError('invalid strategy')
        s=StatsV7();out=C.c_uint64()
        if not getattr(self.lib,'sc32_rank2_v7_'+name)(n,{30:1,210:2,2310:3,30030:4,510510:5}[wheel],MODES[strategy],C.byref(out),C.byref(s)):raise ValueError('result exceeds chart limit or allocation failed')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
    def nth(self,n,wheel=None,stats=False,strategy='auto'):
        if strategy=='auto':
            if type(n) is not int or not 1<=n<=MAX_X:raise ValueError('outside supported range')
            if n<100000:
                result=super().nth(n,wheel,stats)
                if stats:
                    value,counts=result
                    counts.update({k:0 for k in ('tail_rows','tail_sources','tail_terms','tail_groups','tail_outputs')})
                    return value,counts
                return result
            strategy='word_tail'
        return self._v7('nth',n,wheel,stats,strategy)
    def count(self,x,wheel=2310,stats=False,strategy='tail'):return self._v7('count',x,wheel,stats,strategy)
