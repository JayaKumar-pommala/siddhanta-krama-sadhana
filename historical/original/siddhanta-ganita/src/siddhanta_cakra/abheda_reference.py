"""Modern reference controls only; never called by SC30 determination."""
import ctypes as C
from .abheda import Abheda
REF={'mr_matched_gmp':0,'mr_matched_native':1,'gmp_matched':2,'gmp_bpsw24':3}
class Reference(Abheda):
    def __init__(self,limit=10000):
        super().__init__(limit)
        self.lib.sc30_ref_batch.argtypes=[C.c_void_p,C.POINTER(C.c_uint64),C.c_size_t,C.c_int,C.POINTER(C.c_ubyte)]
        self.lib.sc30_ref_batch.restype=C.c_int
        self.lib.sc30_gmp_version.restype=C.c_char_p
    def reference(self,values,mode):
        p,n=self._buffer(values);out=(C.c_ubyte*n)()
        if n and not self.lib.sc30_ref_batch(self.handle,p,n,REF[mode],out):raise RuntimeError('reference failed')
        return bytes(out)
