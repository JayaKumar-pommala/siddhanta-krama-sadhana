/* V10: common quotient corrections for primary/anchor tail states, and
 * optional paired early rows. No additional wheel period or prime table. */
typedef struct {v9_stats base;uint64_t shared_terms,paired_rows,paired_cells,transform_cells,paired_sources;} v10_stats;
static inline uint32_t get10(uint64_t x,uint64_t d,const v2_chart *a,const uint32_t *hi){return d<=a->r?hi[lookupcompactv2(a,d)]:a->lo[lookupcompactv2(a,x/d)];}
static void lowrow10(v2_chart *a,uint64_t p,uint32_t before){uint32_t *lo=a->lo,*val=a->val;uint64_t p2=p*p,min=lookupcompactv2(a,p2),i=a->cells-1;
 while(i>=min){uint64_t q=lookupcompactv2(a,val[i]/p),first=(uint64_t)val[q]*p;if(first<p2)first=p2;uint64_t firstidx=lookupcompactv2(a,first-1)+1;uint32_t delta=lo[q]-before;
 do{lo[i]-=delta;if(i==firstidx)break;--i;}while(1);if(i==min)break;--i;}}
/* Apply two adjacent divisor rows from the pre-row states. Both source
 * coordinates are untouched in ascending high / descending low order. */
static int pairrow10(uint64_t x,uint64_t p,uint64_t j,uint64_t q,uint64_t k,v2_chart *a,uint32_t *hi,const uint64_t *inv,v10_stats *st,v3_stats *s){
 uint64_t r=a->r,p2=p*p,q2=q*q,lim=x/p2;if(lim>r)lim=r;uint64_t end=lookupcompactv2(a,lim);uint32_t bp=a->lo[j-1],bq=a->lo[k-1];
 uint64_t keep=end<1?end:1,skip=k+1;if(skip<2)skip=2;
 uint64_t xp=x/p,xq=x/q,xpq=xp/q,nested=xpq/p,split=r/p;
 /* q^2<=r guarantees both rows act on all high destinations. For
  * d>r/p both direct sources and the overlap source belong to low chart. */
 uint64_t splitidx=lookupcompactv2(a,split),nidx=lookupcompactv2(a,nested<r?nested:r);
 for(uint64_t i=0;i<=splitidx&&i<=end;i++){
  if(i>keep&&i<skip){i=skip-1;continue;}uint64_t d=a->val[i];
  uint32_t delta=get10(x,d*p,a,hi)-bp+get10(x,d*q,a,hi)-bq;
  if(d<=nested)delta-=get10(x,d*p*q,a,hi)-bp;hi[i]-=delta;st->paired_cells++;st->paired_sources+=2+(d<=nested);}
 uint64_t i=splitidx+1;if(i<skip)i=skip;
 uint32_t *lo=a->lo,*map=a->map,*val=a->val;
 for(;i<=end&&i<=nidx;i++){
  uint32_t ap=map[(divv6(xp,val[i],inv[i])-1)/2],aq=map[(divv6(xq,val[i],inv[i])-1)/2],apq=map[(divv6(xpq,val[i],inv[i])-1)/2];hi[i]-=lo[ap]+lo[aq]-lo[apq]-bq;st->paired_cells++;st->paired_sources+=3;}
 for(;i<=end;i++){
  uint32_t ap=map[(divv6(xp,val[i],inv[i])-1)/2],aq=map[(divv6(xq,val[i],inv[i])-1)/2];hi[i]-=lo[ap]+lo[aq]-bp-bq;st->paired_cells++;st->paired_sources+=2;}
 lowrow10(a,p,bp);lowrow10(a,q,bq);s->base.updates+=2*a->cells-lookupcompactv2(a,p2)-lookupcompactv2(a,q2)+end+1-(skip>keep+1?skip-keep-1:0);st->paired_rows+=2;return 1;
}
static uint64_t end10(uint64_t y,uint64_t j,uint64_t start,const v2_chart *a,const uint32_t *ps){uint64_t lim=root(y);if(lim>=ps[j])lim=ps[j]-1;if(lim<ps[start])return start;uint64_t end=a->lo[lookupcompactv2(a,lim)];return end>j?j:end;}
static inline uint32_t quot10(uint32_t y,uint32_t p,uint32_t inv){uint32_t v=(uint32_t)(((uint64_t)y*inv)>>32);return v+(y-v*p>=p);}
static int countv10(uint64_t x,const wheel9 *vw,v2_chart *a,uint64_t *out,v10_stats *st,int profile){
 const wheel8 *cw=vw->cw;const wheel *w=&vw->w;v3_stats *s=&st->base.base.base.base.base.base.base;v7_stats *v7=&st->base.base.base;
 if(x<3){*out=x==2;return 1;}if(x>LIMIT)return 0;uint64_t r=root(x),cells=rankwheel9(vw,r);
 if(!allocv2(a,cells,(r+1)/2))return 0;a->r=r;a->cells=cells;a->w=w;s->base.calls++;st->base.base.seed_cells+=2*cells;st->base.base.wheel_rows+=w->k;
 if(2*cells>s->base.peak_cells)s->base.peak_cells=2*cells;uint64_t bytes=a->cap*16+a->mapcap*4;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;
 uint32_t *lo=a->lo,*val=a->val,*map=a->map;uint32_t *hi=(uint32_t*)a->hi;
 /* Only the coordinates and their index map are invariant across probes.
  * Counts themselves depend on x and are rebuilt. Odd v and v+1 share the
  * same predecessor. Extend the map only beyond its current high-water mark. */
 s->base.map_reused+=r<a->built?r:a->built;if(r>a->built){s->base.map_positions+=r-a->built;uint32_t k=a->built_cells;uint64_t v=(a->built+1)|1;uint64_t i=(v/2)%(cw->w.w/2);
  for(;v<=r;v+=2){if(((cw->bits[i>>6]>>(i&63))&1)&&survive9(vw,v))val[k++]=v;map[(v-1)/2]=k-1;if(++i==cw->w.w/2)i=0;}a->built=r;a->built_cells=k;
 }
 uint64_t *inv=NULL;if(1){inv=malloc(cells*8);if(!inv)return 0;inv[0]=0;for(uint64_t i=1;i<cells;i++)inv[i]=UINT64_MAX/val[i];st->base.base.base.base.reciprocal_entries+=cells;bytes+=cells*8;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;}
 #define Q6(Z,I) ((inv)?divv6((Z),val[(I)],inv[(I)]):(Z)/val[(I)])
 /* Bounded prefix of the virtual chart, not a complete expanded period.
  * Cap to the physical period so construction is one memcpy plus new rows. */
 uint64_t win=vw->window&&vw->extra?4*r:0;if(win>cw->w.w)win=cw->w.w;uint64_t odd=(win+1)/2,words=(odd+63)/64;
 uint64_t *wb=words?malloc(words*8):NULL;uint32_t *wp=words?malloc((words+1)*4):NULL;
 if(words&&(!wb||!wp)){free(wb);free(wp);free(inv);return 0;}
 if(words){memcpy(wb,cw->bits,words*8);for(unsigned j=cw->w.k;j<w->k;j++){unsigned p=w->primes[j];for(uint64_t i=p/2;i<odd;i+=p){wb[i>>6]&=~(UINT64_C(1)<<(i&63));st->base.window_marks++;}}wp[0]=0;for(uint64_t i=0;i<words;i++)wp[i+1]=wp[i]+__builtin_popcountll(wb[i]);uint64_t wbsize=words*12+4;if(wbsize>st->base.window_bytes)st->base.window_bytes=wbsize;if(bytes+wbsize>s->base.peak_bytes)s->base.peak_bytes=bytes+wbsize;}
 for(uint64_t i=0;i<cells;i++){lo[i]=i;uint64_t q=Q6(x,i);if(words&&q<=win){uint64_t k=(q+1)/2,j=k>>6,z=wp[j];if(k&63)z+=__builtin_popcountll(wb[j]&((UINT64_C(1)<<(k&63))-1));hi[i]=z-1;st->base.window_hits++;}else{hi[i]=rankwheel9(vw,q)-1;st->base.virtual_terms+=vw->terms;}}
 free(wb);free(wp);
 uint64_t cut=root(r);if(cells>1&&cut<val[1])cut=val[1];
 for(uint64_t j=1;j<cells;j++){uint64_t p=val[j];if(p>cut)break;if(p<=w->primes[w->k-1]||lo[j]==lo[j-1])continue;
  if((profile&2)&&p*p<=r&&(!(profile&8)||p*p*p>4*r)){uint64_t k=j+1;while(k<cells&&val[k]<=cut&&lo[k]==lo[k-1])k++;if(k<cells&&val[k]<=cut&&val[k]<p*p&&((uint64_t)val[k]*val[k]<=r)){pairrow10(x,p,j,val[k],k,a,hi,inv,st,s);j=k;continue;}}
  uint32_t before=lo[j-1];uint64_t p2=p*p,last=x/p2;if(last>r)last=r;uint64_t lastidx=lookupcompactv2(a,last),split=r/p,stop=split<last?split:last,stopidx=lookupcompactv2(a,stop),i=0;
  /* Denominators d<=p cannot be read in a future row q>p, because
   * the high source denominator is a positive multiple of q.
   * Retain cells 0 and 1 for final count and V4 fallback anchor. */
  uint64_t prevret=st->base.base.base.base.retired_updates;uint64_t retired=j+1;if(retired<2)retired=2;
  uint64_t keep=lastidx<1?lastidx:1;
  for(i=0;i<=keep;i++){
   if(i<=stopidx)hi[i]-=hi[lookupcompactv2(a,val[i]*p)]-before;
   else hi[i]-=lo[lookupcompactv2(a,Q6(x/p,i))]-before;
  }
  if(retired>i){uint64_t skip=retired-i;if(skip>lastidx+1-i)skip=lastidx+1-i;st->base.base.base.base.retired_updates+=skip;i+=skip;}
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
  s->base.updates+=lastidx+1-(st->base.base.base.base.retired_updates-prevret);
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
 uint32_t *trans=NULL;uint32_t hinv=h?UINT32_MAX/h:0;
 if((profile&1)&&!(profile&4)&&h&&start<np){trans=malloc(cells*4);if(!trans){free(ps);free(pinv);free(inv);return 0;}for(uint64_t i=0;i<cells;i++){uint64_t v=val[i]/h;trans[i]=v?lo[lookupcompactv2(a,v)]:0;}st->transform_cells+=cells;if(bytes+cells*4>s->base.peak_bytes)s->base.peak_bytes=bytes+cells*4;}
 for(uint64_t j=start;j<np;j++){
  uint64_t p=ps[j];v7->tail_rows++;
  if((profile&1)&&h&&h*p<=r&&p*p<=x/h){
   uint32_t y=x/p;uint64_t end=end10(y,j,start,a,ps),end2=end10(y/h,j,start,a,ps);uint64_t sum=0,sum2=0,k=start;
   for(;k<end2;k++){uint32_t v=quot10(y,ps[k],pinv[k]),qi=map[(v-1)/2];sum+=lo[qi];sum2+=trans?trans[qi]:lo[map[(quot10(v,h,hinv)-1)/2]];}
   for(;k<end;k++){uint32_t v=quot10(y,ps[k],pinv[k]);sum+=lo[map[(v-1)/2]];}
   uint64_t n1=end-start,n2=end2-start;uint32_t z=hi[lookupcompactv2(a,p)]-(uint32_t)(sum-n1*(start+end-1)/2),z2=hi[lookupcompactv2(a,h*p)]-(uint32_t)(sum2-n2*(start+end2-1)/2);
   hi[0]-=z-(uint32_t)j;hi[1]-=z2-(uint32_t)j;v7->tail_sources+=2;v7->tail_outputs+=2;v7->tail_terms+=n1+n2;v7->tail_groups+=n1+n2;st->shared_terms+=n2;
  }else{
   uint32_t z=sourcev7(x,p,j,start,a,hi,ps,inv,pinv,2,v7);v7->tail_sources++;hi[0]-=z-(uint32_t)j;v7->tail_outputs++;
   if(h&&p*p<=x/h){uint64_t d=h*p;if(d<=r){z=sourcev7(x,d,j,start,a,hi,ps,inv,pinv,2,v7);v7->tail_sources++;}else z=lo[lookupcompactv2(a,x/d)];hi[1]-=z-(uint32_t)j;v7->tail_outputs++;}
  }
 }
 free(trans);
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
int sc32_rank2_v10_nth(void *handle,uint64_t n,int profile,uint64_t *out,v10_stats *stats){
 wheel9 vw;v10_stats s={0};v2_chart a={0};a.compact=1;
 if(!n||!out||n>LIMIT||!handle||profile<0||profile>127||!initwheel9(&vw,handle,profile&7))return 0;
 s.base.base.wheel_bytes=sc32_rank2_v8_wheel_bytes(handle);s.base.virtual_rows=profile&3;int ok=0;if(n==1){*out=2;ok=1;goto end;}
 uint64_t lo=1,lc=0,hi=LIMIT,hc=0,x,c,px=0,pc=0;
 x=n*(3*(64-__builtin_clzll(n))+2)/4;if(x>LIMIT)x=LIMIT;if(x<3)x=3;
 if(n>=32){x=estimatev5(n);s.base.base.base.base.base.calibrated=1;}
 s.base.base.base.base.base.initial_x=x;
 for(unsigned it=0;;it++){
  if(x<=lo||x>hi)x=lo+(hi-lo)/2;if(x<=lo)x=lo+1;
  if(!(countv10(x,&vw,&a,&c,&s,profile>>3)))goto end;
  if(!it)s.base.base.base.base.base.initial_count=c;
  if(repairv2(x,c,n,&a,out,&s.base.base.base.base.base.base.base.base,budgetv2(x,1),1)){ok=1;goto end;}
  if(c<n){lo=x;lc=c;if(x==LIMIT)goto end;}else{hi=x;hc=c;}
  if(a.cells>=2){uint64_t q,qc=anchorv4(x,&a,1,&q);s.base.base.base.base.base.base.anchors_used++;
   if(q>lo&&q<hi){if(qc<n){lo=q;lc=qc;}else{hi=q;hc=qc;}}}
  if(hi-lo==1){if(hc==n){*out=hi;ok=1;}goto end;}
  uint64_t next=0;
  /* Local secant of actual full probes, otherwise chart's high anchors. */
  if(px&&pc!=c){__int128 z=(__int128)x+((__int128)n-c)*((__int128)x-px)/((__int128)c-pc);if(z>lo&&z<hi)next=(uint64_t)z;}
  if(!next)next=choosev4(n,x,c,&a,&s.base.base.base.base.base.base);
  if(next<=lo||next>=hi){if(hc>lc)next=lo+(uint64_t)(((__uint128_t)(n-lc)*(hi-lo))/(hc-lc));else next=x>LIMIT/2?LIMIT:x*2;}
  if(it%8==7||next<=lo||next>=hi){if(!hc&&next==LIMIT){}else next=lo+(hi-lo)/2;}
  px=x;pc=c;x=next;
 }
 end:if(ok&&s.base.base.base.base.base.base.base.base.calls==1)s.base.base.base.base.base.one_chart=1;releasev2(&a);if(stats)*stats=s;return ok;
}

int sc32_rank2_v10_count(void *handle,uint64_t x,int profile,uint64_t *out,v10_stats *stats){v2_chart a={0};v10_stats s={0};a.compact=1;wheel9 vw;if(!handle||!out||!initwheel9(&vw,handle,profile&7))return 0;s.base.base.wheel_bytes=sc32_rank2_v8_wheel_bytes(handle);s.base.virtual_rows=profile&3;int ok=countv10(x,&vw,&a,out,&s,profile>>3);releasev2(&a);if(stats)*stats=s;return ok;}

