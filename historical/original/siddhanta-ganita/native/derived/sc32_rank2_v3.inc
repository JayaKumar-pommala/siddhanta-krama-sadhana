/* SC32-R2-V3: exact row-state snapshots and grouped quotient corrections.
 * Cache only within one query, with a 1 MiB allocation ceiling. */
typedef struct {v2_stats base;uint64_t group_runs,group_cells,reused_cells,snapshot_cells;} v3_stats;
typedef struct {uint32_t *data;uint32_t prime[64];size_t stride;uint64_t r;unsigned max,rows;} v3_cache;
static int countv3(uint64_t x,const wheel *w,v2_chart *a,uint64_t *out,v3_stats *s,v3_cache *cache,int profile){
 if(x<3){*out=x==2;return 1;}if(x>LIMIT)return 0;uint64_t r=root(x),cells=r/w->w*w->phi+w->prefix[r%w->w];
 if(!allocv2(a,cells,(r+1)/2))return 0;a->r=r;a->cells=cells;a->w=w;s->base.calls++;
 if(2*cells>s->base.peak_cells)s->base.peak_cells=2*cells;uint64_t bytes=a->cap*16+a->mapcap*4;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;
 uint32_t *lo=a->lo,*val=a->val,*map=a->map;uint64_t *hi=a->hi;
 int build=0,reuse=0;unsigned row=0;
 if((profile&2)&&!cache->data&&r>=256){size_t stride=cells;unsigned max=(unsigned)(1048576/(stride*4));if(max>64)max=64;if(max){cache->data=malloc(stride*max*4);if(cache->data){cache->stride=stride;cache->max=max;cache->r=r;build=1;}}}
 else if((profile&2)&&cache->data&&r<=cache->r)reuse=1;
 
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
  for(;i<=stopidx;i++)hi[i]-=hi[lookupcompactv2(a,val[i]*p)]-before;
  uint64_t xp=x/p,groupidx=lastidx+1;
  unsigned factor=(profile&4)?1:(profile&8)?4:2;if((profile&1)&&last*last>(uint64_t)factor*factor*xp){uint64_t cut=factor*root(xp);if(cut<last){groupidx=lookupcompactv2(a,cut)+1;if(groupidx<i)groupidx=i;}}
  if(xp<=UINT32_MAX){uint32_t z=xp;for(;i<groupidx;i++)hi[i]-=lo[lookupcompactv2(a,z/val[i])]-before;}
  else{for(;i<groupidx;i++)hi[i]-=lo[lookupcompactv2(a,xp/val[i])]-before;}
  if(i<=lastidx && xp<=UINT32_MAX){uint32_t z=xp,l=last;for(;i<=lastidx;){uint32_t q=lookupcompactv2(a,z/val[i]),endval=z/val[q];uint64_t end=lookupcompactv2(a,endval>l?l:endval),delta=lo[q]-before;
   s->group_runs++;s->group_cells+=end-i+1;for(;i<=end;i++)hi[i]-=delta;
  }}else for(;i<=lastidx;){uint64_t q=lookupcompactv2(a,xp/val[i]),endval=xp/val[q],end=lookupcompactv2(a,endval>last?last:endval),delta=lo[q]-before;
   s->group_runs++;s->group_cells+=end-i+1;for(;i<=end;i++)hi[i]-=delta;
  }
  s->base.updates+=lastidx+1;
  if(p2<=r){uint64_t min=lookupcompactv2(a,p2);
   if(reuse&&row<cache->rows&&cache->prime[row]==p){lo=cache->data+cache->stride*row++;s->reused_cells+=cells-min;continue;}
   if(lo!=a->lo){memcpy(a->lo,lo,cells*4);lo=a->lo;}
   uint64_t i=cells-1; /* p² itself is a wheel survivor */
   while(i>=min){uint64_t q=lookupcompactv2(a,val[i]/p),first=(uint64_t)val[q]*p;if(first<p2)first=p2;uint64_t firstidx=lookupcompactv2(a,first-1)+1,delta=lo[q]-before;
    do{lo[i]-=(uint32_t)delta;if(i==firstidx)break;--i;}while(1);
    if(i==min)break;--i;
   }s->base.updates+=cells-min;
   if(build&&cache->rows<cache->max){cache->prime[cache->rows]=p;memcpy(cache->data+cache->stride*cache->rows,lo,cells*4);cache->rows++;s->snapshot_cells+=cells;}

  }
 }
 if(lo!=a->lo)memcpy(a->lo,lo,cells*4);
 *out=hi[0];for(unsigned j=0;j<w->k;j++)*out+=x>=w->primes[j];return 1;
}
int sc32_rank2_v3_count(uint64_t x,int mode,int profile,uint64_t *out,v3_stats *stats){wheel w;v3_stats s={0};v2_chart a={0};v3_cache cache={0};a.compact=1;if(!out||mode<1||mode>3||profile<0||profile>11||!init(&w,mode))return 0;int ok=countv3(x,&w,&a,out,&s,&cache,profile);if(cache.data)s.base.peak_bytes+=cache.stride*cache.max*4;free(cache.data);releasev2(&a);free(w.prefix);if(stats)*stats=s;return ok;}
int sc32_rank2_v3_nth(uint64_t n,int mode,int profile,uint64_t *out,v3_stats *stats){wheel w;v3_stats s={0};v3_cache cache={0};v2_chart a={0};a.compact=1;if(!n||!out||n>LIMIT||mode<1||mode>3||profile<0||profile>11||!init(&w,mode))return 0;int ok=0;if(n==1){*out=2;ok=1;goto end;}
 uint64_t lo=1,lc=0,hi=n*(3*(64-__builtin_clzll(n))+2)/4,hc=0,x,c,prev_x=1,prev_c=0,last_x=1,last_c=0; if(hi>LIMIT)hi=LIMIT;if(hi<3)hi=3;
 for(;;){x=hi;if(!countv3(x,&w,&a,&c,&s,&cache,profile))goto end;hc=c;if(repairv2(x,c,n,&a,out,&s.base,budgetv2(x,1),0)){ok=1;goto end;}if(c>=n){if(a.cells>=2){uint64_t q=x/a.val[1],qc=a.hi[1]+w.k;if(q>lo&&qc<n){lo=q;lc=qc;}}break;}lo=x;lc=c;if(x==LIMIT)goto end;hi=x>LIMIT/2?LIMIT:x*2;
  if(a.cells>=2&&c>a.hi[1]+w.k){uint64_t q=x/a.val[1],qc=a.hi[1]+w.k;__uint128_t est=(__uint128_t)(n-c)*(x-q)/(c-qc);est=est+est/8+64;if(est<=LIMIT-x){uint64_t next=x+(uint64_t)est;if(next<hi)hi=next;}}}
 last_x=hi;last_c=hc;prev_x=lo;prev_c=lc;
 while(hi-lo>1){uint64_t width=hi-lo;x=lo+(uint64_t)(((__uint128_t)(n-lc)*width)/(hc-lc));if(last_c!=prev_c){__int128 nx=(__int128)last_x+((__int128)n-last_c)*((__int128)last_x-prev_x)/((__int128)last_c-prev_c);if(nx>lo&&nx<hi)x=(uint64_t)nx;}if(s.base.calls%12==0)x=lo+width/2;if(x<=lo)x=lo+1;if(x>=hi)x=hi-1;
  if(!countv3(x,&w,&a,&c,&s,&cache,profile))goto end;
  if(repairv2(x,c,n,&a,out,&s.base,budgetv2(x,1),0)){ok=1;goto end;}
  prev_x=last_x;prev_c=last_c;last_x=x;last_c=c;if(c<n){lo=x;lc=c;}else{hi=x;hc=c;}
 }
 if(hc==n){*out=hi;ok=1;}
 end:if(cache.data){/* repair updates its own counted peak; conservative combined upper bound */s.base.peak_bytes+=cache.stride*cache.max*4;}free(cache.data);releasev2(&a);free(w.prefix);if(stats)*stats=s;return ok;
}
