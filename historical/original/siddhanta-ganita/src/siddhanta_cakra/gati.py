"""SC21 adaptive direction. Same status contract as SC20; uint64 only."""
import ctypes as C
from .micro import Micro
from .determination import basis_primes
from pathlib import Path
MODES={'power':0,'trace':1,'adaptive':2,'live':3,'extra_power':4,'extra_trace':5,'extra_adaptive':6,'extra_live':7,'ui_power':8,'ui_trace':9,'ui_adaptive':10,'extra_ui_power':12,'extra_ui_trace':13,'extra_ui_adaptive':14,'mont_power':16,'mont_trace':17,'mont_adaptive':18,'extra_mont_power':20,'extra_mont_trace':21,'extra_mont_adaptive':22,'sc19':90,'gmp':91,'mr':92}
class Gati:
    def __init__(self,limit=10000,policy=None):
        if type(limit) is not int or not 1021<=limit<=1000000:raise ValueError('invalid support bound')
        self.lib=C.CDLL(str(Path(__file__).resolve().parents[2]/'native/libsgprime.so'))
        self.lib.sc21_init.argtypes=[C.POINTER(C.c_ulong),C.c_size_t,C.c_ulong];self.lib.sc21_init.restype=C.c_void_p
        self.lib.sc21_free.argtypes=[C.c_void_p];self.lib.sc21_free.restype=None
        self.lib.sc21_policy.argtypes=[C.c_void_p,C.POINTER(C.c_ubyte),C.c_size_t];self.lib.sc21_policy.restype=C.c_int
        self.lib.sc21_batch.argtypes=[C.c_void_p,C.POINTER(C.c_uint64),C.c_size_t,C.c_int,C.POINTER(C.c_ubyte)];self.lib.sc21_batch.restype=C.c_int
        self.lib.sc21_probe.argtypes=[C.c_void_p,C.POINTER(C.c_uint64),C.c_size_t,*[C.POINTER(C.c_ubyte)]*3];self.lib.sc21_probe.restype=C.c_int
        ps=basis_primes(limit);self.handle=self.lib.sc21_init((C.c_ulong*len(ps))(*ps),len(ps),limit)
        if not self.handle:raise RuntimeError('chart setup failed')
        if policy is not None:self.set_policy(policy)
    def close(self):
        if getattr(self,'handle',None):self.lib.sc21_free(self.handle);self.handle=None
    def __del__(self):self.close()
    pack=staticmethod(Micro.pack)
    def set_policy(self,policy):
        if not self.handle:raise RuntimeError('closed chart')
        if len(policy)!=32 or any(x not in (0,1) for x in policy):raise ValueError('invalid 32-bucket policy')
        if not self.lib.sc21_policy(self.handle,(C.c_ubyte*32)(*policy),32):raise RuntimeError('policy rejected')
    def _buffer(self,values):
        if not self.handle:raise RuntimeError('closed chart')
        b=memoryview(values)
        if b.ndim!=1 or b.format not in ('Q','L') or b.itemsize!=8 or not b.c_contiguous or b.readonly:raise ValueError('expected writable contiguous native uint64 buffer')
        return (C.c_uint64*len(b)).from_buffer(b),len(b)
    def run_buffer(self,values,mode='power'):
        p,n=self._buffer(values);out=(C.c_ubyte*n)()
        if n and not self.lib.sc21_batch(self.handle,p,n,MODES[mode],out):raise RuntimeError('native classifier failed')
        return bytes(out)
    def run(self,values,mode='power'):return self.run_buffer(self.pack(values),mode)
    def probe(self,values):
        p,n=self._buffer(values);arr=[(C.c_ubyte*n)() for _ in range(3)]
        if n and not self.lib.sc21_probe(self.handle,p,n,*arr):raise RuntimeError('probe failed')
        return tuple(bytes(x) for x in arr)
