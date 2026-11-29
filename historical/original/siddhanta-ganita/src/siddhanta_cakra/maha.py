"""SC19: direct classification, compact trace and rotational predecessor tests."""
import ctypes as C
from pathlib import Path
from .determination import Determination,basis_primes,trace_value
MODES={'short':11,'chain':12,'montgomery_chain':13,'gmp_chain':14,'intersection':15,'fused':16,'fused_trace_first':17,'split_wheel':18,'split_fused':19}
class Maha(Determination):
    def __init__(self,limit=10000):
        if type(limit) is not int or not 1021<=limit<=1000000:raise ValueError('invalid support bound')
        self.limit=limit
        self.lib=C.CDLL(str(Path(__file__).resolve().parents[2]/'native/libsgprime.so'))
        self.lib.sc19_init.argtypes=[C.POINTER(C.c_ulong),C.c_size_t,C.c_ulong];self.lib.sc19_init.restype=C.c_void_p
        self.lib.sc19_free.argtypes=[C.c_void_p];self.lib.sc19_free.restype=None
        self.lib.sc19_batch.argtypes=[C.c_void_p,C.POINTER(C.c_char_p),C.c_size_t,C.c_int,C.POINTER(C.c_ubyte)]
        self.lib.sc19_trace_probe.argtypes=[C.c_char_p,C.c_ulong,C.c_char_p,C.c_int,C.c_char_p,C.c_size_t]
        ps=basis_primes(limit);a=(C.c_ulong*len(ps))(*ps);self.handle=self.lib.sc19_init(a,len(ps),limit)
        if not self.handle:raise RuntimeError('chart initialization failed')
    def close(self):
        if getattr(self,'handle',None):self.lib.sc19_free(self.handle);self.handle=None
    def run_encoded(self,encoded,mode):
        out=(C.c_ubyte*len(encoded))()
        if not self.lib.sc19_batch(self.handle,encoded,len(encoded),MODES[mode],out):raise RuntimeError('native classifier failed')
        return bytes(out)
    def run(self,values,mode='split_wheel'):
        return self.run_encoded(self.encode(values),mode)
    def trace(self,n,t,k,mode=2):
        out=C.create_string_buffer(len(str(n))+3)
        if not self.lib.sc19_trace_probe(str(n).encode(),t,str(k).encode(),mode,out,len(out)):raise ValueError('invalid trace inputs')
        return int(out.value)

def predecessor_pass(n,t,k,sign):
    """Independent mathematical reference, k positive, sign ±1."""
    s=(k&-k).bit_length()-1;v=trace_value(t,k>>s,n)
    for left in range(s,-1,-1):
        if not left:return v==2*sign%n
        if v in (2,n-2):return sign==1
        if v==0:return sign==(-1 if left==1 else 1)
        if left==1:return False
        v=(v*v-2)%n
    return False
