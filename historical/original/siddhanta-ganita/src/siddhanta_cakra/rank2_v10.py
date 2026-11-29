"""V10: shared quotient transformations and experimental paired divisor rows."""
import ctypes as C
from .rank2_v9 import Rank2V9,StatsV9,MAX_X
class StatsV10(C.Structure):
    _fields_=StatsV9._fields_+[(k,C.c_uint64) for k in ('shared_terms','paired_rows','paired_cells','transform_cells','paired_sources')]
class Rank2V10(Rank2V9):
    def __init__(self):
        super().__init__()
        for name in ('count','nth'):
            f=getattr(self.lib,'sc32_rank2_v10_'+name);f.argtypes=[C.c_void_p,C.c_uint64,C.c_int,C.POINTER(C.c_uint64),C.POINTER(StatsV10)];f.restype=C.c_int
    def _v10(self,name,n,wheel,extra,stats,window,kernel):
        if type(n) is not int or not 0<=n<=MAX_X or (name=='nth' and not n):raise ValueError('outside supported range')
        if type(extra) is not int or not 0<=extra<=3 or kernel not in (0,1,2,3,5,7,10,15):raise ValueError('invalid profile')
        s=StatsV10();out=C.c_uint64();h=self.prepare(wheel)
        if not getattr(self.lib,'sc32_rank2_v10_'+name)(h,n,extra+4*bool(window)+8*kernel,C.byref(out),C.byref(s)):raise ValueError('outside rank limit or allocation failed')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
    def nth(self,n,wheel=None,stats=False,strategy='auto',extra=1):
        if strategy not in ('shared','paired','combined','control','auto','shared_direct','combined_direct','guarded_pair','guarded_combined'):raise ValueError('invalid V10 strategy')
        if type(n) is not int or not 1<=n<=MAX_X:raise ValueError('outside supported range')
        if strategy=='auto':
            if wheel is None and (n<1000000 or n>=500000000):return super().nth(n,stats=stats)
            strategy='combined_direct' if n<10000000 else 'paired' if n<100000000 else 'shared_direct'
        if wheel is None and n<1000000:return super().nth(n,stats=stats)
        if wheel is None:wheel=9699690 if n>=500000000 else 510510 if n>=10000000 else 30030
        return self._v10('nth',n,wheel,extra,stats,True,{'shared':1,'paired':2,'combined':3,'control':0,'auto':1,'shared_direct':5,'combined_direct':7,'guarded_pair':10,'guarded_combined':15}[strategy])
    def count(self,x,wheel=9699690,stats=False,extra=1,window=True,strategy='shared'):
        return self._v10('count',x,wheel,extra,stats,window,{'shared':1,'paired':2,'combined':3,'control':0,'auto':1,'shared_direct':5,'combined_direct':7,'guarded_pair':10,'guarded_combined':15}[strategy])
