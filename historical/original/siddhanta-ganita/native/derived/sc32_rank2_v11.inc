/* V11: small stack-only quotient charts, no heap/coordinate reconstruction.
 * Static arrays represent wheel coprimality only, NOT prime-count tables.
 * Exact bounded local repair reuses the completed low chart as divisor basis.
 * For large charts, an optional dense low-count stream removes two dependent
 * reads from each late correction. Existing V9/V10 routes remain available. */
#include "sc32_rank2_v11_wheels.inc"
#define SMALL11_LIMIT UINT32_C(4194304)
typedef struct {uint64_t calls,updates,local_tests,initial_x,initial_count,one_chart,peak_bytes,small_route,fallback;} small11_stats;
#define DEFINE_SMALL11(W,K) \
static int countsmall11_##W(uint32_t x,uint32_t *lo,uint32_t *out,uint32_t *rout,small11_stats *s,int opt){ \
 const uint16_t *pref=prefix11_##W,*val=coords11_##W;uint32_t hi[548];const uint32_t *inv=inv11_##W; \
 uint32_t r=(uint32_t)root(x),cells=pref[r];*rout=r;s->calls++; \
 if(x<2){*out=0;return 1;} \
 for(uint32_t i=0;i<cells;i++){uint32_t q=(opt&&i)?quot10(x,val[i],inv[i]):x/val[i];lo[i]=i;hi[i]=q/(W)*PHI11_##W+pref[q%(W)]-1;} \
 for(uint32_t j=1;j<cells;j++){uint32_t p=val[j];if(lo[j]==lo[j-1])continue;uint32_t before=lo[j-1],p2=p*p,last=x/p2;if(last>r)last=r;uint32_t lastidx=pref[last]-1,stop=r/p;if(stop>last)stop=last;uint32_t stopidx=pref[stop]-1,i=0; \
 if(opt){hi[0]-=hi[j]-before;i=j+1; /* primary count, all other d<=p are dead */} \
 for(;i<=stopidx;i++)hi[i]-=hi[pref[val[i]*p]-1]-before; \
 uint32_t xp=x/p;for(;i<=lastidx;i++){uint32_t q=opt?quot10(xp,val[i],inv[i]):xp/val[i];hi[i]-=lo[pref[q]-1]-before;}s->updates+=opt?(lastidx>j?lastidx-j+1:1):lastidx+1; \
 if(p2<=r){uint32_t min=pref[p2]-1;for(uint32_t i=cells;i-->min;)lo[i]-=lo[pref[val[i]/p]-1]-before;s->updates+=cells-min;} \
 } \
 uint32_t c=hi[0];static const unsigned pp[]={2,3,5,7,11,13};for(unsigned j=0;j<K;j++)c+=x>=pp[j];*out=c;return 1; \
} \
static int prime_local11_##W(uint32_t u,const uint32_t *lo,uint32_t r){ \
 static const unsigned pp[]={2,3,5,7,11,13};if(u<2)return 0;for(unsigned j=0;j<K;j++){unsigned p=pp[j];if(u==p)return 1;if(u%p==0)return 0;} \
 const uint16_t *val=coords11_##W,*pref=prefix11_##W;uint32_t cells=pref[r]; \
 for(uint32_t j=1;j<cells;j++){uint32_t p=val[j];if(p*p>u)return 1;if(lo[j]!=lo[j-1]&&u%p==0)return 0;} \
 /* A local forward repair may cross a square-root boundary. Test every odd \
  * divisor beyond the completed low chart, so no missing divisor is assumed. */ \
 for(uint32_t p=(r+1)|1;p<=u/p;p+=2)if(u%p==0)return 0;return 1; \
} \
static uint64_t repairsmall11_##W(uint32_t x,uint32_t c,uint64_t n,const uint32_t *lo,uint32_t r,small11_stats *s){ \
 uint32_t need=c>=n?c-n+1:n-c,density=c?x/c:1,span=need*(density+density/3+4)+16;if(span>8190)return 0; \
 uint32_t low=c>=n?(x>span?x-span:3):x+1,high=c>=n?x:x+span;if(low<3)low=3;low|=1;if(!(high&1))high--;if(high<low)return 0; \
 unsigned char marks[4096];uint32_t len=(high-low)/2+1;memset(marks,0,len); \
 static const unsigned pp[]={2,3,5,7,11,13};const uint16_t *pref=prefix11_##W,*val=coords11_##W;uint32_t cells=pref[r]; \
 for(unsigned j=1;j<K;j++){uint32_t p=pp[j],p2=p*p;if(p2>high)break;uint32_t f=(low+p-1)/p*p;if(f<p2)f=p2;if(!(f&1))f+=p;for(uint32_t i=(f-low)/2;i<len;i+=p)marks[i]=1;} \
 for(uint32_t j=1;j<cells;j++){uint32_t p=val[j],p2=p*p;if(p2>high)break;if(lo[j]==lo[j-1])continue;uint32_t f=(low+p-1)/p*p;if(f<p2)f=p2;if(!(f&1))f+=p;for(uint32_t i=(f-low)/2;i<len;i+=p)marks[i]=1;} \
 /* Mark all odd divisors beyond root(x) for forward repair, even if composite. */ \
 for(uint32_t p=(r+1)|1;p<=high/p;p+=2){uint32_t f=(low+p-1)/p*p;if(f<p*p)f=p*p;if(!(f&1))f+=p;for(uint32_t i=(f-low)/2;i<len;i+=p)marks[i]=1;} \
 if(c>=n){for(uint32_t i=len;i--;){s->local_tests++;if(!marks[i]&&!--need)return low+2*i;}if(low==3&&need==1)return 2;}else{for(uint32_t i=0;i<len;i++){s->local_tests++;if(!marks[i]&&!--need)return low+2*i;}}return 0; \
} \
static uint64_t nthsmall11_##W(uint64_t n,small11_stats *s,int opt){ \
 if(!n||n>100000)return 0;if(n==1){s->small_route=1;return 2;}uint32_t lo[548],r=0,c=0; \
 uint32_t x=n>=32?(uint32_t)estimatev5(n):(uint32_t)(n*(3*(64-__builtin_clzll(n))+2)/4);if(x<3)x=3;if(x>SMALL11_LIMIT-8192)return 0; \
 s->small_route=1;s->initial_x=x;s->peak_bytes=sizeof(lo)+548*sizeof(uint32_t);countsmall11_##W(x,lo,&c,&r,s,opt);s->initial_count=c; \
 if((opt&8)&&n>=1000){uint64_t p=repairsmall11_##W(x,c,n,lo,r,s);s->peak_bytes+=4096;if(p){s->one_chart=1;return p;}} \
 uint32_t need=c>=n?c-n+1:n-c;int down=c>=n;uint32_t u=down?(x&1?x:x-1):(x&1?x+2:x+1); \
 for(unsigned i=0;i<4096&&u>=3&&u<=SMALL11_LIMIT;i++){s->local_tests++;if(prime_local11_##W(u,lo,r)&&!--need){s->one_chart=1;return u;}if(down)u-=2;else u+=2;} \
 if(down&&u<3&&need==1){s->one_chart=1;return 2;}return 0; \
}
DEFINE_SMALL11(30,3)
DEFINE_SMALL11(210,4)
DEFINE_SMALL11(2310,5)
DEFINE_SMALL11(30030,6)
#undef DEFINE_SMALL11
uint64_t sc32_rank2_v11_small(uint64_t n,int mode,small11_stats *stats){small11_stats s={0};uint64_t out=0;if(mode<0||mode>15)return 0;switch(mode&3){case 0:out=nthsmall11_30(n,&s,mode&12);break;case 1:out=nthsmall11_210(n,&s,mode&12);break;case 2:out=nthsmall11_2310(n,&s,mode&12);break;case 3:out=nthsmall11_30030(n,&s,mode&12);break;default:return 0;}if(stats)*stats=s;return out;}
uint64_t sc32_rank2_v11_small_count(uint32_t x,int mode){if(x>SMALL11_LIMIT||mode<0||mode>7)return UINT64_MAX;if(x<2)return 0;small11_stats s={0};uint32_t c,r,lo[548];switch(mode&3){case 0:countsmall11_30(x,lo,&c,&r,&s,mode&4);break;case 1:countsmall11_210(x,lo,&c,&r,&s,mode&4);break;case 2:countsmall11_2310(x,lo,&c,&r,&s,mode&4);break;case 3:countsmall11_30030(x,lo,&c,&r,&s,mode&4);break;default:return UINT64_MAX;}return c;}

/* Late corrections consume final low counts, so the stream is immutable. */
static uint32_t source11(uint64_t x,uint64_t d,uint64_t pidx,uint64_t start,const v2_chart *a,const uint32_t *hi,const uint32_t *ps,const uint64_t *inv,const uint32_t *pinv,int profile,v7_stats *st,const uint16_t *dense){
 if(!dense)return sourcev7(x,d,pidx,start,a,hi,ps,inv,pinv,profile,st);
 uint64_t y=x/d;uint32_t z=hi[lookupcompactv2(a,d)];uint64_t lim=root(y);if(lim>=ps[pidx])lim=ps[pidx]-1;
 if(lim<ps[start])return z;uint64_t end=dense[(lim-1)/2];if(end>pidx)end=pidx;
 uint32_t yy=(uint32_t)y;uint64_t sum=0;
 for(uint64_t k=start;k<end;k++){uint32_t q=ps[k],v=quot10(yy,q,pinv[k]);sum+=dense[(v-1)/2];}
 uint64_t cnt=end-start;st->tail_terms+=cnt;st->tail_groups+=cnt;return z-(uint32_t)(sum-cnt*(start+end-1)/2);
}
static int countstream11(uint64_t x,const wheel9 *vw,v2_chart *a,uint64_t *out,v9_stats *st,int profile){
 const wheel8 *cw=vw->cw;const wheel *w=&vw->w;v3_stats *s=&st->base.base.base.base.base.base;v7_stats *v7=&st->base.base;
 if(x<3){*out=x==2;return 1;}if(x>LIMIT)return 0;uint64_t r=root(x),cells=rankwheel9(vw,r);
 if(!allocv2(a,cells,(r+1)/2))return 0;a->r=r;a->cells=cells;a->w=w;s->base.calls++;st->base.seed_cells+=2*cells;st->base.wheel_rows+=w->k;
 if(2*cells>s->base.peak_cells)s->base.peak_cells=2*cells;uint64_t bytes=a->cap*16+a->mapcap*4;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;
 uint32_t *lo=a->lo,*val=a->val,*map=a->map;uint32_t *hi=(uint32_t*)a->hi;
 /* Only the coordinates and their index map are invariant across probes.
  * Counts themselves depend on x and are rebuilt. Odd v and v+1 share the
  * same predecessor. Extend the map only beyond its current high-water mark. */
 s->base.map_reused+=r<a->built?r:a->built;if(r>a->built){s->base.map_positions+=r-a->built;uint32_t k=a->built_cells;uint64_t v=(a->built+1)|1;uint64_t i=(v/2)%(cw->w.w/2);
  for(;v<=r;v+=2){if(((cw->bits[i>>6]>>(i&63))&1)&&survive9(vw,v))val[k++]=v;map[(v-1)/2]=k-1;if(++i==cw->w.w/2)i=0;}a->built=r;a->built_cells=k;
 }
 uint64_t *inv=NULL;if(1){inv=malloc(cells*8);if(!inv)return 0;inv[0]=0;for(uint64_t i=1;i<cells;i++)inv[i]=UINT64_MAX/val[i];st->base.base.base.reciprocal_entries+=cells;bytes+=cells*8;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;}
 #define Q6(Z,I) ((inv)?divv6((Z),val[(I)],inv[(I)]):(Z)/val[(I)])
 /* Bounded prefix of the virtual chart, not a complete expanded period.
  * Cap to the physical period so construction is one memcpy plus new rows. */
 uint64_t win=vw->window&&vw->extra?4*r:0;if(win>cw->w.w)win=cw->w.w;uint64_t odd=(win+1)/2,words=(odd+63)/64;
 uint64_t *wb=words?malloc(words*8):NULL;uint32_t *wp=words?malloc((words+1)*4):NULL;
 if(words&&(!wb||!wp)){free(wb);free(wp);free(inv);return 0;}
 if(words){memcpy(wb,cw->bits,words*8);for(unsigned j=cw->w.k;j<w->k;j++){unsigned p=w->primes[j];for(uint64_t i=p/2;i<odd;i+=p){wb[i>>6]&=~(UINT64_C(1)<<(i&63));st->window_marks++;}}wp[0]=0;for(uint64_t i=0;i<words;i++)wp[i+1]=wp[i]+__builtin_popcountll(wb[i]);uint64_t wbsize=words*12+4;if(wbsize>st->window_bytes)st->window_bytes=wbsize;if(bytes+wbsize>s->base.peak_bytes)s->base.peak_bytes=bytes+wbsize;}
 for(uint64_t i=0;i<cells;i++){lo[i]=i;uint64_t q=Q6(x,i);if(words&&q<=win){uint64_t k=(q+1)/2,j=k>>6,z=wp[j];if(k&63)z+=__builtin_popcountll(wb[j]&((UINT64_C(1)<<(k&63))-1));hi[i]=z-1;st->window_hits++;}else{hi[i]=rankwheel9(vw,q)-1;st->virtual_terms+=vw->terms;}}
 free(wb);free(wp);
 uint64_t cut=root(r);if(cells>1&&cut<val[1])cut=val[1];
 for(uint64_t j=1;j<cells;j++){uint64_t p=val[j];if(p>cut)break;if(p<=w->primes[w->k-1]||lo[j]==lo[j-1])continue;
  uint32_t before=lo[j-1];uint64_t p2=p*p,last=x/p2;if(last>r)last=r;uint64_t lastidx=lookupcompactv2(a,last),split=r/p,stop=split<last?split:last,stopidx=lookupcompactv2(a,stop),i=0;
  /* Denominators d<=p cannot be read in a future row q>p, because
   * the high source denominator is a positive multiple of q.
   * Retain cells 0 and 1 for final count and V4 fallback anchor. */
  uint64_t prevret=st->base.base.base.retired_updates;uint64_t retired=j+1;if(retired<2)retired=2;
  uint64_t keep=lastidx<1?lastidx:1;
  for(i=0;i<=keep;i++){
   if(i<=stopidx)hi[i]-=hi[lookupcompactv2(a,val[i]*p)]-before;
   else hi[i]-=lo[lookupcompactv2(a,Q6(x/p,i))]-before;
  }
  if(retired>i){uint64_t skip=retired-i;if(skip>lastidx+1-i)skip=lastidx+1-i;st->base.base.base.retired_updates+=skip;i+=skip;}
  for(;i<=stopidx;i++)hi[i]-=hi[lookupcompactv2(a,val[i]*p)]-before;
  uint64_t xp=x/p,groupidx=lastidx+1;
  unsigned factor=4;
  if(last*last>(uint64_t)factor*factor*xp){uint64_t cut=factor*root(xp);if(cut<last){groupidx=lookupcompactv2(a,cut)+1;if(groupidx<i)groupidx=i;}}
  if(xp<=UINT32_MAX){uint32_t z=xp;for(;i<groupidx;i++)hi[i]-=lo[lookupcompactv2(a,Q6(z,i))]-before;}
  else{for(;i<groupidx;i++)hi[i]-=lo[lookupcompactv2(a,Q6(xp,i))]-before;}
  if(i<=lastidx && xp<=UINT32_MAX){uint32_t z=xp,l=last;for(;i<=lastidx;){uint32_t q=lookupcompactv2(a,Q6(z,i)),endval=Q6(z,q);uint64_t end=lookupcompactv2(a,endval>l?l:endval),delta=lo[q]-before;
   s->group_runs++;s->group_cells+=end-i+1;for(;i<=end;i++)hi[i]-=delta;
  }}else for(;i<=lastidx;){uint64_t q=lookupcompactv2(a,Q6(xp,i)),endval=Q6(xp,q),end=lookupcompactv2(a,endval>last?last:endval),delta=lo[q]-before;
   s->group_runs++;s->group_cells+=end-i+1;for(;i<=end;i++)hi[i]-=delta;
  }
  s->base.updates+=lastidx+1-(st->base.base.base.retired_updates-prevret);
  if(p2<=r){uint64_t min=lookupcompactv2(a,p2);
   uint64_t i=cells-1; /* p² itself is a wheel survivor */
   while(i>=min){uint64_t q=lookupcompactv2(a,val[i]/p),first=(uint64_t)val[q]*p;if(first<p2)first=p2;uint64_t firstidx=lookupcompactv2(a,first-1)+1,delta=lo[q]-before;
    do{lo[i]-=(uint32_t)delta;if(i==firstidx)break;--i;}while(1);
    if(i==min)break;--i;
   }s->base.updates+=cells-min;


  }
 }


 /* Low counts are final: no further prime square fits inside r. */
 uint64_t oldgroups=v7->tail_groups,oldoutputs=v7->tail_outputs;
 uint64_t np=lo[cells-1],start=0;
 uint32_t *ps=malloc((np+1)*sizeof(uint32_t)),*pinv=malloc((np+1)*sizeof(uint32_t));if(!ps||!pinv){free(ps);free(pinv);free(inv);return 0;}
 uint64_t kk=0;for(uint64_t j=1;j<cells;j++)if(lo[j]!=lo[j-1]){ps[kk]=val[j];pinv[kk]=UINT32_MAX/val[j];kk++;if(val[j]<=cut)start++;}
 if(kk!=np){free(ps);free(pinv);free(inv);return 0;}
 bytes+=(np+1)*8;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;
 /* Materialize final low counts in the odd-coordinate order once. 16-bit
  * representation is only used when the exact maximum low count fits. */
 uint16_t *dense=np<=UINT16_MAX?malloc(((r+1)/2)*sizeof(uint16_t)):NULL;
 if(dense){for(uint64_t i=0;i<(r+1)/2;i++)dense[i]=lo[map[i]];uint64_t db=((r+1)/2)*2;if(bytes+db>s->base.peak_bytes)s->base.peak_bytes=bytes+db;}
 uint64_t h=cells>1?val[1]:0;
 for(uint64_t j=start;j<np;j++){
  uint64_t p=ps[j];v7->tail_rows++;
  uint32_t z=source11(x,p,j,start,a,hi,ps,inv,pinv,profile,v7,dense);v7->tail_sources++;
  hi[0]-=z-(uint32_t)j;v7->tail_outputs++;
  if(h&&p*p<=x/h){uint64_t d=h*p;if(d<=r){z=source11(x,d,j,start,a,hi,ps,inv,pinv,profile,v7,dense);v7->tail_sources++;}else z=lo[lookupcompactv2(a,x/d)];hi[1]-=z-(uint32_t)j;v7->tail_outputs++;}
 }
 s->base.updates+=v7->tail_outputs-oldoutputs+v7->tail_groups-oldgroups; /* counted actual scalar subtraction groups; per chart call corrected below */
 free(dense);free(ps);free(pinv);
 /* All high updates are in Z/(2^32). For x<=LIMIT the complete
  * prime count <=4,118,054,813<2^32 (verified fixed domain limit).
  * Thus the two retained final counts lift uniquely to integers.
  * Save both before writing back through the original 64-bit view. */
 uint64_t first=hi[0],second=cells>1?hi[1]:0;free(inv);a->hi[0]=first;if(cells>1)a->hi[1]=second;
 #undef Q6
 *out=first;for(unsigned j=0;j<w->k;j++)*out+=x>=w->primes[j];return 1;
}
int sc32_rank2_v11_stream_nth(void *handle,uint64_t n,int profile,uint64_t *out,v9_stats *stats){
 wheel9 vw;v9_stats s={0};v2_chart a={0};a.compact=1;
 if(!n||!out||n>LIMIT||!handle||profile<0||profile>7||!initwheel9(&vw,handle,profile))return 0;
 s.base.wheel_bytes=sc32_rank2_v8_wheel_bytes(handle);s.virtual_rows=profile&3;int ok=0;if(n==1){*out=2;ok=1;goto end;}
 uint64_t lo=1,lc=0,hi=LIMIT,hc=0,x,c,px=0,pc=0;
 x=n*(3*(64-__builtin_clzll(n))+2)/4;if(x>LIMIT)x=LIMIT;if(x<3)x=3;
 if(n>=32){x=estimatev5(n);s.base.base.base.base.calibrated=1;}
 s.base.base.base.base.initial_x=x;
 for(unsigned it=0;;it++){
  if(x<=lo||x>hi)x=lo+(hi-lo)/2;if(x<=lo)x=lo+1;
  if(!(countstream11(x,&vw,&a,&c,&s,2)))goto end;
  if(!it)s.base.base.base.base.initial_count=c;
  if(repairv2(x,c,n,&a,out,&s.base.base.base.base.base.base.base,budgetv2(x,1),1)){ok=1;goto end;}
  if(c<n){lo=x;lc=c;if(x==LIMIT)goto end;}else{hi=x;hc=c;}
  if(a.cells>=2){uint64_t q,qc=anchorv4(x,&a,1,&q);s.base.base.base.base.base.anchors_used++;
   if(q>lo&&q<hi){if(qc<n){lo=q;lc=qc;}else{hi=q;hc=qc;}}}
  if(hi-lo==1){if(hc==n){*out=hi;ok=1;}goto end;}
  uint64_t next=0;
  /* Local secant of actual full probes, otherwise chart's high anchors. */
  if(px&&pc!=c){__int128 z=(__int128)x+((__int128)n-c)*((__int128)x-px)/((__int128)c-pc);if(z>lo&&z<hi)next=(uint64_t)z;}
  if(!next)next=choosev4(n,x,c,&a,&s.base.base.base.base.base);
  if(next<=lo||next>=hi){if(hc>lc)next=lo+(uint64_t)(((__uint128_t)(n-lc)*(hi-lo))/(hc-lc));else next=x>LIMIT/2?LIMIT:x*2;}
  if(it%8==7||next<=lo||next>=hi){if(!hc&&next==LIMIT){}else next=lo+(hi-lo)/2;}
  px=x;pc=c;x=next;
 }
 end:if(ok&&s.base.base.base.base.base.base.base.calls==1)s.base.base.base.base.one_chart=1;releasev2(&a);if(stats)*stats=s;return ok;
}

int sc32_rank2_v11_stream_count(void *handle,uint64_t x,int profile,uint64_t *out,v9_stats *stats){v2_chart a={0};v9_stats s={0};a.compact=1;wheel9 vw;if(!handle||!out||!initwheel9(&vw,handle,profile))return 0;s.base.wheel_bytes=sc32_rank2_v8_wheel_bytes(handle);s.virtual_rows=profile&3;int ok=countstream11(x,&vw,&a,out,&s,2);releasev2(&a);if(stats)*stats=s;return ok;}

