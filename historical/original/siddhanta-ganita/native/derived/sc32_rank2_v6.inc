/* Extended wheel initialization, V6 only. Earlier wheel modes unchanged. */
static int initv6(wheel *w,int mode){if(mode<=3)return init(w,mode);if(mode>5)return 0;static const unsigned ps[]={2,3,5,7,11,13,17};memset(w,0,sizeof(*w));w->k=mode+2;w->w=1;for(unsigned j=0;j<w->k;j++){w->primes[j]=ps[j];w->w*=ps[j];}w->prefix=calloc(w->w+1,sizeof(unsigned));if(!w->prefix)return 0;for(unsigned j=0;j<w->k;j++){unsigned p=ps[j];for(unsigned i=p;i<=w->w;i+=p)w->prefix[i]=1;}unsigned z=0;for(unsigned i=1;i<=w->w;i++){z+=!w->prefix[i];w->prefix[i]=z;}w->phi=z;return 1;}
/* SC32-R2-V6: retire high cells after last possible read. */
typedef struct {v5_stats base;uint64_t retired_updates,lpf_marks,reciprocal_entries;} v6_stats;
static int countv6(uint64_t x,const wheel *w,v2_chart *a,uint64_t *out,v6_stats *st,int profile){
 v3_stats *s=&st->base.base.base;
 if(x<3){*out=x==2;return 1;}if(x>LIMIT)return 0;uint64_t r=root(x),cells=r/w->w*w->phi+w->prefix[r%w->w];
 if(!allocv2(a,cells,(r+1)/2))return 0;a->r=r;a->cells=cells;a->w=w;s->base.calls++;
 if(2*cells>s->base.peak_cells)s->base.peak_cells=2*cells;uint64_t bytes=a->cap*16+a->mapcap*4;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;
 uint32_t *lo=a->lo,*val=a->val,*map=a->map;uint64_t *hi=a->hi;
 /* Only the coordinates and their index map are invariant across probes.
  * Counts themselves depend on x and are rebuilt. Odd v and v+1 share the
  * same predecessor. Extend the map only beyond its current high-water mark. */
 s->base.map_reused+=r<a->built?r:a->built;if(r>a->built){s->base.map_positions+=r-a->built;uint32_t k=a->built_cells;uint64_t v=a->built+1;
  for(;v<=r;v++){unsigned res=(v-1)%w->w+1;if(w->prefix[res]!=w->prefix[res-1])val[k++]=v;
   if(v&1)map[(v-1)/2]=k-1;
  }a->built=r;a->built_cells=k;
 }
 for(uint64_t i=0;i<cells;i++){lo[i]=i;uint64_t q=x/val[i];hi[i]=q/w->w*w->phi+w->prefix[q%w->w]-1;}
 for(uint64_t j=1;j<cells;j++){uint64_t p=val[j];if(p<=w->primes[w->k-1]||lo[j]==lo[j-1])continue;
  uint32_t before=lo[j-1];uint64_t p2=p*p,last=x/p2;if(last>r)last=r;uint64_t lastidx=lookupcompactv2(a,last),split=r/p,stop=split<last?split:last,stopidx=lookupcompactv2(a,stop),i=0;
  /* Denominators d<=p cannot be read in a future row q>p, because
   * the high source denominator is a positive multiple of q.
   * Retain cells 0 and 1 for final count and V4 fallback anchor. */
  uint64_t prevret=st->retired_updates;uint64_t retired=j+1;if(retired<2)retired=2;
  uint64_t keep=lastidx<1?lastidx:1;
  for(i=0;i<=keep;i++){
   if(i<=stopidx)hi[i]-=hi[lookupcompactv2(a,val[i]*p)]-before;
   else hi[i]-=lo[lookupcompactv2(a,(x/p)/val[i])]-before;
  }
  if(retired>i){uint64_t skip=retired-i;if(skip>lastidx+1-i)skip=lastidx+1-i;st->retired_updates+=skip;i+=skip;}
  for(;i<=stopidx;i++)hi[i]-=hi[lookupcompactv2(a,val[i]*p)]-before;
  uint64_t xp=x/p,groupidx=lastidx+1;
  unsigned factor=profile==1?2:4;
  if(last*last>(uint64_t)factor*factor*xp){uint64_t cut=factor*root(xp);if(cut<last){groupidx=lookupcompactv2(a,cut)+1;if(groupidx<i)groupidx=i;}}
  if(xp<=UINT32_MAX){uint32_t z=xp;for(;i<groupidx;i++)hi[i]-=lo[lookupcompactv2(a,z/val[i])]-before;}
  else{for(;i<groupidx;i++)hi[i]-=lo[lookupcompactv2(a,xp/val[i])]-before;}
  if(i<=lastidx && xp<=UINT32_MAX){uint32_t z=xp,l=last;for(;i<=lastidx;){uint32_t q=lookupcompactv2(a,z/val[i]),endval=z/val[q];uint64_t end=lookupcompactv2(a,endval>l?l:endval),delta=lo[q]-before;
   s->group_runs++;s->group_cells+=end-i+1;for(;i<=end;i++)hi[i]-=delta;
  }}else for(;i<=lastidx;){uint64_t q=lookupcompactv2(a,xp/val[i]),endval=xp/val[q],end=lookupcompactv2(a,endval>last?last:endval),delta=lo[q]-before;
   s->group_runs++;s->group_cells+=end-i+1;for(;i<=end;i++)hi[i]-=delta;
  }
  s->base.updates+=lastidx+1-(st->retired_updates-prevret);
  if(p2<=r){uint64_t min=lookupcompactv2(a,p2);
   uint64_t i=cells-1; /* p² itself is a wheel survivor */
   while(i>=min){uint64_t q=lookupcompactv2(a,val[i]/p),first=(uint64_t)val[q]*p;if(first<p2)first=p2;uint64_t firstidx=lookupcompactv2(a,first-1)+1,delta=lo[q]-before;
    do{lo[i]-=(uint32_t)delta;if(i==firstidx)break;--i;}while(1);
    if(i==min)break;--i;
   }s->base.updates+=cells-min;


  }
 }

 *out=hi[0];for(unsigned j=0;j<w->k;j++)*out+=x>=w->primes[j];return 1;
}
static inline uint64_t divv6(uint64_t x,uint32_t d,uint64_t inv){if(d==1)return x;uint64_t q=(uint64_t)(((__uint128_t)x*inv)>>64);return q+(x-q*d>=d);}
static int countv6_fast(uint64_t x,const wheel *w,v2_chart *a,uint64_t *out,v6_stats *st,int profile){
 v3_stats *s=&st->base.base.base;
 if(x<3){*out=x==2;return 1;}if(x>LIMIT)return 0;uint64_t r=root(x),cells=r/w->w*w->phi+w->prefix[r%w->w];
 if(!allocv2(a,cells,(r+1)/2))return 0;a->r=r;a->cells=cells;a->w=w;s->base.calls++;
 if(2*cells>s->base.peak_cells)s->base.peak_cells=2*cells;uint64_t bytes=a->cap*16+a->mapcap*4;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;
 uint32_t *lo=a->lo,*val=a->val,*map=a->map;uint32_t *hi=(uint32_t*)a->hi;
 /* Only the coordinates and their index map are invariant across probes.
  * Counts themselves depend on x and are rebuilt. Odd v and v+1 share the
  * same predecessor. Extend the map only beyond its current high-water mark. */
 s->base.map_reused+=r<a->built?r:a->built;if(r>a->built){s->base.map_positions+=r-a->built;uint32_t k=a->built_cells;uint64_t v=a->built+1;
  for(;v<=r;v++){unsigned res=(v-1)%w->w+1;if(w->prefix[res]!=w->prefix[res-1])val[k++]=v;
   if(v&1)map[(v-1)/2]=k-1;
  }a->built=r;a->built_cells=k;
 }
 uint64_t *inv=NULL;if(profile&1){inv=malloc(cells*8);if(!inv)return 0;inv[0]=0;for(uint64_t i=1;i<cells;i++)inv[i]=UINT64_MAX/val[i];st->reciprocal_entries+=cells;bytes+=cells*8;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;}
 #define Q6(Z,I) ((inv)?divv6((Z),val[(I)],inv[(I)]):(Z)/val[(I)])
 for(uint64_t i=0;i<cells;i++){lo[i]=i;uint64_t q=Q6(x,i);hi[i]=q/w->w*w->phi+w->prefix[q%w->w]-1;}
 for(uint64_t j=1;j<cells;j++){uint64_t p=val[j];if(p<=w->primes[w->k-1]||lo[j]==lo[j-1])continue;
  uint32_t before=lo[j-1];uint64_t p2=p*p,last=x/p2;if(last>r)last=r;uint64_t lastidx=lookupcompactv2(a,last),split=r/p,stop=split<last?split:last,stopidx=lookupcompactv2(a,stop),i=0;
  /* Denominators d<=p cannot be read in a future row q>p, because
   * the high source denominator is a positive multiple of q.
   * Retain cells 0 and 1 for final count and V4 fallback anchor. */
  uint64_t prevret=st->retired_updates;uint64_t retired=(profile&2)?j+1:2;if(retired<2)retired=2;
  uint64_t keep=lastidx<1?lastidx:1;
  for(i=0;i<=keep;i++){
   if(i<=stopidx)hi[i]-=hi[lookupcompactv2(a,val[i]*p)]-before;
   else hi[i]-=lo[lookupcompactv2(a,Q6(x/p,i))]-before;
  }
  if(retired>i){uint64_t skip=retired-i;if(skip>lastidx+1-i)skip=lastidx+1-i;st->retired_updates+=skip;i+=skip;}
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
  s->base.updates+=lastidx+1-(st->retired_updates-prevret);
  if(p2<=r){uint64_t min=lookupcompactv2(a,p2);
   uint64_t i=cells-1; /* p² itself is a wheel survivor */
   while(i>=min){uint64_t q=lookupcompactv2(a,val[i]/p),first=(uint64_t)val[q]*p;if(first<p2)first=p2;uint64_t firstidx=lookupcompactv2(a,first-1)+1,delta=lo[q]-before;
    do{lo[i]-=(uint32_t)delta;if(i==firstidx)break;--i;}while(1);
    if(i==min)break;--i;
   }s->base.updates+=cells-min;


  }
 }

 /* All high updates are in Z/(2^32). For x<=LIMIT the complete
  * prime count <=4,118,054,813<2^32 (verified fixed domain limit).
  * Thus the two retained final counts lift uniquely to integers.
  * Save both before writing back through the original 64-bit view. */
 uint64_t first=hi[0],second=cells>1?hi[1]:0;free(inv);a->hi[0]=first;if(cells>1)a->hi[1]=second;
 #undef Q6
 *out=first;for(unsigned j=0;j<w->k;j++)*out+=x>=w->primes[j];return 1;
}
static int countv6_lpf(uint64_t x,const wheel *w,v2_chart *a,uint64_t *out,v6_stats *st,int profile){
 v3_stats *s=&st->base.base.base;
 if(x<3){*out=x==2;return 1;}if(x>LIMIT)return 0;uint64_t r=root(x),cells=r/w->w*w->phi+w->prefix[r%w->w];
 if(!allocv2(a,cells,(r+1)/2))return 0;a->r=r;a->cells=cells;a->w=w;s->base.calls++;
 if(2*cells>s->base.peak_cells)s->base.peak_cells=2*cells;uint64_t bytes=a->cap*16+a->mapcap*4;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;
 uint32_t *lo=a->lo,*val=a->val,*map=a->map;uint64_t *hi=a->hi;
 /* Only the coordinates and their index map are invariant across probes.
  * Counts themselves depend on x and are rebuilt. Odd v and v+1 share the
  * same predecessor. Extend the map only beyond its current high-water mark. */
 s->base.map_reused+=r<a->built?r:a->built;if(r>a->built){s->base.map_positions+=r-a->built;uint32_t k=a->built_cells;uint64_t v=a->built+1;
  for(;v<=r;v++){unsigned res=(v-1)%w->w+1;if(w->prefix[res]!=w->prefix[res-1])val[k++]=v;
   if(v&1)map[(v-1)/2]=k-1;
  }a->built=r;a->built_cells=k;
 }
 for(uint64_t i=0;i<cells;i++){lo[i]=i;uint64_t q=x/val[i];hi[i]=q/w->w*w->phi+w->prefix[q%w->w]-1;}
 /* Last-reader chart: largest prime factor of each denominator. Build
  * using existing wheel coordinates and divisor multiplication, up to sqrt(x). */
 uint32_t *lp=calloc(cells,4),*active=malloc(cells*4);if(!lp||!active){free(lp);free(active);return 0;}
 for(uint64_t j=1;j<cells;j++)if(!lp[j]){uint64_t p=val[j];for(uint64_t i=0;i<cells&&val[i]<=r/p;i++){lp[lookupcompactv2(a,val[i]*p)]=p;st->lpf_marks++;}}
 lp[0]=UINT32_MAX;if(cells>1)lp[1]=UINT32_MAX;for(uint64_t i=0;i<cells;i++)active[i]=i;
 uint64_t active_n=cells;bytes+=cells*8;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;
 for(uint64_t j=1;j<cells;j++){uint64_t p=val[j];if(p<=w->primes[w->k-1]||lo[j]==lo[j-1])continue;
  uint32_t before=lo[j-1];uint64_t p2=p*p,last=x/p2;if(last>r)last=r;uint64_t lastidx=lookupcompactv2(a,last),split=r/p,stop=split<last?split:last,stopidx=lookupcompactv2(a,stop),i=0;
  uint64_t xp=x/p,used=0,k=0,oldret=st->retired_updates;
  /* The active list is ordered, so the row still reads unmodified sources.
   * Cells no longer updated are not removed from storage; their final
   * required state remains readable by the last consumer. */
  while(k<active_n&&active[k]<=stopidx){uint32_t i=active[k++];if(lp[i]<=p){st->retired_updates++;continue;}hi[i]-=hi[lookupcompactv2(a,(uint64_t)val[i]*p)]-before;active[used++]=i;}
  uint64_t groupidx=lastidx+1;
  unsigned factor=profile==3?2:4;
  if(last*last>(uint64_t)factor*factor*xp){uint64_t cut=factor*root(xp);if(cut<last)groupidx=lookupcompactv2(a,cut)+1;}
  if(xp<=UINT32_MAX){uint32_t z=xp;while(k<active_n&&active[k]<groupidx){uint32_t i=active[k++];if(lp[i]<=p){st->retired_updates++;continue;}hi[i]-=lo[lookupcompactv2(a,z/val[i])]-before;active[used++]=i;}}
  else{while(k<active_n&&active[k]<groupidx){uint32_t i=active[k++];if(lp[i]<=p){st->retired_updates++;continue;}hi[i]-=lo[lookupcompactv2(a,xp/val[i])]-before;active[used++]=i;}}
  while(k<active_n&&active[k]<=lastidx){uint32_t i=active[k];uint64_t q=lookupcompactv2(a,xp/val[i]),endval=xp/val[q],end=lookupcompactv2(a,endval>last?last:endval),delta=lo[q]-before;s->group_runs++;
   do{i=active[k++];if(lp[i]<=p){st->retired_updates++;continue;}hi[i]-=delta;active[used++]=i;s->group_cells++;}while(k<active_n&&active[k]<=end);
  }
  /* All omitted active indices are beyond the monotone last update bound. */
  active_n=used;s->base.updates+=used;
  /* Track skipped baseline updates, including previously retired cells. */
  st->retired_updates=oldret+lastidx+1-used;
  if(p2<=r){uint64_t min=lookupcompactv2(a,p2);
   uint64_t i=cells-1; /* p² itself is a wheel survivor */
   while(i>=min){uint64_t q=lookupcompactv2(a,val[i]/p),first=(uint64_t)val[q]*p;if(first<p2)first=p2;uint64_t firstidx=lookupcompactv2(a,first-1)+1,delta=lo[q]-before;
    do{lo[i]-=(uint32_t)delta;if(i==firstidx)break;--i;}while(1);
    if(i==min)break;--i;
   }s->base.updates+=cells-min;


  }
 }

 free(lp);free(active);
 *out=hi[0];for(unsigned j=0;j<w->k;j++)*out+=x>=w->primes[j];return 1;
}
int sc32_rank2_v6_nth(uint64_t n,int mode,int profile,uint64_t *out,v6_stats *stats){
 wheel w;v6_stats s={0};v2_chart a={0};a.compact=1;
 if(!n||!out||n>LIMIT||mode<1||mode>5||profile<0||profile>7||!initv6(&w,mode))return 0;
 int ok=0;if(n==1){*out=2;ok=1;goto end;}
 uint64_t lo=1,lc=0,hi=LIMIT,hc=0,x,c,px=0,pc=0;
 x=n*(3*(64-__builtin_clzll(n))+2)/4;if(x>LIMIT)x=LIMIT;if(x<3)x=3;
 if(n>=32){x=estimatev5(n);s.base.calibrated=1;}
 s.base.initial_x=x;
 for(unsigned it=0;;it++){
  if(x<=lo||x>hi)x=lo+(hi-lo)/2;if(x<=lo)x=lo+1;
  if(!(profile>=4?countv6_fast(x,&w,&a,&c,&s,profile):profile>=2?countv6_lpf(x,&w,&a,&c,&s,profile):countv6(x,&w,&a,&c,&s,profile)))goto end;
  if(!it)s.base.initial_count=c;
  if(repairv2(x,c,n,&a,out,&s.base.base.base.base,budgetv2(x,1),1)){ok=1;goto end;}
  if(c<n){lo=x;lc=c;if(x==LIMIT)goto end;}else{hi=x;hc=c;}
  if(a.cells>=2){uint64_t q,qc=anchorv4(x,&a,1,&q);s.base.base.anchors_used++;
   if(q>lo&&q<hi){if(qc<n){lo=q;lc=qc;}else{hi=q;hc=qc;}}}
  if(hi-lo==1){if(hc==n){*out=hi;ok=1;}goto end;}
  uint64_t next=0;
  /* Local secant of actual full probes, otherwise chart's high anchors. */
  if(px&&pc!=c){__int128 z=(__int128)x+((__int128)n-c)*((__int128)x-px)/((__int128)c-pc);if(z>lo&&z<hi)next=(uint64_t)z;}
  if(!next)next=choosev4(n,x,c,&a,&s.base.base);
  if(next<=lo||next>=hi){if(hc>lc)next=lo+(uint64_t)(((__uint128_t)(n-lc)*(hi-lo))/(hc-lc));else next=x>LIMIT/2?LIMIT:x*2;}
  if(it%8==7||next<=lo||next>=hi){if(!hc&&next==LIMIT){}else next=lo+(hi-lo)/2;}
  px=x;pc=c;x=next;
 }
 end:if(ok&&s.base.base.base.base.calls==1)s.base.one_chart=1;releasev2(&a);free(w.prefix);if(stats)*stats=s;return ok;
}

int sc32_rank2_v6_count(uint64_t x,int mode,int profile,uint64_t *out,v6_stats *stats){wheel w;v2_chart a={0};v6_stats s={0};a.compact=1;if(!out||mode<1||mode>5||profile<0||profile>7||!initv6(&w,mode))return 0;int ok=profile>=4?countv6_fast(x,&w,&a,out,&s,profile):profile>=2?countv6_lpf(x,&w,&a,out,&s,profile):countv6(x,&w,&a,out,&s,profile);releasev2(&a);free(w.prefix);if(stats)*stats=s;return ok;}

/* Audit exact reciprocal quotient on odd denominators. */
uint64_t sc32_rank2_v6_div_probe(uint64_t x,uint32_t d){if(!d||!(d&1))return UINT64_MAX;return divv6(x,d,UINT64_MAX/d);}
