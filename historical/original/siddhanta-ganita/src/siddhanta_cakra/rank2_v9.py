"""SC-32-R2-V9: virtual early rows and chart-cost selection."""
import ctypes as C
import math
from bisect import bisect_right
from .rank2_v9_cost import KNOTS,SETUP,COSTS
try:
    from .rank2_v9_cost import WINDOW_COSTS
except ImportError:
    WINDOW_COSTS={(w,e,0):v for (w,e),v in COSTS.items()}
from .rank2_v8 import Rank2V8,StatsV8,WHEELS,MAX_X
class StatsV9(C.Structure):
    _fields_=StatsV8._fields_+[(k,C.c_uint64) for k in ('virtual_rows','virtual_terms','window_hits','window_bytes','window_marks')]
class Rank2V9(Rank2V8):
    def __init__(self):
        super().__init__()
        for name in ('count','nth'):
            f=getattr(self.lib,'sc32_rank2_v9_'+name);f.argtypes=[C.c_void_p,C.c_uint64,C.c_int,C.POINTER(C.c_uint64),C.POINTER(StatsV9)];f.restype=C.c_int
    def _v9(self,name,n,wheel,extra,stats,window=False):
        if type(n) is not int or not 0<=n<=MAX_X or (name=='nth' and not n):raise ValueError('outside supported range')
        if type(extra) is not int or not 0<=extra<=3:raise ValueError('invalid virtual rows')
        h=self.prepare(wheel);s=StatsV9();out=C.c_uint64()
        if not getattr(self.lib,'sc32_rank2_v9_'+name)(h,n,extra+4*bool(window),C.byref(out),C.byref(s)):raise ValueError('result exceeds chart limit or allocation failed')
        return (out.value,{k:getattr(s,k) for k,_ in s._fields_}) if stats else out.value
    def select(self,n,cold=True):
        """Interpolate measured query cost, optionally adding uncached wheel setup.
        These measurements do not contain prime answers. Fixed V8 small-rank route.
        """
        if type(n) is not int or not 1<=n<=MAX_X:raise ValueError('outside supported range')
        if n<1000000:return None
        z=math.log(n);i=max(0,min(len(KNOTS)-2,bisect_right(KNOTS,z)-1));t=max(0,min(1,(z-KNOTS[i])/(KNOTS[i+1]-KNOTS[i])))
        best=None;cost=float('inf')
        for (w,e),ys in COSTS.items():
            v=ys[i]+t*(ys[i+1]-ys[i])
            if cold and w not in self.handles:v+=SETUP[w]
            if v<cost:best=(w,e);cost=v
        return best
    def select_guarded(self,n,cold=True):
        """Choose new route only if measured estimated savings exceed 8%.
        Avoid changing a working route on small/noisy differences.
        """
        if type(n) is not int or not 1<=n<=MAX_X:raise ValueError('outside supported range')
        if n<1000000:return None
        z=math.log(n);i=max(0,min(len(KNOTS)-2,bisect_right(KNOTS,z)-1));t=max(0,min(1,(z-KNOTS[i])/(KNOTS[i+1]-KNOTS[i])))
        baseline=9699690 if n>=500000000 else 510510 if n>=10000000 else 30030
        def cost(k):
            ys=WINDOW_COSTS[k];v=ys[i]+t*(ys[i+1]-ys[i])
            if cold and k[0] not in self.handles:v+=SETUP[k[0]]
            return v
        ref=cost((baseline,0,0));best=min(WINDOW_COSTS,key=cost)
        return best if cost(best)<.92*ref else None
    def nth(self,n,wheel=None,stats=False,strategy='window_auto',extra=0):
        if strategy=='window_auto' and wheel is None:
            if type(n) is not int or not 1<=n<=MAX_X:raise ValueError('outside supported range')
            if n<1000000:return super().nth(n,stats=stats)
            w=9699690 if n>=500000000 else 510510 if n>=10000000 else 30030
            return self._v9('nth',n,w,1,stats,True)
        if strategy in ('guarded','warm_guarded') and wheel is None:
            choice=self.select_guarded(n,strategy=='guarded')
            if choice is None:
                result=super().nth(n,stats=stats)
                if stats:
                    p,s=result;s.update(selected_wheel=0,selected_extra=0,selected_window=0);return p,s
                return result
            w,e,f=choice
            result=self._v9('nth',n,w,e,stats,bool(f)) if e else super().nth(n,w,stats,'folded')
            if stats:
                p,s=result;s.update(selected_wheel=w,selected_extra=e,selected_window=f);return p,s
            return result
        if strategy in ('auto','warm_auto') and wheel is None:
            choice=self.select(n,strategy=='auto')
            if choice is None:
                result=super().nth(n,stats=stats)
                if stats:
                    p,s=result;s.update(virtual_rows=0,virtual_terms=0,selected_wheel=0,selected_extra=0);return p,s
                return result
            w,e=choice
            result=self._v9('nth',n,w,e,stats) if e else super().nth(n,w,stats,'folded')
            if stats:
                p,s=result;s.setdefault('virtual_rows',0);s.setdefault('virtual_terms',0);s.update(selected_wheel=w,selected_extra=e);return p,s
            return result
        if strategy not in ('virtual','window'):raise ValueError('invalid strategy')
        return self._v9('nth',n,wheel or 9699690,extra,stats,strategy=='window')
    def count(self,x,wheel=9699690,stats=False,extra=0,window=False):return self._v9('count',x,wheel,extra,stats,window)
