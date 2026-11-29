"""SC32-R2-V3: grouped high corrections and query-local low-row snapshots."""
import ctypes as C
from .rank2_v2 import Rank2V2, StatsV2, MAX_X
class StatsV3(C.Structure):
    _fields_=StatsV2._fields_+[(k,C.c_uint64) for k in ('group_runs','group_cells','reused_cells','snapshot_cells')]
class Rank2V3(Rank2V2):
    def __init__(self):
        super().__init__()
        for name in ('count','nth'):
            f=getattr(self.lib,'sc32_rank2_v3_'+name);f.argtypes=[C.c_uint64,C.c_int,C.c_int,C.POINTER(C.c_uint64),C.POINTER(StatsV3)];f.restype=C.c_int
    def _v3(self,name,n,wheel,strategy,stats):
        if type(n) is not int or not 0<=n<=MAX_X or (name=='nth' and not n):raise ValueError('outside supported input range')
        if type(wheel) is not int or wheel not in (30,210,2310):raise ValueError('invalid wheel')
        if strategy not in ('control','grouped','snapshots','combined','grouped_early','combined_early','grouped_late','combined_late'):raise ValueError('invalid strategy')
        s=StatsV3();out=C.c_uint64()
        if not getattr(self.lib,'sc32_rank2_v3_'+name)(n,{30:1,210:2,2310:3}[wheel],{'control':0,'grouped':1,'snapshots':2,'combined':3,'grouped_early':5,'combined_early':7,'grouped_late':9,'combined_late':11}[strategy],C.byref(out),C.byref(s)):raise ValueError('result exceeds chart limit or allocation failed')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
    def count(self,x,wheel=210,stats=False,strategy='grouped_late'):return self._v3('count',x,wheel,strategy,stats)
    def nth(self,n,wheel=None,stats=False,strategy='grouped_late'):
        if type(n) is not int:raise ValueError('outside supported input range')
        if wheel is None:wheel=30 if n<1000 else 210 if n<100000 else 2310
        return self._v3('nth',n,wheel,strategy,stats)
