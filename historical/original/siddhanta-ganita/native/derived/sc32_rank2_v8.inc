/* SC32-R2-V8: consolidate early exclusion rows into a compact reusable
 * periodic arithmetic wheel. Wheel data contain only coprimality, not prime
 * ranks. A bit represents an odd residue; prefix per word gives exact rank. */
typedef struct {wheel w;uint64_t *bits;uint32_t *prefix;uint64_t words,inv;} wheel8;
typedef struct {v7_stats base;uint64_t seed_cells,wheel_rows,wheel_bytes;} v8_stats;
static void freewheel8(wheel8 *cw){if(cw){free(cw->bits);free(cw->prefix);free(cw);}}
void *sc32_rank2_v8_init(int mode){static const unsigned ps[]={2,3,5,7,11,13,17,19};if(mode<1||mode>6)return NULL;wheel8 *cw=calloc(1,sizeof(*cw));if(!cw)return NULL;wheel *w=&cw->w;w->w=1;w->k=mode+2;for(unsigned i=0;i<w->k;i++){w->primes[i]=ps[i];w->w*=ps[i];}
 uint64_t n=w->w/2;cw->words=(n+63)/64;cw->bits=malloc(cw->words*8);cw->prefix=malloc((cw->words+1)*4);if(!cw->bits||!cw->prefix){freewheel8(cw);return NULL;}/* Fold a preceding wheel by replication, then remove only the new
  * prime row. Non-word-aligned periods are handled by two-word shifts. */
 if(mode>=4){wheel8 *prev=sc32_rank2_v8_init(mode-1);if(!prev){freewheel8(cw);return NULL;}memset(cw->bits,0,cw->words*8);uint64_t period=prev->w.w/2;unsigned p=ps[w->k-1];
  for(unsigned b=0;b<p;b++){uint64_t offset=b*period,word=offset>>6;unsigned shift=offset&63;for(uint64_t j=0;j<prev->words;j++){uint64_t z=prev->bits[j];cw->bits[word+j]|=z<<shift;if(shift&&word+j+1<cw->words)cw->bits[word+j+1]|=z>>(64-shift);}}
  freewheel8(prev);for(uint64_t i=p/2;i<n;i+=p)cw->bits[i>>6]&=~(UINT64_C(1)<<(i&63));
 }else{memset(cw->bits,255,cw->words*8);for(unsigned j=1;j<w->k;j++){unsigned p=ps[j];for(uint64_t i=p/2;i<n;i+=p)cw->bits[i>>6]&=~(UINT64_C(1)<<(i&63));}}
 if(n%64)cw->bits[cw->words-1]&=(UINT64_C(1)<<(n%64))-1;
 cw->prefix[0]=0;for(uint64_t i=0;i<cw->words;i++)cw->prefix[i+1]=cw->prefix[i]+__builtin_popcountll(cw->bits[i]);w->phi=cw->prefix[cw->words];cw->inv=UINT64_MAX/w->w;return cw;}
void sc32_rank2_v8_free(void *p){freewheel8(p);}
static inline uint64_t rankwheel8(const wheel8 *cw,uint64_t v){uint64_t q=divv6(v,cw->w.w,cw->inv),rem=v-q*cw->w.w,n=(rem+1)/2,i=n>>6;uint64_t result=q*cw->w.phi+cw->prefix[i];if(n&63)result+=__builtin_popcountll(cw->bits[i]&((UINT64_C(1)<<(n&63))-1));return result;}
uint64_t sc32_rank2_v8_wheel_probe(void *p,uint64_t v){return p?rankwheel8(p,v):0;}
uint64_t sc32_rank2_v8_wheel_bytes(void *p){wheel8 *cw=p;return cw?sizeof(*cw)+cw->words*12+4:0;}
static int countv8(uint64_t x,const wheel8 *cw,v2_chart *a,uint64_t *out,v8_stats *st,int profile){
 const wheel *w=&cw->w;v3_stats *s=&st->base.base.base.base.base;v7_stats *v7=&st->base;
 if(x<3){*out=x==2;return 1;}if(x>LIMIT)return 0;uint64_t r=root(x),cells=rankwheel8(cw,r);
 if(!allocv2(a,cells,(r+1)/2))return 0;a->r=r;a->cells=cells;a->w=w;s->base.calls++;st->seed_cells+=2*cells;st->wheel_rows+=w->k;
 if(2*cells>s->base.peak_cells)s->base.peak_cells=2*cells;uint64_t bytes=a->cap*16+a->mapcap*4;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;
 uint32_t *lo=a->lo,*val=a->val,*map=a->map;uint32_t *hi=(uint32_t*)a->hi;
 /* Only the coordinates and their index map are invariant across probes.
  * Counts themselves depend on x and are rebuilt. Odd v and v+1 share the
  * same predecessor. Extend the map only beyond its current high-water mark. */
 s->base.map_reused+=r<a->built?r:a->built;if(r>a->built){s->base.map_positions+=r-a->built;uint32_t k=a->built_cells;uint64_t v=(a->built+1)|1;uint64_t i=(v/2)%(w->w/2);
  for(;v<=r;v+=2){if((cw->bits[i>>6]>>(i&63))&1)val[k++]=v;map[(v-1)/2]=k-1;if(++i==w->w/2)i=0;}a->built=r;a->built_cells=k;
 }
 uint64_t *inv=NULL;if(1){inv=malloc(cells*8);if(!inv)return 0;inv[0]=0;for(uint64_t i=1;i<cells;i++)inv[i]=UINT64_MAX/val[i];st->base.base.reciprocal_entries+=cells;bytes+=cells*8;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;}
 #define Q6(Z,I) ((inv)?divv6((Z),val[(I)],inv[(I)]):(Z)/val[(I)])
 for(uint64_t i=0;i<cells;i++){lo[i]=i;uint64_t q=Q6(x,i);hi[i]=rankwheel8(cw,q)-1;}
 uint64_t cut=root(r);if(cells>1&&cut<val[1])cut=val[1];
 for(uint64_t j=1;j<cells;j++){uint64_t p=val[j];if(p>cut)break;if(p<=w->primes[w->k-1]||lo[j]==lo[j-1])continue;
  uint32_t before=lo[j-1];uint64_t p2=p*p,last=x/p2;if(last>r)last=r;uint64_t lastidx=lookupcompactv2(a,last),split=r/p,stop=split<last?split:last,stopidx=lookupcompactv2(a,stop),i=0;
  /* Denominators d<=p cannot be read in a future row q>p, because
   * the high source denominator is a positive multiple of q.
   * Retain cells 0 and 1 for final count and V4 fallback anchor. */
  uint64_t prevret=st->base.base.retired_updates;uint64_t retired=j+1;if(retired<2)retired=2;
  uint64_t keep=lastidx<1?lastidx:1;
  for(i=0;i<=keep;i++){
   if(i<=stopidx)hi[i]-=hi[lookupcompactv2(a,val[i]*p)]-before;
   else hi[i]-=lo[lookupcompactv2(a,Q6(x/p,i))]-before;
  }
  if(retired>i){uint64_t skip=retired-i;if(skip>lastidx+1-i)skip=lastidx+1-i;st->base.base.retired_updates+=skip;i+=skip;}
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
  s->base.updates+=lastidx+1-(st->base.base.retired_updates-prevret);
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
 uint64_t h=cells>1?val[1]:0;
 for(uint64_t j=start;j<np;j++){
  uint64_t p=ps[j];v7->tail_rows++;
  uint32_t z=sourcev7(x,p,j,start,a,hi,ps,inv,pinv,profile,v7);v7->tail_sources++;
  hi[0]-=z-(uint32_t)j;v7->tail_outputs++;
  if(h&&p*p<=x/h){uint64_t d=h*p;if(d<=r){z=sourcev7(x,d,j,start,a,hi,ps,inv,pinv,profile,v7);v7->tail_sources++;}else z=lo[lookupcompactv2(a,x/d)];hi[1]-=z-(uint32_t)j;v7->tail_outputs++;}
 }
 s->base.updates+=v7->tail_outputs-oldoutputs+v7->tail_groups-oldgroups; /* counted actual scalar subtraction groups; per chart call corrected below */
 free(ps);free(pinv);
 /* All high updates are in Z/(2^32). For x<=LIMIT the complete
  * prime count <=4,118,054,813<2^32 (verified fixed domain limit).
  * Thus the two retained final counts lift uniquely to integers.
  * Save both before writing back through the original 64-bit view. */
 uint64_t first=hi[0],second=cells>1?hi[1]:0;free(inv);a->hi[0]=first;if(cells>1)a->hi[1]=second;
 #undef Q6
 *out=first;for(unsigned j=0;j<w->k;j++)*out+=x>=w->primes[j];return 1;
}
int sc32_rank2_v8_nth(void *handle,uint64_t n,int profile,uint64_t *out,v8_stats *stats){
 const wheel8 *cw=handle;v8_stats s={0};v2_chart a={0};a.compact=1;
 if(!n||!out||n>LIMIT||!cw||profile<0||profile>3)return 0;
 s.wheel_bytes=sc32_rank2_v8_wheel_bytes(handle);int ok=0;if(n==1){*out=2;ok=1;goto end;}
 uint64_t lo=1,lc=0,hi=LIMIT,hc=0,x,c,px=0,pc=0;
 x=n*(3*(64-__builtin_clzll(n))+2)/4;if(x>LIMIT)x=LIMIT;if(x<3)x=3;
 if(n>=32){x=estimatev5(n);s.base.base.base.calibrated=1;}
 s.base.base.base.initial_x=x;
 for(unsigned it=0;;it++){
  if(x<=lo||x>hi)x=lo+(hi-lo)/2;if(x<=lo)x=lo+1;
  if(!(countv8(x,cw,&a,&c,&s,profile)))goto end;
  if(!it)s.base.base.base.initial_count=c;
  if(repairv2(x,c,n,&a,out,&s.base.base.base.base.base.base,budgetv2(x,1),1)){ok=1;goto end;}
  if(c<n){lo=x;lc=c;if(x==LIMIT)goto end;}else{hi=x;hc=c;}
  if(a.cells>=2){uint64_t q,qc=anchorv4(x,&a,1,&q);s.base.base.base.base.anchors_used++;
   if(q>lo&&q<hi){if(qc<n){lo=q;lc=qc;}else{hi=q;hc=qc;}}}
  if(hi-lo==1){if(hc==n){*out=hi;ok=1;}goto end;}
  uint64_t next=0;
  /* Local secant of actual full probes, otherwise chart's high anchors. */
  if(px&&pc!=c){__int128 z=(__int128)x+((__int128)n-c)*((__int128)x-px)/((__int128)c-pc);if(z>lo&&z<hi)next=(uint64_t)z;}
  if(!next)next=choosev4(n,x,c,&a,&s.base.base.base.base);
  if(next<=lo||next>=hi){if(hc>lc)next=lo+(uint64_t)(((__uint128_t)(n-lc)*(hi-lo))/(hc-lc));else next=x>LIMIT/2?LIMIT:x*2;}
  if(it%8==7||next<=lo||next>=hi){if(!hc&&next==LIMIT){}else next=lo+(hi-lo)/2;}
  px=x;pc=c;x=next;
 }
 end:if(ok&&s.base.base.base.base.base.base.calls==1)s.base.base.base.one_chart=1;releasev2(&a);if(stats)*stats=s;return ok;
}

int sc32_rank2_v8_count(void *handle,uint64_t x,int profile,uint64_t *out,v8_stats *stats){v2_chart a={0};v8_stats s={0};a.compact=1;if(!handle||!out||profile<0||profile>3)return 0;s.wheel_bytes=sc32_rank2_v8_wheel_bytes(handle);int ok=countv8(x,handle,&a,out,&s,profile);releasev2(&a);if(stats)*stats=s;return ok;}
