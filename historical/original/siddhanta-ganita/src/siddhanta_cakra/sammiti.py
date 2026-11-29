"""SC31: complementary-factor chart; exact only when all positions excluded."""
import ctypes as C
from .abheda_reference import Reference
from .abheda import COUNTS
MODES31={'symmetry':0,'positions':1,'remaining':2}
class Sammiti(Reference):
    def __init__(self,limit=10000):
        super().__init__(limit)
        self.lib.sc31_batch.argtypes=[C.c_void_p,C.POINTER(C.c_uint64),C.c_size_t,C.c_int,C.POINTER(C.c_ubyte),C.POINTER(C.c_uint64)]
        self.lib.sc31_batch.restype=C.c_int
        self.lib.sc31_exclusion_probe.argtypes=[C.c_uint64,C.c_uint64,C.c_uint64,C.c_int,C.c_uint]
        self.lib.sc31_exclusion_probe.restype=C.c_int
    def run_buffer(self,values,mode='symmetry',stats=False):
        if mode not in MODES31:return super().run_buffer(values,mode,stats)
        p,n=self._buffer(values);out=(C.c_ubyte*n)();c=(C.c_uint64*13)()
        if n and not self.lib.sc31_batch(self.handle,p,n,MODES31[mode],out,c if stats else None):raise RuntimeError('SC31 failed')
        return (bytes(out),dict(zip(COUNTS+('pair_bound_exact',),c))) if stats else bytes(out)
    def run(self,values,mode='symmetry',stats=False):return self.run_buffer(self.pack(values),mode,stats)
