"""SC32-R2-V6: retire high-chart cells after their last possible read."""
import ctypes as C
from .rank2_v5 import Rank2V5, StatsV5, MAX_X
MODES={'retire':0,'early_group':1,'last_reader':2,'last_reader_early':3,'word':4,'word_reciprocal':5,'word_retire':6,'word_all':7}
class StatsV6(C.Structure):
    _fields_=StatsV5._fields_+[(k,C.c_uint64) for k in ('retired_updates','lpf_marks','reciprocal_entries')]
class Rank2V6(Rank2V5):
    def __init__(self):
        super().__init__()
        for name in ('count','nth'):
            f=getattr(self.lib,'sc32_rank2_v6_'+name);f.argtypes=[C.c_uint64,C.c_int,C.c_int,C.POINTER(C.c_uint64),C.POINTER(StatsV6)];f.restype=C.c_int
        self.lib.sc32_rank2_v6_div_probe.argtypes=[C.c_uint64,C.c_uint32];self.lib.sc32_rank2_v6_div_probe.restype=C.c_uint64
    def _v6(self,name,n,wheel,stats,strategy):
        if type(n) is not int or not 0<=n<=MAX_X or (name=='nth' and n==0):raise ValueError('outside supported input range')
        if wheel is None:wheel=30 if n<1000 else 210 if n<100000 else 2310
        if type(wheel) is not int or wheel not in (30,210,2310,30030,510510):raise ValueError('invalid wheel')
        if strategy not in MODES:raise ValueError('invalid strategy')
        s=StatsV6();out=C.c_uint64()
        if not getattr(self.lib,'sc32_rank2_v6_'+name)(n,{30:1,210:2,2310:3,30030:4,510510:5}[wheel],MODES[strategy],C.byref(out),C.byref(s)):raise ValueError('result exceeds chart limit or allocation failed')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
    def nth(self,n,wheel=None,stats=False,strategy='auto'):
        if type(n) is not int or not 1<=n<=MAX_X:raise ValueError('outside supported input range')
        if strategy=='auto':
            if n<100000 and wheel in (None,30,210,2310):
                result=super().nth(n,wheel,stats,'tight')
                if stats:
                    value,counts=result
                    counts.update(retired_updates=0,lpf_marks=0,reciprocal_entries=0)
                    return value,counts
                return result
            strategy='word_all'
            if wheel is None:wheel=30030 if n>=500000000 else 2310
        return self._v6('nth',n,wheel,stats,strategy)
    def count(self,x,wheel=210,stats=False,strategy='word_all'):return self._v6('count',x,wheel,stats,strategy)
