"""SC25 unified chart, optional uint64 determination profiles."""
import ctypes as C
from .gati import Gati
from .determination import basis_primes
from pathlib import Path
MODES={'separate':64,'fused':65,'split':66,'fused_small':69,'split_small':70,'fused_prefix':81,'fused_mont':73,'fused_mont_prefix':89,'all':125,'split_live':98,'fused_no7':1,'fused_small_prefix':85}
class Ekikrta(Gati):
    def __init__(self,limit=10000):
        if type(limit) is not int or not 1021<=limit<=1000000:raise ValueError('invalid support bound')
        self.lib=C.CDLL(str(Path(__file__).resolve().parents[2]/'native/libsgprime.so'))
        self.lib.sc25_init.argtypes=[C.POINTER(C.c_ulong),C.c_size_t,C.c_ulong];self.lib.sc25_init.restype=C.c_void_p
        self.lib.sc25_free.argtypes=[C.c_void_p];self.lib.sc25_free.restype=None
        self.lib.sc25_batch.argtypes=[C.c_void_p,C.POINTER(C.c_uint64),C.c_size_t,C.c_int,C.POINTER(C.c_ubyte)];self.lib.sc25_batch.restype=C.c_int
        self.lib.sc25_lookup_probe.argtypes=[C.c_void_p,C.c_uint64,C.c_int];self.lib.sc25_lookup_probe.restype=C.c_int
        self.lib.sc25_trace_probe.argtypes=[C.c_uint64,C.c_uint,C.c_uint64,C.c_int,C.c_uint,C.c_int];self.lib.sc25_trace_probe.restype=C.c_int
        self.lib.sc25_table_bytes.restype=C.c_size_t
        ps=basis_primes(limit);self.handle=self.lib.sc25_init((C.c_ulong*len(ps))(*ps),len(ps),limit)
        if not self.handle:raise RuntimeError('chart setup failed')
    def close(self):
        if getattr(self,'handle',None):self.lib.sc25_free(self.handle);self.handle=None
    def set_policy(self,policy):raise NotImplementedError('SC25 uses fixed or live direction')
    def probe(self,values):raise NotImplementedError('use SC25 lookup and trace probes')
    def run_buffer(self,values,mode='fused_small_prefix'):
        p,n=self._buffer(values);out=(C.c_ubyte*n)()
        if n and not self.lib.sc25_batch(self.handle,p,n,MODES[mode],out):raise RuntimeError('native classifier failed')
        return bytes(out)
    def run(self,values,mode='fused_small_prefix'):return self.run_buffer(self.pack(values),mode)
