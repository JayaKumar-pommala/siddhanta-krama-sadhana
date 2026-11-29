"""SC30: extract order information from existing SC states; no recursive proof search."""
import ctypes as C
from .vyapaka import Vyapaka
MODES={'baseline':0,'observed':1,'positions':2,'remaining':3}
COUNTS=('preclassified','power_calls','trace_calls','sc28_trace_exact','early_power_exact','power_support','trace_support','position_checks','observed_exact','eligible_remaining','extra_witness_calls','remaining_exact')
class Abheda(Vyapaka):
    def __init__(self,limit=10000):
        super().__init__(limit)
        self.lib.sc30_batch.argtypes=[C.c_void_p,C.POINTER(C.c_uint64),C.c_size_t,C.c_int,C.POINTER(C.c_ubyte),C.POINTER(C.c_uint64)]
        self.lib.sc30_batch.restype=C.c_int
        for name,args,rt in [('power',[C.c_uint64,C.c_uint],C.c_uint64),('trace',[C.c_uint64,C.c_uint,C.c_int,C.c_uint],C.c_uint64),('exclusion',[C.c_uint64,C.c_uint64,C.c_uint64,C.c_int],C.c_int)]:
            f=getattr(self.lib,'sc30_'+name+'_probe');f.argtypes=args;f.restype=rt
    def run_buffer(self,values,mode='observed',stats=False):
        p,n=self._buffer(values);out=(C.c_ubyte*n)();c=(C.c_uint64*12)()
        if n and not self.lib.sc30_batch(self.handle,p,n,MODES[mode],out,c if stats else None):raise RuntimeError('SC30 failed')
        return (bytes(out),dict(zip(COUNTS,c))) if stats else bytes(out)
    def run(self,values,mode='observed',stats=False):return self.run_buffer(self.pack(values),mode,stats)
