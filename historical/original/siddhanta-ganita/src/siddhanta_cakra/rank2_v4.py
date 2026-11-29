"""SC32-R2-V4: query-local exact high-chart rank anchors."""
import ctypes as C
from .rank2_v3 import Rank2V3, StatsV3, MAX_X
MODES={'anchor':0,'pilot':1,'pilot4':2,'pilot4_tight':3,'pilot_half':4,'pilot_eighth':5,'pilot_32':6,'pilot_128':7}
class StatsV4(C.Structure):
    _fields_=StatsV3._fields_+[(k,C.c_uint64) for k in ('anchors_used','predict_calls','anchor_probes','anchor_repairs')]
class Rank2V4(Rank2V3):
    def __init__(self):
        super().__init__()
        f=self.lib.sc32_rank2_v4_nth;f.argtypes=[C.c_uint64,C.c_int,C.c_int,C.POINTER(C.c_uint64),C.POINTER(StatsV4)];f.restype=C.c_int
    def nth(self,n,wheel=None,stats=False,strategy='anchor'):
        if type(n) is not int or not 1<=n<=MAX_X:raise ValueError('outside supported input range')
        if wheel is None:wheel=30 if n<1000 else 210 if n<100000 else 2310
        if type(wheel) is not int or wheel not in (30,210,2310):raise ValueError('invalid wheel')
        if strategy not in MODES:raise ValueError('invalid strategy')
        s=StatsV4();out=C.c_uint64()
        if not self.lib.sc32_rank2_v4_nth(n,{30:1,210:2,2310:3}[wheel],MODES[strategy],C.byref(out),C.byref(s)):raise ValueError('result exceeds chart limit or allocation failed')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
