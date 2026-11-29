"""SC20 raw uint64 direct chart. SC19 remains the arbitrary precision route."""
from array import array
import ctypes as C
from pathlib import Path
from .determination import basis_primes
MODES={'folded':0,'full':1,'bitmap':2,'odd':3,'nested':4,'wide_bitmap':5,'shared_remainder':6,'fused_support':7,'direction_folded':10,'direction_full':11,'direction_bitmap':12,'direction_odd':13,'direction_nested':14,'direction_wide':15,'direction_shared':16,'direction_fused':17,'reverse_full':21,'reverse_bitmap':22,'reverse_nested':24,'reverse_fused':27,'sc19_raw':90,'gmp_raw':91,'mr_raw':92}
class Micro:
    def __init__(self,limit=10000,layout=3):
        if type(limit) is not int or not 1021<=limit<=1000000:raise ValueError('invalid support bound')
        self.lib=C.CDLL(str(Path(__file__).resolve().parents[2]/'native/libsgprime.so'))
        self.lib.sc20_init.argtypes=[C.POINTER(C.c_ulong),C.c_size_t,C.c_ulong];self.lib.sc20_init.restype=C.c_void_p
        self.lib.sc20_init_selected.argtypes=[C.POINTER(C.c_ulong),C.c_size_t,C.c_ulong,C.c_int];self.lib.sc20_init_selected.restype=C.c_void_p
        self.lib.sc20_table_bytes.argtypes=[C.c_void_p];self.lib.sc20_table_bytes.restype=C.c_size_t
        if layout is not None and (type(layout) is not int or not 0<=layout<=7):raise ValueError('invalid chart layout')
        self.layout=layout
        self.lib.sc20_free.argtypes=[C.c_void_p];self.lib.sc20_free.restype=None
        self.lib.sc20_batch.argtypes=[C.c_void_p,C.POINTER(C.c_uint64),C.c_size_t,C.c_int,C.POINTER(C.c_ubyte)];self.lib.sc20_batch.restype=C.c_int
        self.lib.sc20_support_probe.argtypes=[C.c_void_p,C.c_uint64,C.c_int];self.lib.sc20_support_probe.restype=C.c_int
        ps=basis_primes(limit);self.handle=self.lib.sc20_init_selected((C.c_ulong*len(ps))(*ps),len(ps),limit,-1 if layout is None else layout)
        if not self.handle:raise RuntimeError('chart setup failed')
    @property
    def table_bytes(self):return self.lib.sc20_table_bytes(self.handle)
    def close(self):
        if getattr(self,'handle',None):self.lib.sc20_free(self.handle);self.handle=None
    def __del__(self):self.close()
    @staticmethod
    def pack(values):return array('Q',values)
    def run_buffer(self,values,mode=None):
        if not self.handle:raise RuntimeError('closed chart')
        mode=mode or next(k for k,v in MODES.items() if v==10+(3 if self.layout is None else self.layout))
        b=memoryview(values)
        if b.ndim!=1 or b.format not in ('Q','L') or b.itemsize!=8 or not b.c_contiguous or b.readonly:raise ValueError('expected writable contiguous native uint64 buffer')
        n=len(b)
        if not n:return b''
        p=(C.c_uint64*n).from_buffer(b);out=(C.c_ubyte*n)()
        if not self.lib.sc20_batch(self.handle,p,n,MODES[mode],out):raise RuntimeError('raw classifier failed')
        return bytes(out)
    def run(self,values,mode=None):return self.run_buffer(self.pack(values),mode)
