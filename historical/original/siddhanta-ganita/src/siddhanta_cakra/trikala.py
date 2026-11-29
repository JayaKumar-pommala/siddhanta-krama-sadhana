"""SC22 state propagation on existing SC power and trace directions (uint64)."""
import ctypes as C
from .gati import Gati
MODES={'original':0,'half_gmp':1,'chain_gmp':2,'half_native':3,'chain_native':4,'full_native':5,'full_ui':6,'conditional_chain':7,'conditional_live':39,'adaptive_chain':96,'original_mont_trace':8,'half_gmp_mont_trace':9,'chain_gmp_mont_trace':10,'half_shared':11,'chain_shared':12,'full_shared':13,'half_trace_first':17,'chain_trace_first':18,'chain_shared_reverse':28,'original_live':32,'chain_live':34,'chain_shared_live':44}
class Trikala(Gati):
    def __init__(self,limit=10000):
        super().__init__(limit)
        self.lib.sc22_batch.argtypes=[C.c_void_p,C.POINTER(C.c_uint64),C.c_size_t,C.c_int,C.POINTER(C.c_ubyte)]
        self.lib.sc22_batch.restype=C.c_int
        self.lib.sc22_power_probe.argtypes=[C.c_uint64,C.c_int];self.lib.sc22_power_probe.restype=C.c_int
    def run_buffer(self,values,mode='chain_gmp'):
        p,n=self._buffer(values);out=(C.c_ubyte*n)()
        if n and not self.lib.sc22_batch(self.handle,p,n,MODES[mode],out):raise RuntimeError('native classifier failed')
        return bytes(out)
    def run(self,values,mode='chain_gmp'):return self.run_buffer(self.pack(values),mode)
    def power_probe(self,n,mode):
        if type(n) is not int or not 0<=n<2**64:raise ValueError('uint64 required')
        return self.lib.sc22_power_probe(n,mode)
