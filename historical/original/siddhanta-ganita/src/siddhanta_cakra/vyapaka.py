"""SC29: exact intersection of existing power and quadratic order constraints."""
import ctypes as C
from .mula import Mula
MODES={'baseline':0,'smooth':1,'post':2,'shared':3}
COUNTS=('preclassified','power_calls','trace_calls','sc28_exact','eligible','power_witnesses','power_exact','trace_witnesses','trace_exact','joint_exact')
class Vyapaka(Mula):
    def __init__(self,limit=10000):
        super().__init__(limit)
        self.lib.sc29_batch.argtypes=[C.c_void_p,C.POINTER(C.c_uint64),C.c_size_t,C.c_int,C.POINTER(C.c_ubyte),C.POINTER(C.c_uint64)]
        self.lib.sc29_batch.restype=C.c_int
        self.lib.sc29_compose_probe.argtypes=[C.c_uint64]*3
        self.lib.sc29_compose_probe.restype=C.c_uint64
        self.lib.sc29_crt_probe.argtypes=[C.c_uint64]*3
        self.lib.sc29_crt_probe.restype=C.c_int
    def run_buffer(self,values,mode='smooth',stats=False):
        p,n=self._buffer(values);out=(C.c_ubyte*n)();c=(C.c_uint64*10)()
        if n and not self.lib.sc29_batch(self.handle,p,n,MODES[mode],out,c if stats else None):raise RuntimeError('SC29 failed')
        return (bytes(out),dict(zip(COUNTS,c))) if stats else bytes(out)
    def run(self,values,mode='smooth',stats=False):return self.run_buffer(self.pack(values),mode,stats)
