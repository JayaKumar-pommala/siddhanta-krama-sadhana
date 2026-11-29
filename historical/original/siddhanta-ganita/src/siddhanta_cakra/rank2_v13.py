"""SC32-R2-V13: complementary late triple-count symmetry; previous paths preserved."""
import ctypes as C
from .rank2_v12 import Rank2V12, StatsV12, MAX_X
from .rank2_v11 import Rank2V11
class StatsV13(C.Structure):
    _fields_=StatsV12._fields_+[(k,C.c_uint64) for k in ('symmetric_terms','boundary_groups','diagonal_terms')]
class Rank2V13(Rank2V12):
    def __init__(self):
        super().__init__()
        for name in ('nth','count'):
            f=getattr(self.lib,'sc32_rank2_v13_'+name);f.argtypes=[C.c_void_p,C.c_uint64,C.c_int,C.POINTER(C.c_uint64),C.POINTER(StatsV13)];f.restype=C.c_int
    def _v13(self,name,n,wheel,stats,extra,paired=False):
        if type(n) is not int or not 0<=n<=MAX_X or (name=='nth' and n==0) or type(extra) is not int or not 0<=extra<=3:raise ValueError('invalid argument')
        s=StatsV13() if stats else None;out=C.c_uint64();h=self.prepare(wheel)
        if not getattr(self.lib,'sc32_rank2_v13_'+name)(h,n,extra+4+16*paired,C.byref(out),C.byref(s) if stats else None):raise ValueError('outside rank domain')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
    def nth(self,n,wheel=None,stats=False,strategy='auto',extra=1):
        if type(n) is not int or not 1<=n<=MAX_X:raise ValueError('outside supported range')
        if strategy=='auto' and wheel is None and n<100000:return Rank2V11.nth(self,n,stats=stats)
        if strategy not in ('auto','symmetric','symmetric_paired'):return super().nth(n,wheel,stats,strategy,extra)
        return self._v13('nth',n,wheel or (9699690 if n>=500000000 else 510510 if n>=10000000 else 30030),stats,extra,strategy=='symmetric_paired')
    def count(self,x,wheel=9699690,stats=False,extra=1,strategy='symmetric'):
        if strategy=='small':return self.small_count(x,30030)
        return self._v13('count',x,wheel,stats,extra,strategy=='symmetric_paired')
