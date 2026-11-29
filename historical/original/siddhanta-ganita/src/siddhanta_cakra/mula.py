"""SC28: existing-state order bounds; single-direction modes are diagnostics only."""
import ctypes as C
from .samksepa import Samksepa
MODES={'direct':0,'power_audit':1,'trace_audit':2,'order':3,'joint':4,'joint_order':5}
class Mula(Samksepa):
    def __init__(self,limit=10000):
        super().__init__(limit)
        self.lib.sc28_batch.argtypes=[C.c_void_p,C.POINTER(C.c_uint64),C.c_size_t,C.c_int,C.POINTER(C.c_ubyte),C.POINTER(C.c_uint64)]
        self.lib.sc28_batch.restype=C.c_int
    def run_buffer(self,values,mode='order',stats=False):
        p,n=self._buffer(values);out=(C.c_ubyte*n)();c=(C.c_uint64*6)()
        if n and not self.lib.sc28_batch(self.handle,p,n,MODES[mode],out,c if stats else None):raise RuntimeError('SC28 failed')
        return (bytes(out),dict(zip(('preclassified','power_calls','trace_calls','power_exact','trace_exact','joint_calls'),c))) if stats else bytes(out)
    def run(self,values,mode='order',stats=False):return self.run_buffer(self.pack(values),mode,stats)
