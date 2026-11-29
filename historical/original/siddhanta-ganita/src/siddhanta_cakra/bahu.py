"""SC26 batch chart: unchanged SC25 fixed predicates with cross-input reuse."""
import ctypes as C
from .ekikrta import Ekikrta
MODES={'scalar':0,'adjacent':1,'cache':2,'progression':3,'adaptive':4,'staged':5,'progression_bits':6,'group':7}
class Bahu(Ekikrta):
    def __init__(self,limit=10000):
        super().__init__(limit)
        self.lib.sc26_batch.argtypes=[C.c_void_p,C.POINTER(C.c_uint64),C.c_size_t,C.c_int,C.POINTER(C.c_ubyte)];self.lib.sc26_batch.restype=C.c_int
        self.lib.sc26_hit_probe.argtypes=[C.c_uint64,C.c_uint64,C.c_uint];self.lib.sc26_hit_probe.restype=C.c_int
    def run_buffer(self,values,mode='group'):
        p,n=self._buffer(values);out=(C.c_ubyte*n)()
        if n and not self.lib.sc26_batch(self.handle,p,n,MODES[mode],out):raise RuntimeError('batch chart failed')
        return bytes(out)
    def run(self,values,mode='group'):return self.run_buffer(self.pack(values),mode)
