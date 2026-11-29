/* V14: retire high coordinates excluded by preceding divisor rows. */
static int countv14(uint64_t x,const wheel9 *vw,v2_chart *a,uint64_t *out,v9_stats *st,int profile,uint64_t *counts){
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
 uint32_t *qcache=NULL;if(profile&32){qcache=malloc(cells*4);if(!qcache){free(wb);free(wp);free(inv);return 0;}bytes+=cells*4;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;}
 for(uint64_t i=0;i<cells;i++){lo[i]=i;uint64_t q=Q6(x,i);if(qcache)qcache[i]=(uint32_t)q;if(words&&q<=win){uint64_t k=(q+1)/2,j=k>>6,z=wp[j];if(k&63)z+=__builtin_popcountll(wb[j]&((UINT64_C(1)<<(k&63))-1));hi[i]=z-1;st->window_hits++;}else{hi[i]=rankwheel9(vw,q)-1;st->virtual_terms+=vw->terms;}}
 free(wb);free(wp);
 uint32_t *active=NULL;uint64_t na=cells-1;
 if(profile&8){active=malloc(cells*4);if(!active){free(qcache);free(inv);return 0;}for(uint64_t k=0;k<na;k++)active[k]=k+1;bytes+=cells*4;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;}
 v10_stats pairs={0};uint64_t cut=root(r);if(cells>1&&cut<val[1])cut=val[1];
 for(uint64_t j=1;j<cells;j++){uint64_t p=val[j];if(p>cut)break;if(p<=w->primes[w->k-1]||lo[j]==lo[j-1])continue;
  if((profile&4)&&p*p<=r){uint64_t k=j+1;while(k<cells&&val[k]<=cut&&lo[k]==lo[k-1])k++;if(k<cells&&val[k]<=cut&&val[k]<p*p&&((uint64_t)val[k]*val[k]<=r)){pairrow10(x,p,j,val[k],k,a,hi,inv,&pairs,s);j=k;continue;}}
  uint32_t before=lo[j-1];uint64_t p2=p*p,last=x/p2;if(last>r)last=r;uint64_t lastidx=lookupcompactv2(a,last),split=r/p,stop=split<last?split:last,stopidx=lookupcompactv2(a,stop),i=0;
  /* Denominators d<=p cannot be read in a future row q>p, because
   * the high source denominator is a positive multiple of q.
   * Retain cells 0 and 1 for final count and V4 fallback anchor. */
  if(active){
   hi[0]-=hi[j]-before;
   uint64_t nnext=0,updated=1;uint64_t xp=x/p;
   for(uint64_t k=0;k<na;k++){uint32_t i=active[k];if(i<=j||lo[i]==lo[i-1])continue;active[nnext++]=i;
    if(i>lastidx)continue;
    if(i<=stopidx)hi[i]-=hi[map[(val[i]*p-1)/2]]-before;
    else hi[i]-=lo[map[(Q6(xp,i)-1)/2]]-before;
    updated++;
   }
   if(counts)counts[3]+=na-nnext;na=nnext;s->base.updates+=updated;
  }else{
  uint64_t prevret=st->base.base.base.retired_updates;uint64_t retired=j+1;if(retired<2)retired=2;
  uint64_t keep=(profile&1)?0:(lastidx<1?lastidx:1);
  for(i=0;i<=keep;i++){
   if(i<=stopidx)hi[i]-=hi[lookupcompactv2(a,val[i]*p)]-before;
   else hi[i]-=lo[lookupcompactv2(a,Q6(x/p,i))]-before;
  }
  if(retired>i){uint64_t skip=retired-i;if(skip>lastidx+1-i)skip=lastidx+1-i;st->base.base.base.retired_updates+=skip;i+=skip;}
  for(;i<=stopidx;i++)hi[i]-=hi[lookupcompactv2(a,val[i]*p)]-before;
  uint64_t xp=x/p,groupidx=lastidx+1;
  unsigned factor=(profile&16)?2:4;
  if(last*last>(uint64_t)factor*factor*xp){uint64_t cut=factor*root(xp);if(cut<last){groupidx=lookupcompactv2(a,cut)+1;if(groupidx<i)groupidx=i;}}
  if(qcache){uint32_t pp=p,ip=UINT32_MAX/pp;for(;i<groupidx;i++)hi[i]-=lo[map[(quot10(qcache[i],pp,ip)-1)/2]]-before;}
  else if(xp<=UINT32_MAX){uint32_t z=xp;for(;i<groupidx;i++)hi[i]-=lo[lookupcompactv2(a,Q6(z,i))]-before;}
  else{for(;i<groupidx;i++)hi[i]-=lo[lookupcompactv2(a,Q6(xp,i))]-before;}
  if(i<=lastidx && xp<=UINT32_MAX){uint32_t z=xp,l=last;for(;i<=lastidx;){uint32_t q=lookupcompactv2(a,Q6(z,i)),endval=Q6(z,q);uint64_t end=lookupcompactv2(a,endval>l?l:endval),delta=lo[q]-before;
   s->group_runs++;s->group_cells+=end-i+1;for(;i<=end;i++)hi[i]-=delta;
  }}else for(;i<=lastidx;){uint64_t q=lookupcompactv2(a,Q6(xp,i)),endval=Q6(xp,q),end=lookupcompactv2(a,endval>last?last:endval),delta=lo[q]-before;
   s->group_runs++;s->group_cells+=end-i+1;for(;i<=end;i++)hi[i]-=delta;
  }
  s->base.updates+=lastidx+1-(st->base.base.base.retired_updates-prevret);
  }
  if(p2<=r){uint64_t min=lookupcompactv2(a,p2);
   uint64_t i=cells-1; /* p² itself is a wheel survivor */
   while(i>=min){uint64_t q=lookupcompactv2(a,val[i]/p),first=(uint64_t)val[q]*p;if(first<p2)first=p2;uint64_t firstidx=lookupcompactv2(a,first-1)+1,delta=lo[q]-before;
    for(uint64_t k=firstidx;k<=i;k++)lo[k]-=(uint32_t)delta;i=firstidx;
    if(i==min)break;--i;
   }s->base.updates+=cells-min;


  }
 }


 free(active);free(qcache);
 /* Low counts are final: no further prime square fits inside r. */
 uint64_t oldgroups=v7->tail_groups,oldoutputs=v7->tail_outputs;
 uint64_t np=lo[cells-1],start=0;
 uint32_t *ps=malloc((np+1)*sizeof(uint32_t)),*pinv=malloc((np+1)*sizeof(uint32_t));if(!ps||!pinv){free(ps);free(pinv);free(inv);return 0;}
 uint64_t kk=0;for(uint64_t j=1;j<cells;j++)if(lo[j]!=lo[j-1]){ps[kk]=val[j];pinv[kk]=UINT32_MAX/val[j];kk++;if(val[j]<=cut)start++;}
 if(kk!=np){free(ps);free(pinv);free(inv);return 0;}
 bytes+=(np+1)*8;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;
 /* Interchange the late triangular sum. Original correction counts
  * triples (q,p,k) with q < p, q <= k, q*p*k <= x. For fixed q,
  * k=q is a separate boundary; p,k>q are symmetric. Count the upper
  * triangle twice minus its diagonal. All queried k <= floor(sqrt(x)),
  * since p,q > floor(sqrt(r)). No extra prime enumeration. */
 uint64_t total=0,terms=0,diagonal=0,boundaries=0;
 for(uint64_t j=start;j<np;j++){
  uint32_t p=ps[j];total-=(uint32_t)(hi[lookupcompactv2(a,p)]-(uint32_t)j);v7->tail_rows++;v7->tail_sources++;v7->tail_outputs++;
 }
 for(uint64_t i=start;i<np;i++){
  uint64_t q=ps[i],y=x/q;if(q*q>y)break;
  uint64_t z=y/q;if(z>r)z=r;
  uint64_t e=lo[lookupcompactv2(a,z)];if(e>i+1){total+=e-i-1;boundaries++;}
  uint64_t lim=root(y);if(lim>r)lim=r;
  uint64_t end=lo[lookupcompactv2(a,lim)];
  if(end<=i+1)continue;
  uint64_t sum=0;
  if(y<=UINT32_MAX){uint32_t yy=y;
   for(uint64_t j=i+1;j<end;j++){uint32_t p=ps[j],v=(uint32_t)(((uint64_t)yy*pinv[j])>>32);v+=(yy-v*p>=p);sum+=lo[map[(v-1)/2]];}
  }else{for(uint64_t j=i+1;j<end;j++)sum+=lo[lookupcompactv2(a,y/ps[j])];}
  uint64_t cnt=end-i-1;total+=2*sum-cnt*(i+1+end-1)-cnt;terms+=cnt;diagonal+=cnt;
 }
 hi[0]+=(uint32_t)total;v7->tail_terms+=terms;v7->tail_groups+=terms+boundaries;
 if(counts){counts[0]+=terms;counts[1]+=boundaries;counts[2]+=diagonal;}
 s->base.updates+=v7->tail_outputs-oldoutputs+v7->tail_groups-oldgroups; /* counted actual scalar subtraction groups; per chart call corrected below */
 free(ps);free(pinv);
 /* All high updates are in Z/(2^32). For x<=LIMIT the complete
  * prime count <=4,118,054,813<2^32 (verified fixed domain limit).
  * Thus the retained primary count lifts uniquely to an integer. */
 uint64_t first=hi[0];free(inv);a->hi[0]=first;
 #undef Q6
 *out=first;for(unsigned j=0;j<w->k;j++)*out+=x>=w->primes[j];return 1;
}

typedef struct {v12_stats base;uint64_t symmetric_terms,boundary_groups,diagonal_terms,retired_coordinates;} v14_stats;
int sc32_rank2_v14_count(void *handle,uint64_t x,int profile,uint64_t *out,v14_stats *stats){v2_chart a={0};v14_stats s={0};a.compact=1;wheel9 vw;uint64_t c[4]={0};if(!handle||!out||profile<0||profile>255||!initwheel9(&vw,handle,profile&7))return 0;int ok=countv14(x,&vw,&a,out,&s.base.base,1|((profile&16)?4:0)|((profile&32)?8:0)|((profile&64)?16:0)|((profile&128)?32:0),c);releasev2(&a);s.symmetric_terms=c[0];s.boundary_groups=c[1];s.diagonal_terms=c[2];s.retired_coordinates=c[3];if(stats)*stats=s;return ok;}
int sc32_rank2_v14_nth(void *handle,uint64_t n,int profile,uint64_t *out,v14_stats *stats){
 wheel9 vw;v14_stats s={0};v2_chart a={0};a.compact=1;uint64_t terms[4]={0};
 if(!n||!out||n>LIMIT||!handle||profile<0||profile>255||!initwheel9(&vw,handle,profile&7))return 0;
 v12_stats *v=&s.base;v9_stats *z=&v->base;z->base.wheel_bytes=sc32_rank2_v8_wheel_bytes(handle);z->virtual_rows=profile&3;int ok=0;
 if(n==1){*out=2;ok=1;goto done;}
 uint64_t x=n>=32?estimatev5(n):n*(3*(64-__builtin_clzll(n))+2)/4,c;if(x<3)x=3;if(x>LIMIT)x=LIMIT;
 z->base.base.base.base.initial_x=x;
 if(!countv14(x,&vw,&a,&c,z,1|((profile&16)?4:0)|((profile&32)?8:0)|((profile&64)?16:0)|((profile&128)?32:0),terms))goto done;
 z->base.base.base.base.initial_count=c;
 if(repairv2(x,c,n,&a,out,&z->base.base.base.base.base.base.base,budgetv2(x,1),1)){ok=1;z->base.base.base.base.one_chart=1;v->discarded_anchor=1;goto done;}
 {releasev2(&a);v9_stats f={0};ok=sc32_rank2_v9_nth(handle,n,profile&7,out,&f);v->fallback_calls=f.base.base.base.base.base.base.base.calls;z->base.base.base.base.base.base.base.calls+=v->fallback_calls;z->base.base.base.base.base.base.base.updates+=f.base.base.base.base.base.base.base.updates;}
 done:releasev2(&a);s.symmetric_terms=terms[0];s.boundary_groups=terms[1];s.diagonal_terms=terms[2];s.retired_coordinates=terms[3];if(stats)*stats=s;return ok;
}

/* V13 symmetry applied to V11's fixed-coordinate stack chart. The basis
 * is produced by this query, never a persistent prime table. */
#define SMALL14(W,K) \
static void countsmall14_##W(uint32_t x,uint32_t *lo,uint32_t *out,uint32_t *rout,small11_stats *s){ \
 const uint16_t *pref=prefix11_##W,*val=coords11_##W;const uint32_t *inv=inv11_##W;uint32_t hi[548],ps[548],ip[548]; \
 uint32_t r=root(x),cells=pref[r];*rout=r;s->calls++;if(x<2){*out=0;return;} \
 for(uint32_t i=0;i<cells;i++){uint32_t q=i?quot10(x,val[i],inv[i]):x;lo[i]=i;hi[i]=q/(W)*PHI11_##W+pref[q%(W)]-1;} \
 uint32_t cut=root(r);if(cells>1&&cut<val[1])cut=val[1]; \
 for(uint32_t j=1;j<cells&&val[j]<=cut;j++){uint32_t p=val[j];if(lo[j]==lo[j-1])continue;uint32_t before=lo[j-1],p2=p*p,last=x/p2;if(last>r)last=r;uint32_t lastidx=pref[last]-1,stop=r/p;if(stop>last)stop=last;uint32_t stopidx=pref[stop]-1,i=j+1; \
 hi[0]-=hi[j]-before;for(;i<=stopidx;i++)hi[i]-=hi[pref[val[i]*p]-1]-before; \
 uint32_t xp=x/p;for(;i<=lastidx;i++)hi[i]-=lo[pref[quot10(xp,val[i],inv[i])]-1]-before;s->updates+=lastidx>j?lastidx-j+1:1; \
 if(p2<=r){uint32_t min=pref[p2]-1;for(uint32_t k=cells;k-->min;)lo[k]-=lo[pref[quot10(val[k],p,inv[j])]-1]-before;s->updates+=cells-min;} \
 } \
 uint32_t np=0,start=0;for(uint32_t j=1;j<cells;j++)if(lo[j]!=lo[j-1]){ps[np]=val[j];ip[np++]=inv[j];start+=val[j]<=cut;} \
 uint32_t total=0;for(uint32_t j=start;j<np;j++){total-=hi[pref[ps[j]]-1]-j;s->updates++;} \
 for(uint32_t i=start;i<np;i++){uint32_t q=ps[i],y=quot10(x,q,ip[i]);if(q*q>y)break;uint32_t z=quot10(y,q,ip[i]);if(z>r)z=r;uint32_t e=lo[pref[z]-1];if(e>i+1)total+=e-i-1;uint32_t lim=root(y);if(lim>r)lim=r;uint32_t end=lo[pref[lim]-1];if(end<=i+1)continue; \
 uint32_t sum=0;for(uint32_t j=i+1;j<end;j++)sum+=lo[pref[quot10(y,ps[j],ip[j])]-1];uint32_t cnt=end-i-1;total+=2*sum-cnt*(i+end+1);s->updates+=cnt; \
 } \
 uint32_t c=hi[0]+total;static const unsigned pp[]={2,3,5,7,11,13};for(unsigned j=0;j<K;j++)c+=x>=pp[j];*out=c; \
} \
static uint64_t nthsmall14_##W(uint64_t n,small11_stats *s){ \
 if(!n||n>100000)return 0;if(n==1){s->small_route=1;return 2;}uint32_t lo[548],r,c;uint32_t x=n>=32?(uint32_t)estimatev5(n):(uint32_t)(n*(3*(64-__builtin_clzll(n))+2)/4);if(x<3)x=3;if(x>SMALL11_LIMIT-8192)return 0; \
 s->small_route=1;s->initial_x=x;s->peak_bytes=4*548*4+4096;countsmall14_##W(x,lo,&c,&r,s);s->initial_count=c;uint64_t p=repairsmall11_##W(x,c,n,lo,r,s);if(p)s->one_chart=1;return p; \
}
SMALL14(30,3)
SMALL14(210,4)
SMALL14(2310,5)
SMALL14(30030,6)
#undef SMALL14
uint64_t sc32_rank2_v14_small_count(uint32_t x,int mode){if(x>SMALL11_LIMIT||mode<0||mode>3)return UINT64_MAX;if(x<2)return 0;small11_stats s={0};uint32_t c,r,lo[548];switch(mode){case 0:countsmall14_30(x,lo,&c,&r,&s);break;case 1:countsmall14_210(x,lo,&c,&r,&s);break;case 2:countsmall14_2310(x,lo,&c,&r,&s);break;case 3:countsmall14_30030(x,lo,&c,&r,&s);break;default:return UINT64_MAX;}return c;}
uint64_t sc32_rank2_v14_small(uint64_t n,int mode,small11_stats *stats){small11_stats s={0};uint64_t p=0;switch(mode){case 0:p=nthsmall14_30(n,&s);break;case 1:p=nthsmall14_210(n,&s);break;case 2:p=nthsmall14_2310(n,&s);break;case 3:p=nthsmall14_30030(n,&s);break;}if(stats)*stats=s;return p;}
