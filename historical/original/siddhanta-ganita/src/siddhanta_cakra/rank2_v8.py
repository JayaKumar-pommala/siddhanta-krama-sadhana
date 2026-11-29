"""V8: folded early exclusion rows in reusable compact periodic wheels."""
import ctypes as C
from .rank2_v7 import Rank2V7,StatsV7,MAX_X
WHEELS={30:1,210:2,2310:3,30030:4,510510:5,9699690:6}
class StatsV8(C.Structure):
    _fields_=StatsV7._fields_+[(k,C.c_uint64) for k in ('seed_cells','wheel_rows','wheel_bytes')]
class Rank2V8(Rank2V7):
    def __init__(self):
        super().__init__();self.handles={}
        self.lib.sc32_rank2_v8_init.argtypes=[C.c_int];self.lib.sc32_rank2_v8_init.restype=C.c_void_p
        self.lib.sc32_rank2_v8_free.argtypes=[C.c_void_p];self.lib.sc32_rank2_v8_free.restype=None
        for name in ('count','nth'):
            f=getattr(self.lib,'sc32_rank2_v8_'+name);f.argtypes=[C.c_void_p,C.c_uint64,C.c_int,C.POINTER(C.c_uint64),C.POINTER(StatsV8)];f.restype=C.c_int
        self.lib.sc32_rank2_v8_wheel_probe.argtypes=[C.c_void_p,C.c_uint64];self.lib.sc32_rank2_v8_wheel_probe.restype=C.c_uint64
        self.lib.sc32_rank2_v8_wheel_bytes.argtypes=[C.c_void_p];self.lib.sc32_rank2_v8_wheel_bytes.restype=C.c_uint64
    def prepare(self,wheel):
        if type(wheel) is not int or wheel not in WHEELS:raise ValueError('invalid wheel')
        if wheel not in self.handles:
            p=self.lib.sc32_rank2_v8_init(WHEELS[wheel])
            if not p:raise MemoryError('wheel allocation failed')
            self.handles[wheel]=p
        return self.handles[wheel]
    def close(self):
        for p in getattr(self,'handles',{}).values():self.lib.sc32_rank2_v8_free(p)
        if hasattr(self,'handles'):self.handles.clear()
    def __del__(self):self.close()
    def _v8(self,name,n,wheel,stats):
        if type(n) is not int or not 0<=n<=MAX_X or (name=='nth' and not n):raise ValueError('outside supported range')
        h=self.prepare(wheel);s=StatsV8();out=C.c_uint64()
        if not getattr(self.lib,'sc32_rank2_v8_'+name)(h,n,2,C.byref(out),C.byref(s)):raise ValueError('result exceeds chart limit or allocation failed')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
    def nth(self,n,wheel=None,stats=False,strategy='auto'):
        if type(n) is not int or not 1<=n<=MAX_X:raise ValueError('outside supported range')
        if strategy not in ('auto','folded'):raise ValueError('invalid strategy')
        if wheel is None:
            if strategy=='auto' and n<1000:
                result=super().nth(n,stats=stats)
                if stats:
                    p,s=result;s.update(seed_cells=0,wheel_rows=0,wheel_bytes=0);return p,s
                return result
            wheel=9699690 if n>=500000000 else 510510 if n>=10000000 else 30030 if n>=1000 else 210
        return self._v8('nth',n,wheel,stats)
    def count(self,x,wheel=30030,stats=False):return self._v8('count',x,wheel,stats)
