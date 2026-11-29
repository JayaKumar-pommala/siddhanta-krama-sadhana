"""SC32-R2-V5: chart-calibrated scheduling; exact chart and local correction."""
import ctypes as C
from .rank2_v4 import Rank2V4, StatsV4, MAX_X
MODES={'calibrated':0,'tight':1,'wide':2}
class StatsV5(C.Structure):
    _fields_=StatsV4._fields_+[(k,C.c_uint64) for k in ('calibrated','initial_x','initial_count','one_chart')]
class Rank2V5(Rank2V4):
    def __init__(self):
        super().__init__();f=self.lib.sc32_rank2_v5_nth;f.argtypes=[C.c_uint64,C.c_int,C.c_int,C.POINTER(C.c_uint64),C.POINTER(StatsV5)];f.restype=C.c_int
    def nth(self,n,wheel=None,stats=False,strategy='tight'):
        if type(n) is not int or not 1<=n<=MAX_X:raise ValueError('outside supported input range')
        if wheel is None:wheel=30 if n<1000 else 210 if n<100000 else 2310
        if type(wheel) is not int or wheel not in (30,210,2310):raise ValueError('invalid wheel')
        if strategy not in MODES:raise ValueError('invalid strategy')
        s=StatsV5();out=C.c_uint64()
        if not self.lib.sc32_rank2_v5_nth(n,{30:1,210:2,2310:3}[wheel],MODES[strategy],C.byref(out),C.byref(s)):raise ValueError('result exceeds chart limit or allocation failed')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
