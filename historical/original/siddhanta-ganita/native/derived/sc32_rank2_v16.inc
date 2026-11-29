/* V16: bidirectional closed-form lifetime buckets, forward row evaluation. */
static int countv16(uint64_t x,const wheel9 *vw,v2_chart *a,uint64_t *out,v9_stats *st,int profile,uint64_t *counts,uint64_t *rev){
 const wheel8 *cw=vw->cw;const wheel *w=&vw->w;v3_stats *s=&st->base.base.base.base.base.base;v7_stats *v7=&st->base.base;
 if(x<3){*out=x==2;return 1;}if(x>LIMIT)return 0;uint64_t r=root(x),cells=rankwheel9(vw,r);if(root(r)<=w->primes[w->k-1]+12)return countv14(x,vw,a,out,st,1,counts);
 if(!allocv2(a,cells,(r+1)/2))return 0;a->r=r;a->cells=cells;a->w=w;s->base.calls++;st->base.seed_cells+=2*cells;st->base.wheel_rows+=w->k;
 if(2*cells>s->base.peak_cells)s->base.peak_cells=2*cells;uint64_t bytes=a->cap*16+a->mapcap*4;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;
 uint32_t *lo=a->lo,*val=a->val,*map=a->map;uint32_t *hi=(uint32_t*)a->hi;
 /* Only the coordinates and their index map are invariant across probes.
  * Counts themselves depend on x and are rebuilt. Odd v and v+1 share the
  * same predecessor. Extend the map only beyond its current high-water mark. */
 s->base.map_reused+=r<a->built?r:a->built;if(r>a->built){s->base.map_positions+=r-a->built;uint32_t k=a->built_cells;uint64_t v=(a->built+1)|1;uint64_t i=(v/2)%(cw->w.w/2);
  for(;v<=r;v+=2){if(((cw->bits[i>>6]>>(i&63))&1)&&survive9(vw,v))val[k++]=v;map[(v-1)/2]=k-1;if(++i==cw->w.w/2)i=0;}a->built=r;a->built_cells=k;
 }
 uint64_t *inv=NULL;if(!(profile&32)){inv=malloc(cells*8);if(!inv)return 0;inv[0]=0;for(uint64_t i=1;i<cells;i++)inv[i]=UINT64_MAX/val[i];st->base.base.base.reciprocal_entries+=cells;bytes+=cells*8;if(bytes>s->base.peak_bytes)s->base.peak_bytes=bytes;}
 #define Q6(Z,I) ((inv)?divv6((Z),val[(I)],inv[(I)]):(Z)/val[(I)])
 /* Bounded prefix of the virtual chart, not a complete expanded period.
  * Cap to the physical period so construction is one memcpy plus new rows. */
 uint64_t win=vw->window&&vw->extra?4*r:0;if(win>cw->w.w)win=cw->w.w;uint64_t odd=(win+1)/2,words=(odd+63)/64;
 uint64_t *wb=words?malloc(words*8):NULL;uint32_t *wp=words?malloc((words+1)*4):NULL;
 if(words&&(!wb||!wp)){free(wb);free(wp);free(inv);return 0;}
 if(words){memcpy(wb,cw->bits,words*8);for(unsigned j=cw->w.k;j<w->k;j++){unsigned p=w->primes[j];for(uint64_t i=p/2;i<odd;i+=p){wb[i>>6]&=~(UINT64_C(1)<<(i&63));st->window_marks++;}}wp[0]=0;for(uint64_t i=0;i<words;i++)wp[i+1]=wp[i]+__builtin_popcountll(wb[i]);uint64_t wbsize=words*12+4;if(wbsize>st->window_bytes)st->window_bytes=wbsize;if(bytes+wbsize>s->base.peak_bytes)s->base.peak_bytes=bytes+wbsize;}
 /* Reverse roots: primary output and the prime-denominator states consumed
  * by the V13 symmetric tail. Identify those roots with wheel-compatible
  * basis exclusion, only through sqrt(x), not through x. */
 uint64_t cut=root(r);if(cells<2 || val[1]>cut){free(wb);free(wp);free(inv);return 0;}
 uint8_t *composite=calloc(cells,1);
 uint64_t earlycap=map[(cut-1)/2]+1;
 uint32_t *order=malloc(cells*4),*early=malloc(earlycap*4),*length=malloc(earlycap*4);
 if(!composite||!order||!early||!length){free(composite);free(order);free(early);free(length);free(wb);free(wp);free(inv);return 0;}
 /* Meet reverse requirements with forward smallest-factor discovery.
  * A squarefree d has lifetime equal to its smallest early factor; a
  * denominator with no early factor is a terminal root. Because d<=r,
  * at most one prime factor exceeds cut. No backward row traversal needed.
  * Envelope mode retains squareful coordinates as a safe superset. */
 uint32_t ne=0,used=0;
 uint16_t *life=calloc(cells,sizeof(uint16_t));
 uint32_t *freq=calloc(earlycap+1,4),*pos=calloc(earlycap+1,4);
 if(!life||!freq||!pos){free(life);free(freq);free(pos);free(composite);free(order);free(early);free(length);free(wb);free(wp);free(inv);return 0;}
 for(uint32_t j=1;j<cells&&val[j]<=cut;j++)if(!life[j]){
  uint32_t p=val[j];early[ne++]=j;
  uint32_t end=map[(r/p-1)/2];
  for(uint32_t i=0;i<=end;i++){uint32_t t=map[(val[i]*p-1)/2];if(!life[t])life[t]=ne;rev[4]++;}
  if(!(profile&8)){uint32_t end2=map[(r/(p*p)-1)/2];for(uint32_t i=0;i<=end2;i++){composite[map[(val[i]*p*p-1)/2]]=1;rev[4]++;}}
 }
 for(uint32_t i=0;i<cells;i++)if(!composite[i]){freq[life[i]]++;used++;}
 uint32_t at=freq[0];pos[0]=0;rev[0]=freq[0];
 for(uint32_t k=ne;k>0;k--){length[k-1]=at;pos[k]=at;at+=freq[k];}
 for(uint32_t i=0;i<cells;i++)if(!composite[i])order[pos[life[i]]++]=i;
 rev[1]+=used-freq[0];rev[2]+=cells-used;rev[3]+=2*cells;rev[5]+=ne;
 free(life);free(freq);free(pos);
 
 uint32_t *qcache=(profile&32)?malloc(cells*4):NULL;
 if((profile&32)&&!qcache){free(composite);free(order);free(early);free(length);free(wb);free(wp);free(inv);return 0;}

 st->base.seed_cells-=cells-used; /* only required high seeds are built */
 for(uint32_t i=0;i<cells;i++)lo[i]=i;
 for(uint32_t k=0;k<used;k++){uint32_t i=order[k];uint64_t q=Q6(x,i);if(qcache)qcache[i]=(uint32_t)q;if(words&&q<=win){uint64_t m=(q+1)/2,j=m>>6,z=wp[j];if(m&63)z+=__builtin_popcountll(wb[j]&((UINT64_C(1)<<(m&63))-1));hi[i]=z-1;st->window_hits++;}else{hi[i]=rankwheel9(vw,q)-1;st->virtual_terms+=vw->terms;}}
 uint64_t planning=(qcache?10:8)*cells+earlycap*16;if(bytes+planning+words*12+4>s->base.peak_bytes)s->base.peak_bytes=bytes+planning+words*12+4;
 free(wb);free(wp);free(composite);
 for(uint32_t k=0;k<ne;k++){uint32_t j=early[k],p=val[j],before=lo[j-1],stop=r/p;uint64_t xp=x/p;
  uint32_t n=length[k],ip=UINT32_MAX/p;hi[0]-=hi[j]-before;
  if((profile&4)&&qcache){ /* Each lifetime bucket is sorted: split source regions once. */
   uint32_t begin=1,stopidx=map[(stop-1)/2];
   for(uint32_t b=ne;b>k;--b){uint32_t end=length[b-1];if(begin>=end)continue;
    uint32_t left=begin,right=end;while(left<right){uint32_t mid=left+(right-left)/2;if(order[mid]<=stopidx)left=mid+1;else right=mid;}
    uint32_t t=begin;for(;t<left;t++){uint32_t i=order[t];hi[i]-=hi[map[(val[i]*p-1)/2]]-before;}
    for(;t<end;t++){uint32_t i=order[t];hi[i]-=lo[map[(quot10(qcache[i],p,ip)-1)/2]]-before;}
    begin=end;
   }
  }
  else if(profile&16){uint32_t prev=UINT32_MAX,delta=0;for(uint32_t t=1;t<n;t++){uint32_t i=order[t],d=val[i];if(d<=stop)hi[i]-=hi[map[(d*p-1)/2]]-before;else{uint32_t qi=map[((qcache?quot10(qcache[i],p,ip):Q6(xp,i))-1)/2];if(qi!=prev){delta=lo[qi]-before;prev=qi;}hi[i]-=delta;}}}
  else for(uint32_t t=1;t<n;t++){uint32_t i=order[t],d=val[i];if(d<=stop)hi[i]-=hi[map[(d*p-1)/2]]-before;else hi[i]-=lo[map[((qcache?quot10(qcache[i],p,ip):Q6(xp,i))-1)/2]]-before;}
  s->base.updates+=n;
  uint32_t min=map[(p*p-1)/2],i=cells-1;
  while(i>=min){uint32_t q=map[(val[i]/p-1)/2],first=val[q]*p;if(first<p*p)first=p*p;uint32_t firstidx=map[(first-2)/2]+1,delta=lo[q]-before;
   for(uint32_t t=firstidx;t<=i;t++)lo[t]-=delta;i=firstidx;if(i==min)break;--i;}
  s->base.updates+=cells-min;
 }
 free(order);free(early);free(length);free(qcache);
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

typedef struct {v14_stats base;uint64_t roots,dependencies,omitted_seeds,dependency_scans,basis_marks,early_rows;} v16_stats;
int sc32_rank2_v16_count(void *handle,uint64_t x,int profile,uint64_t *out,v16_stats *stats){v2_chart a={0};v16_stats s={0};a.compact=1;wheel9 vw;uint64_t c[4]={0},rev[6]={0};if(!handle||!out||profile<0||profile>255||!initwheel9(&vw,handle,profile&7))return 0;int ok=countv16(x,&vw,&a,out,&s.base.base.base,1|((profile&16)?4:0)|((profile&32)?8:0)|((profile&64)?16:0)|((profile&128)?32:0),c,rev);releasev2(&a);s.base.symmetric_terms=c[0];s.base.boundary_groups=c[1];s.base.diagonal_terms=c[2];s.base.retired_coordinates=c[3];s.roots=rev[0];s.dependencies=rev[1];s.omitted_seeds=rev[2];s.dependency_scans=rev[3];s.basis_marks=rev[4];s.early_rows=rev[5];if(stats)*stats=s;return ok;}
int sc32_rank2_v16_nth(void *handle,uint64_t n,int profile,uint64_t *out,v16_stats *stats){
 wheel9 vw;v16_stats s={0};v2_chart a={0};a.compact=1;uint64_t terms[4]={0},rev[6]={0};
 if(!n||!out||n>LIMIT||!handle||profile<0||profile>255||!initwheel9(&vw,handle,profile&7))return 0;
 v12_stats *v=&s.base.base;v9_stats *z=&v->base;z->base.wheel_bytes=sc32_rank2_v8_wheel_bytes(handle);z->virtual_rows=profile&3;int ok=0;
 if(n==1){*out=2;ok=1;goto done;}
 uint64_t x=n>=32?estimatev5(n):n*(3*(64-__builtin_clzll(n))+2)/4,c;if(x<3)x=3;if(x>LIMIT)x=LIMIT;
 z->base.base.base.base.initial_x=x;
 if(!countv16(x,&vw,&a,&c,z,1|((profile&16)?4:0)|((profile&32)?8:0)|((profile&64)?16:0)|((profile&128)?32:0),terms,rev))goto done;
 z->base.base.base.base.initial_count=c;
 if(repairv2(x,c,n,&a,out,&z->base.base.base.base.base.base.base,budgetv2(x,1),1)){ok=1;z->base.base.base.base.one_chart=1;v->discarded_anchor=1;goto done;}
 {releasev2(&a);v9_stats f={0};ok=sc32_rank2_v9_nth(handle,n,profile&7,out,&f);v->fallback_calls=f.base.base.base.base.base.base.base.calls;z->base.base.base.base.base.base.base.calls+=v->fallback_calls;z->base.base.base.base.base.base.base.updates+=f.base.base.base.base.base.base.base.updates;}
 done:releasev2(&a);s.base.symmetric_terms=terms[0];s.base.boundary_groups=terms[1];s.base.diagonal_terms=terms[2];s.base.retired_coordinates=terms[3];s.roots=rev[0];s.dependencies=rev[1];s.omitted_seeds=rev[2];s.dependency_scans=rev[3];s.basis_marks=rev[4];s.early_rows=rev[5];if(stats)*stats=s;return ok;
}

