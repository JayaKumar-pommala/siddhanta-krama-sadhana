"""SC32-R2-V14: sparse retirement, shared seed quotients, fixed-coordinate symmetry."""
import ctypes as C
from .rank2_v13 import Rank2V13, StatsV13, MAX_X
from .rank2_v12 import StatsV12
from .rank2_v11 import Rank2V11, SmallStats
class StatsV14(C.Structure):
    _fields_=StatsV12._fields_+[(k,C.c_uint64) for k in ('symmetric_terms','boundary_groups','diagonal_terms','retired_coordinates')]
class Rank2V14(Rank2V13):
    def __init__(self):
        super().__init__()
        for name in ('nth','count'):
            f=getattr(self.lib,'sc32_rank2_v14_'+name);f.argtypes=[C.c_void_p,C.c_uint64,C.c_int,C.POINTER(C.c_uint64),C.POINTER(StatsV14)];f.restype=C.c_int
        self.small14=self.lib.sc32_rank2_v14_small;self.small14.argtypes=[C.c_uint64,C.c_int,C.POINTER(SmallStats)];self.small14.restype=C.c_uint64
        self.lib.sc32_rank2_v14_small_count.argtypes=[C.c_uint32,C.c_int];self.lib.sc32_rank2_v14_small_count.restype=C.c_uint64
    def small_symmetric_count(self,x,wheel=30030):
        if type(x) is not int or not 0<=x<=4194304 or wheel not in (30,210,2310,30030):raise ValueError('outside small chart domain')
        return self.lib.sc32_rank2_v14_small_count(x,(30,210,2310,30030).index(wheel))
    def _v14(self,name,n,wheel,stats,extra,flags=0):
        if type(n) is not int or not 0<=n<=MAX_X or (name=='nth' and n==0) or type(extra) is not int or not 0<=extra<=3:raise ValueError('invalid argument')
        s=StatsV14() if stats else None;out=C.c_uint64();h=self.prepare(wheel)
        if not getattr(self.lib,'sc32_rank2_v14_'+name)(h,n,extra+4+flags,C.byref(out),C.byref(s) if stats else None):raise ValueError('outside rank domain')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
    def nth(self,n,wheel=None,stats=False,strategy='auto',extra=1):
        if type(n) is not int or not 1<=n<=MAX_X:raise ValueError('outside supported range')
        if strategy=='stable':
            if wheel is not None or n>100000:return Rank2V13.nth(self,n,wheel,stats,'auto',extra)
            strategy='small_symmetric'
        if (strategy=='small_symmetric' or (strategy=='auto' and wheel is None)) and n<=100000:
            s=SmallStats() if stats else None;p=self.small14(n,(30,210,2310,30030).index(wheel or 30030),C.byref(s) if stats else None)
            if p:return (p,{k:getattr(s,k) for k,_ in s._fields_}) if stats else p
            return Rank2V11.nth(self,n,stats=stats)
        if strategy=='auto':strategy='vector' if 100000000<=n<500000000 else 'quotient_cache'
        if strategy not in ('auto','sparse','group2','vector','quotient_cache','symmetric','symmetric_paired'):return super().nth(n,wheel,stats,strategy,extra)
        return self._v14('nth',n,wheel or (9699690 if n>=500000000 else 510510 if n>=10000000 else 30030),stats,extra,{'sparse':32,'group2':64,'quotient_cache':128,'symmetric_paired':16}.get(strategy,0))
    def count(self,x,wheel=None,stats=False,extra=1,strategy='auto'):
        if strategy=='auto' and not stats and wheel is None and x<=4194304:return self.small_symmetric_count(x,30030)
        wheel=wheel or (30030 if x<10**8 else 510510 if x<10**10 else 9699690)
        if strategy=='auto':strategy='quotient_cache'
        if strategy=='small_symmetric':return self.small_symmetric_count(x,wheel if wheel in (30,210,2310,30030) else 30030)
        if strategy=='small':return self.small_count(x,30030)
        return self._v14('count',x,wheel,stats,extra,{'sparse':32,'group2':64,'quotient_cache':128,'symmetric_paired':16}.get(strategy,0))
