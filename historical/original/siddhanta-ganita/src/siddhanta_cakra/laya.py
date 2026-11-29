"""SC23 exact leading-index states, same conditional determination predicates."""
import ctypes as C
from .trikala import Trikala
MODES={'control':0,'power_prefix':1,'trace_prefix':2,'both_prefix':3,'trace_mont':6,'both_mont':7,'reverse':8,'reverse_prefix':11,'reverse_mont':15,'trace_rhythm':16,'trace_rhythm_prefix':18,'power_rhythm':32,'both_rhythm':48,'both_rhythm_prefix':50,'reverse_rhythm':56,'trace_extended':80,'both_extended':112,'both_extended_prefix':114}
class Laya(Trikala):
    def __init__(self,limit=10000):
        super().__init__(limit)
        self.lib.sc23_batch.argtypes=self.lib.sc22_batch.argtypes
        self.lib.sc23_batch.restype=C.c_int
        self.lib.sc23_power_probe.argtypes=[C.c_uint64];self.lib.sc23_power_probe.restype=C.c_int
        self.lib.sc23_trace_probe.argtypes=[C.c_uint64,C.c_uint,C.c_uint64,C.c_int];self.lib.sc23_trace_probe.restype=C.c_uint64
    def run_buffer(self,values,mode='both_rhythm'):
        p,n=self._buffer(values);out=(C.c_ubyte*n)()
        if n and not self.lib.sc23_batch(self.handle,p,n,MODES[mode],out):raise RuntimeError('native classifier failed')
        return bytes(out)
    def run(self,values,mode='both_rhythm'):return self.run_buffer(self.pack(values),mode)
