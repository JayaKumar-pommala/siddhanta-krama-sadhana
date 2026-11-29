"""V11: fixed-size small-rank chart and optional dense correction stream."""
import ctypes as C
from .rank2_v10 import Rank2V10,MAX_X
from .rank2_v9 import StatsV9
SMALL_MODES={'small30':0,'small210':1,'small2310':2,'small30030':3,'fast30':4,'fast210':5,'fast2310':6,'fast30030':7,'mark30':12,'mark210':13,'mark2310':14,'mark30030':15}
class SmallStats(C.Structure):
    _fields_=[(k,C.c_uint64) for k in ('calls','updates','local_tests','initial_x','initial_count','one_chart','peak_bytes','small_route','fallback')]
class Rank2V11(Rank2V10):
    def __init__(self):
        super().__init__();f=self.lib.sc32_rank2_v11_small;f.argtypes=[C.c_uint64,C.c_int,C.POINTER(SmallStats)];f.restype=C.c_uint64;self.small=f
        f=self.lib.sc32_rank2_v11_small_count;f.argtypes=[C.c_uint32,C.c_int];f.restype=C.c_uint64
        for name in ('nth','count'):
            f=getattr(self.lib,'sc32_rank2_v11_stream_'+name);f.argtypes=[C.c_void_p,C.c_uint64,C.c_int,C.POINTER(C.c_uint64),C.POINTER(StatsV9)];f.restype=C.c_int
    def _stream(self,name,n,wheel,stats,extra):
        s=StatsV9();out=C.c_uint64();h=self.prepare(wheel)
        if not getattr(self.lib,'sc32_rank2_v11_stream_'+name)(h,n,extra+4,C.byref(out),C.byref(s) if stats else None):raise ValueError('outside chart limit')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
    def nth(self,n,wheel=None,stats=False,strategy='auto',extra=1):
        if type(n) is not int or not 1<=n<=MAX_X:raise ValueError('outside supported range')
        modes=SMALL_MODES
        if wheel is None and n<=100000 and (strategy=='auto' or strategy in modes):
            mode=modes.get(strategy,5 if n<1000 else 15);s=SmallStats() if stats else None
            p=self.small(n,mode,C.byref(s) if stats else None)
            if p:return (p,{k:getattr(s,k) for k,_ in s._fields_}) if stats else p
            v=super().nth(n,stats=stats)
            if stats:v[1]['fallback']=1
            return v
        if strategy=='stream':
            if type(extra) is not int or not 0<=extra<=3:raise ValueError('invalid virtual rows')
            return self._stream('nth',n,wheel or (9699690 if n>=500000000 else 510510 if n>=10000000 else 30030),stats,extra)
        return super().nth(n,wheel,stats,'auto' if strategy in modes else strategy,extra)
    def small_count(self,x,wheel=2310,fast=True):
        if type(x) is not int or not 0<=x<=4194304 or wheel not in (30,210,2310,30030):raise ValueError('outside small chart domain')
        return self.lib.sc32_rank2_v11_small_count(x,(30,210,2310,30030).index(wheel)+4*bool(fast))
    def count(self,x,wheel=9699690,stats=False,extra=1,window=True,strategy='shared'):
        if strategy=='stream':
            if type(x) is not int or not 0<=x<=MAX_X or type(extra) is not int or not 0<=extra<=3:raise ValueError('invalid input')
            return self._stream('count',x,wheel,stats,extra)
        return super().count(x,wheel,stats,extra,window,strategy)
