"""SC24 synchronized rhythm schedule, direct uint64 determination."""
import ctypes as C
from .laya import Laya
MODES={'sync':0,'seven':1,'prefix':3,'native':5,'native_prefix':7,'live':9,'live_prefix':11,'live_native':13,'live_all':15}
class Samanvaya(Laya):
    def __init__(self,limit=10000):
        super().__init__(limit)
        self.lib.sc24_batch.argtypes=self.lib.sc23_batch.argtypes
        self.lib.sc24_batch.restype=C.c_int
        self.lib.sc24_trace_probe.argtypes=[C.c_uint64,C.c_uint,C.c_uint64,C.c_int]
        self.lib.sc24_trace_probe.restype=C.c_int
        self.lib.sc24_schedule_probe.argtypes=[C.c_uint]
        self.lib.sc24_schedule_probe.restype=C.c_int
    def run_buffer(self,values,mode='seven'):
        p,n=self._buffer(values);out=(C.c_ubyte*n)()
        if n and not self.lib.sc24_batch(self.handle,p,n,MODES[mode],out):raise RuntimeError('native classifier failed')
        return bytes(out)
    def run(self,values,mode='seven'):return self.run_buffer(self.pack(values),mode)
