"""SC-32-R2-V16: bidirectional lifetime contraction."""
import ctypes as C
from .rank2_v15 import Rank2V15, StatsV15, MAX_X
class StatsV16(C.Structure):
    _fields_=StatsV15._fields_
class Rank2V16(Rank2V15):
    def __init__(self):
        super().__init__()
        for name in ('count','nth'):
            f=getattr(self.lib,'sc32_rank2_v16_'+name)
            f.argtypes=[C.c_void_p,C.c_uint64,C.c_int,C.POINTER(C.c_uint64),C.POINTER(StatsV16)];f.restype=C.c_int
    def _v16(self,name,n,wheel,stats,extra,flags=0):
        if type(n) is not int or not 0<=n<=MAX_X or (name=='nth' and n==0) or type(extra) is not int or not 0<=extra<=3:raise ValueError('invalid argument')
        s=StatsV16() if stats else None;out=C.c_uint64();h=self.prepare(wheel)
        if not getattr(self.lib,'sc32_rank2_v16_'+name)(h,n,extra+4+flags,C.byref(out),C.byref(s) if stats else None):raise ValueError('outside rank domain')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
    def nth(self,n,wheel=None,stats=False,strategy='stable',extra=1):
        if strategy not in ('bidirectional','bidirectional_envelope','bidirectional_grouped','bidirectional_uncached','bidirectional_split'):return super().nth(n,wheel,stats,strategy,extra)
        if type(n) is not int or not 1<=n<=MAX_X:raise ValueError('invalid rank')
        return self._v16('nth',n,wheel or (9699690 if n>=500000000 else 510510 if n>=10000000 else 30030),stats,extra,{'bidirectional':128,'bidirectional_envelope':160,'bidirectional_grouped':192,'bidirectional_uncached':0,'bidirectional_split':144}[strategy])
    def count(self,x,wheel=None,stats=False,extra=1,strategy='auto'):
        if strategy not in ('bidirectional','bidirectional_envelope','bidirectional_grouped','bidirectional_uncached','bidirectional_split'):return super().count(x,wheel,stats,extra,strategy)
        return self._v16('count',x,wheel or (30030 if x<10**8 else 510510 if x<10**10 else 9699690),stats,extra,{'bidirectional':128,'bidirectional_envelope':160,'bidirectional_grouped':192,'bidirectional_uncached':0,'bidirectional_split':144}[strategy])
