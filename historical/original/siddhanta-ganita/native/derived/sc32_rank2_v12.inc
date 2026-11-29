/* V12 primary-only chart: the fallback anchor is not consumed unless repair fails. */
static int countv12(uint64_t x,const wheel9 *vw,v2_chart *a,uint64_t *out,v9_stats *st,int profile){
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
 v10_stats pairs={0};uint64_t cut=root(r);if(cells>1&&cut<val[1])cut=val[1];
 for(uint64_t j=1;j<cells;j++){uint64_t p=val[j];if(p>cut)break;if(p<=w->primes[w->k-1]||lo[j]==lo[j-1])continue;
  if((profile&4)&&p*p<=r){uint64_t k=j+1;while(k<cells&&val[k]<=cut&&lo[k]==lo[k-1])k++;if(k<cells&&val[k]<=cut&&val[k]<p*p&&((uint64_t)val[k]*val[k]<=r)){pairrow10(x,p,j,val[k],k,a,hi,inv,&pairs,s);j=k;continue;}}
  uint32_t before=lo[j-1];uint64_t p2=p*p,last=x/p2;if(last>r)last=r;uint64_t lastidx=lookupcompactv2(a,last),split=r/p,stop=split<last?split:last,stopidx=lookupcompactv2(a,stop),i=0;
  /* Denominators d<=p cannot be read in a future row q>p, because
   * the high source denominator is a positive multiple of q.
   * Retain cells 0 and 1 for final count and V4 fallback anchor. */
  uint64_t prevret=st->base.base.base.retired_updates;uint64_t retired=j+1;if(retired<2)retired=2;
  uint64_t keep=(profile&1)?0:(lastidx<1?lastidx:1);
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
 for(uint64_t j=start;j<np;j++){
  uint64_t p=ps[j];v7->tail_rows++;
  uint32_t z=sourcev7(x,p,j,start,a,hi,ps,inv,pinv,2,v7);v7->tail_sources++;
  hi[0]-=z-(uint32_t)j;v7->tail_outputs++;
 }
 s->base.updates+=v7->tail_outputs-oldoutputs+v7->tail_groups-oldgroups; /* counted actual scalar subtraction groups; per chart call corrected below */
 free(ps);free(pinv);
 /* All high updates are in Z/(2^32). For x<=LIMIT the complete
  * prime count <=4,118,054,813<2^32 (verified fixed domain limit).
  * Thus the retained primary count lifts uniquely to an integer. */
 uint64_t first=hi[0];free(inv);a->hi[0]=first;
 #undef Q6
 *out=first;for(unsigned j=0;j<w->k;j++)*out+=x>=w->primes[j];return 1;
}

typedef struct {v9_stats base;uint64_t fallback_calls,discarded_anchor;} v12_stats;
int sc32_rank2_v12_nth(void *handle,uint64_t n,int profile,uint64_t *out,v12_stats *stats){
 wheel9 vw;v12_stats s={0};v2_chart a={0};a.compact=1;
 if(!n||!out||n>LIMIT||!handle||profile<0||profile>31||!initwheel9(&vw,handle,profile&7))return 0;
 s.base.base.wheel_bytes=sc32_rank2_v8_wheel_bytes(handle);s.base.virtual_rows=profile&3;int ok=0;
 if(n==1){*out=2;ok=1;goto done;}
 uint64_t x=n>=32?estimatev5(n):n*(3*(64-__builtin_clzll(n))+2)/4,c;if(x<3)x=3;if(x>LIMIT)x=LIMIT;
 s.base.base.base.base.base.initial_x=x;
 if(!countv12(x,&vw,&a,&c,&s.base,((profile&8)?3:2)|((profile&16)?4:0)))goto done;
 s.base.base.base.base.base.initial_count=c;
 if(repairv2(x,c,n,&a,out,&s.base.base.base.base.base.base.base.base,budgetv2(x,1),1)){ok=1;s.base.base.base.base.base.one_chart=1;s.discarded_anchor=1;goto done;}
 /* The partial chart is never exposed as an exact rank anchor. Restart the
  * fully checked V9 fallback. Record all additional full counting calls. */
 {releasev2(&a);v9_stats f={0};ok=sc32_rank2_v9_nth(handle,n,profile&7,out,&f);s.fallback_calls=f.base.base.base.base.base.base.base.calls;s.base.base.base.base.base.base.base.base.calls+=s.fallback_calls;s.base.base.base.base.base.base.base.base.updates+=f.base.base.base.base.base.base.base.updates;}
 done:releasev2(&a);if(stats)*stats=s;return ok;
}
int sc32_rank2_v12_count(void *handle,uint64_t x,int profile,uint64_t *out,v12_stats *stats){v2_chart a={0};v12_stats s={0};a.compact=1;wheel9 vw;if(!handle||!out||profile<0||profile>31||!initwheel9(&vw,handle,profile&7))return 0;int ok=countv12(x,&vw,&a,out,&s.base,((profile&8)?3:2)|((profile&16)?4:0));releasev2(&a);if(stats)*stats=s;return ok;}
