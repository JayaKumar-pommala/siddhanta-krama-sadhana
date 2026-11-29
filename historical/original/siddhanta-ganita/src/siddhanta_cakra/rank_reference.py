"""Independent modern reference, not imported by SC32-R."""
import ctypes as C
from pathlib import Path
class LehmerReference:
    def __init__(self):
        self.lib=C.CDLL(str(Path(__file__).resolve().parents[2]/'native/libscrankref.so'))
        self.lib.sc32_ref_init.restype=C.c_void_p
        self.lib.sc32_ref_free.argtypes=[C.c_void_p];self.lib.sc32_ref_free.restype=None
        self.handle=self.lib.sc32_ref_init()
        if not self.handle:raise MemoryError('reference init failed')
        for n in ('count','nth'):
            f=getattr(self.lib,'sc32_ref_'+n);f.argtypes=[C.c_void_p,C.c_uint64,C.POINTER(C.c_uint64)];f.restype=C.c_int
    def close(self):
        if getattr(self,'handle',None):self.lib.sc32_ref_free(self.handle);self.handle=None
    def __del__(self):self.close()
    def _call(self,name,n):
        if not self.handle or type(n) is not int or not 0<=n<=100_000_000_000:raise ValueError('invalid input or closed reference')
        out=C.c_uint64()
        if not getattr(self.lib,'sc32_ref_'+name)(self.handle,n,C.byref(out)):raise ValueError('outside reference range')
        return out.value
    def count(self,x):return self._call('count',x)
    def nth(self,n):return self._call('nth',n)
