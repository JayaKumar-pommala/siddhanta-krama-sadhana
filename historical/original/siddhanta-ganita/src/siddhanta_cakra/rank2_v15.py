"""SC-32-R2-V15: exact backward high-state dependency closure."""
import ctypes as C
from .rank2_v14 import Rank2V14, StatsV14, MAX_X
class StatsV15(C.Structure):
    _fields_=StatsV14._fields_+[(k,C.c_uint64) for k in ('roots','dependencies','omitted_seeds','dependency_scans','basis_marks','early_rows')]
class Rank2V15(Rank2V14):
    def __init__(self):
        super().__init__()
        for name in ('count','nth'):
            f=getattr(self.lib,'sc32_rank2_v15_'+name)
            f.argtypes=[C.c_void_p,C.c_uint64,C.c_int,C.POINTER(C.c_uint64),C.POINTER(StatsV15)];f.restype=C.c_int
    def _v15(self,name,n,wheel,stats,extra,flags=0):
        if type(n) is not int or not 0<=n<=MAX_X or (name=='nth' and n==0) or type(extra) is not int or not 0<=extra<=3:raise ValueError('invalid argument')
        s=StatsV15() if stats else None;out=C.c_uint64();h=self.prepare(wheel)
        if not getattr(self.lib,'sc32_rank2_v15_'+name)(h,n,extra+4+flags,C.byref(out),C.byref(s) if stats else None):raise ValueError('outside rank domain')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
    def nth(self,n,wheel=None,stats=False,strategy='stable',extra=1):
        if strategy not in ('reverse','reverse_bitmap','reverse_cached','reverse_bitmap_cached'):return super().nth(n,wheel,stats,strategy,extra)
        if type(n) is not int or not 1<=n<=MAX_X:raise ValueError('invalid rank')
        return self._v15('nth',n,wheel or (9699690 if n>=500000000 else 510510 if n>=10000000 else 30030),stats,extra,{'reverse_bitmap':16,'reverse_cached':128,'reverse_bitmap_cached':144}.get(strategy,0))
    def count(self,x,wheel=None,stats=False,extra=1,strategy='auto'):
        if strategy not in ('reverse','reverse_bitmap','reverse_cached','reverse_bitmap_cached'):return super().count(x,wheel,stats,extra,strategy)
        return self._v15('count',x,wheel or (30030 if x<10**8 else 510510 if x<10**10 else 9699690),stats,extra,{'reverse_bitmap':16,'reverse_cached':128,'reverse_bitmap_cached':144}.get(strategy,0))
