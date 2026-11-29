"""SC32: consolidated remaining-witness determination; modern controls separate."""
import ctypes as C
from .sammiti import Sammiti
from .abheda import COUNTS
MODES32={'pruned':0,'radical':1,'selective':2}
class Purna(Sammiti):
    def __init__(self,limit=10000):
        super().__init__(limit)
        self.lib.sc32_batch.argtypes=self.lib.sc31_batch.argtypes
        self.lib.sc32_batch.restype=C.c_int
    def run_buffer(self,values,mode='selective',stats=False):
        if mode not in MODES32:return super().run_buffer(values,mode,stats)
        p,n=self._buffer(values);out=(C.c_ubyte*n)();c=(C.c_uint64*13)()
        if n and not self.lib.sc32_batch(self.handle,p,n,MODES32[mode],out,c if stats else None):raise RuntimeError('SC32 failed')
        return (bytes(out),dict(zip(COUNTS+('pair_bound_exact',),c))) if stats else bytes(out)
    def run(self,values,mode='selective',stats=False):return self.run_buffer(self.pack(values),mode,stats)
