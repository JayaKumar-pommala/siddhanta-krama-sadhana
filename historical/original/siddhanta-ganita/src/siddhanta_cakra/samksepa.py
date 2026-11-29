"""SC27: exact word reduction and safe leading-state compression of SC25."""
import ctypes as C
from .ekikrta import Ekikrta
MODES={'scalar':0,'direct':1,'long_prefix':2,'direct_prefix':3,'native_power':4,'direct_power':5,'prefix_power':6,'all':7}
class Samksepa(Ekikrta):
    def __init__(self,limit=10000):
        super().__init__(limit)
        self.lib.sc27_batch.argtypes=[C.c_void_p,C.POINTER(C.c_uint64),C.c_size_t,C.c_int,C.POINTER(C.c_ubyte)]
        self.lib.sc27_batch.restype=C.c_int
        self.lib.sc27_trace_probe.argtypes=[C.c_uint64,C.c_uint,C.c_uint64,C.c_int];self.lib.sc27_trace_probe.restype=C.c_uint64
        self.lib.sc27_product_probe.argtypes=[C.c_uint64]*3;self.lib.sc27_product_probe.restype=C.c_uint64
        self.lib.sc27_power_probe.argtypes=[C.c_uint64,C.c_uint,C.c_int];self.lib.sc27_power_probe.restype=C.c_int
    def run_buffer(self,values,mode='direct'):
        p,n=self._buffer(values);out=(C.c_ubyte*n)()
        if n and not self.lib.sc27_batch(self.handle,p,n,MODES[mode],out):raise RuntimeError('SC27 failed')
        return bytes(out)
    def run(self,values,mode='direct'):return self.run_buffer(self.pack(values),mode)
