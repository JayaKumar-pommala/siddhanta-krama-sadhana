"""V12 primary-only counting chart; exact V9 fallback on failed repair."""
import ctypes as C
from .rank2_v11 import Rank2V11,MAX_X
from .rank2_v9 import StatsV9
class StatsV12(C.Structure):
    _fields_=StatsV9._fields_+[(k,C.c_uint64) for k in ('fallback_calls','discarded_anchor')]
class Rank2V12(Rank2V11):
    def __init__(self):
        super().__init__()
        for name in ('nth','count'):
            f=getattr(self.lib,'sc32_rank2_v12_'+name);f.argtypes=[C.c_void_p,C.c_uint64,C.c_int,C.POINTER(C.c_uint64),C.POINTER(StatsV12)];f.restype=C.c_int
    def _v12(self,name,n,wheel,stats,extra,primary,paired=False):
        if type(n) is not int or not 0<=n<=MAX_X or (name=='nth' and n==0) or type(extra) is not int or not 0<=extra<=3:raise ValueError('invalid argument')
        s=StatsV12() if stats else None;out=C.c_uint64();h=self.prepare(wheel)
        if not getattr(self.lib,'sc32_rank2_v12_'+name)(h,n,extra+4+8*primary+16*paired,C.byref(out),C.byref(s) if stats else None):raise ValueError('outside rank domain')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
    def nth(self,n,wheel=None,stats=False,strategy='auto',extra=1):
        if type(n) is not int or not 1<=n<=MAX_X:raise ValueError('outside supported range')
        if strategy=='auto' and wheel is None:
            if n<10000000 or 100000000<=n<500000000:return super().nth(n,stats=stats)
            strategy='paired_primary' if n<100000000 else 'primary'
        if strategy not in ('auto','primary','tail','paired_primary'):return super().nth(n,wheel,stats,strategy,extra)
        return self._v12('nth',n,wheel or (9699690 if n>=500000000 else 510510 if n>=10000000 else 30030),stats,extra,strategy!='tail' and not (strategy=='auto' and n>=500000000),strategy=='paired_primary')
    def count(self,x,wheel=9699690,stats=False,extra=1,strategy='primary'):
        return self._v12('count',x,wheel,stats,extra,strategy!='tail',strategy=='paired_primary')
