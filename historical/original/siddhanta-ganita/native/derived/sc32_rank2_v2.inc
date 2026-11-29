typedef struct {uint64_t calls,updates,local_tests,peak_cells,local_span,local_marks,peak_bytes,local_attempts,map_positions,map_reused;} v2_stats;
/* SC32-R2-V2: wheel-compatible quotient closure. Same exact exclusion recurrence. */
typedef struct {uint32_t *lo,*val,*map;uint64_t *hi;size_t cap,mapcap;uint64_t r,cells,built,built_cells;int compact;const wheel *w;} v2_chart;
static void releasev2(v2_chart *a){free(a->lo);free(a->hi);free(a->val);free(a->map);memset(a,0,sizeof(*a));}
static int allocv2(v2_chart *a,size_t cap,size_t mapcap){
 if(cap>a->cap){uint32_t *l=realloc(a->lo,cap*4);if(!l)return 0;a->lo=l;uint32_t *v=realloc(a->val,cap*4);if(!v)return 0;a->val=v;uint64_t *h=realloc(a->hi,cap*8);if(!h)return 0;a->hi=h;a->cap=cap;}
 if(mapcap>a->mapcap){uint32_t *m=realloc(a->map,mapcap*4);if(!m)return 0;a->map=m;a->mapcap=mapcap;}return 1;
}
/* r>=1, all denominators are coprime to the selected wheel. Map stores
 * index of greatest wheel survivor <=v, for v>=1. */
static inline uint32_t lookupfullv2(const v2_chart *a,uint64_t v){return a->map[v];}
static inline uint32_t lookupcompactv2(const v2_chart *a,uint64_t v){return a->map[(v-1)/2];}
static int countv2_full(uint64_t x,const wheel *w,v2_chart *a,uint64_t *out,v2_stats *s){
 if(x<3){*out=x==2;return 1;}if(x>LIMIT)return 0;uint64_t r=root(x),cells=r/w->w*w->phi+w->prefix[r%w->w];
 if(!allocv2(a,cells,r+1))return 0;a->r=r;a->cells=cells;a->w=w;s->calls++;
 if(2*cells>s->peak_cells)s->peak_cells=2*cells;uint64_t bytes=a->cap*16+a->mapcap*4;if(bytes>s->peak_bytes)s->peak_bytes=bytes;
 uint32_t *lo=a->lo,*val=a->val,*map=a->map;uint64_t *hi=a->hi;
 /* Only the coordinates and their index map are invariant across probes.
  * Counts themselves depend on x and are rebuilt. Odd v and v+1 share the
  * same predecessor. Extend the map only beyond its current high-water mark. */
 s->map_reused+=r<a->built?r:a->built;if(r>a->built){s->map_positions+=r-a->built;uint32_t k=a->built_cells;uint64_t v=a->built+1;
  for(;v<=r;v++){unsigned res=(v-1)%w->w+1;if(w->prefix[res]!=w->prefix[res-1])val[k++]=v;
   map[v]=k-1;
  }a->built=r;a->built_cells=k;
 }
 for(uint64_t i=0;i<cells;i++){lo[i]=i;uint64_t q=x/val[i];hi[i]=q/w->w*w->phi+w->prefix[q%w->w]-1;}
 for(uint64_t j=1;j<cells;j++){uint64_t p=val[j];if(p<=w->primes[w->k-1]||lo[j]==lo[j-1])continue;
  uint32_t before=lo[j-1];uint64_t p2=p*p,last=x/p2;if(last>r)last=r;uint64_t lastidx=lookupfullv2(a,last),split=r/p,stop=split<last?split:last,stopidx=lookupfullv2(a,stop),i=0;
  for(;i<=stopidx;i++)hi[i]-=hi[lookupfullv2(a,val[i]*p)]-before;
  uint64_t xp=x/p;
  if(xp<=UINT32_MAX){uint32_t z=xp;for(;i<=lastidx;i++)hi[i]-=lo[lookupfullv2(a,z/val[i])]-before;}
  else{for(;i<=lastidx;i++)hi[i]-=lo[lookupfullv2(a,xp/val[i])]-before;}
  s->updates+=lastidx+1;
  if(p2<=r){uint64_t i=cells-1,min=lookupfullv2(a,p2); /* p² itself is a wheel survivor */
   while(i>=min){uint64_t q=lookupfullv2(a,val[i]/p),first=(uint64_t)val[q]*p;if(first<p2)first=p2;uint64_t firstidx=lookupfullv2(a,first-1)+1,delta=lo[q]-before;
    do{lo[i]-=(uint32_t)delta;if(i==firstidx)break;--i;}while(1);
    if(i==min)break;--i;
   }s->updates+=cells-min;
  }
 }
 *out=hi[0];for(unsigned j=0;j<w->k;j++)*out+=x>=w->primes[j];return 1;
}
static int countv2_compact(uint64_t x,const wheel *w,v2_chart *a,uint64_t *out,v2_stats *s){
 if(x<3){*out=x==2;return 1;}if(x>LIMIT)return 0;uint64_t r=root(x),cells=r/w->w*w->phi+w->prefix[r%w->w];
 if(!allocv2(a,cells,(r+1)/2))return 0;a->r=r;a->cells=cells;a->w=w;s->calls++;
 if(2*cells>s->peak_cells)s->peak_cells=2*cells;uint64_t bytes=a->cap*16+a->mapcap*4;if(bytes>s->peak_bytes)s->peak_bytes=bytes;
 uint32_t *lo=a->lo,*val=a->val,*map=a->map;uint64_t *hi=a->hi;
 /* Only the coordinates and their index map are invariant across probes.
  * Counts themselves depend on x and are rebuilt. Odd v and v+1 share the
  * same predecessor. Extend the map only beyond its current high-water mark. */
 s->map_reused+=r<a->built?r:a->built;if(r>a->built){s->map_positions+=r-a->built;uint32_t k=a->built_cells;uint64_t v=a->built+1;
  for(;v<=r;v++){unsigned res=(v-1)%w->w+1;if(w->prefix[res]!=w->prefix[res-1])val[k++]=v;
   if(v&1)map[(v-1)/2]=k-1;
  }a->built=r;a->built_cells=k;
 }
 for(uint64_t i=0;i<cells;i++){lo[i]=i;uint64_t q=x/val[i];hi[i]=q/w->w*w->phi+w->prefix[q%w->w]-1;}
 for(uint64_t j=1;j<cells;j++){uint64_t p=val[j];if(p<=w->primes[w->k-1]||lo[j]==lo[j-1])continue;
  uint32_t before=lo[j-1];uint64_t p2=p*p,last=x/p2;if(last>r)last=r;uint64_t lastidx=lookupcompactv2(a,last),split=r/p,stop=split<last?split:last,stopidx=lookupcompactv2(a,stop),i=0;
  for(;i<=stopidx;i++)hi[i]-=hi[lookupcompactv2(a,val[i]*p)]-before;
  uint64_t xp=x/p;
  if(xp<=UINT32_MAX){uint32_t z=xp;for(;i<=lastidx;i++)hi[i]-=lo[lookupcompactv2(a,z/val[i])]-before;}
  else{for(;i<=lastidx;i++)hi[i]-=lo[lookupcompactv2(a,xp/val[i])]-before;}
  s->updates+=lastidx+1;
  if(p2<=r){uint64_t i=cells-1,min=lookupcompactv2(a,p2); /* p² itself is a wheel survivor */
   while(i>=min){uint64_t q=lookupcompactv2(a,val[i]/p),first=(uint64_t)val[q]*p;if(first<p2)first=p2;uint64_t firstidx=lookupcompactv2(a,first-1)+1,delta=lo[q]-before;
    do{lo[i]-=(uint32_t)delta;if(i==firstidx)break;--i;}while(1);
    if(i==min)break;--i;
   }s->updates+=cells-min;
  }
 }
 *out=hi[0];for(unsigned j=0;j<w->k;j++)*out+=x>=w->primes[j];return 1;
}
static int countv2(uint64_t x,const wheel *w,v2_chart *a,uint64_t *out,v2_stats *s){return a->compact?countv2_compact(x,w,a,out,s):countv2_full(x,w,a,out,s);}
static size_t basiscapv2(const v2_chart *a,uint64_t end){uint64_t r=root(end);return a->lo[a->cells-1]+a->w->k+1+(r>a->r?(r-a->r+1)/2:0);}
static uint32_t *basisv2(const v2_chart *a,uint64_t end,size_t *np){uint64_t r=root(end);uint32_t *ps=malloc(basiscapv2(a,end)*sizeof(*ps));if(!ps)return NULL;size_t k=0;for(unsigned j=0;j<a->w->k;j++)if(a->w->primes[j]<=r)ps[k++]=a->w->primes[j];
 for(uint64_t i=1;i<a->cells&&a->val[i]<=r;i++){uint64_t p=a->val[i];if(p>a->w->primes[a->w->k-1]&&a->lo[i]!=a->lo[i-1])ps[k++]=p;}
 uint64_t p=a->r+1;if(p<=a->w->primes[a->w->k-1])p=a->w->primes[a->w->k-1]+1;if(!(p&1))p++;for(;p<=r;p+=2){int prime=1;for(size_t i=0;i<k&&(uint64_t)ps[i]*ps[i]<=p;i++)if(p%ps[i]==0){prime=0;break;}if(prime)ps[k++]=p;}*np=k;return ps;}
static int repairv2(uint64_t x,uint64_t c,uint64_t n,v2_chart *a,uint64_t *out,v2_stats *s,unsigned maxspan,int tight){
 uint64_t need=c>=n?c-n+1:n-c, density=c?x/c:1;
 uint64_t cap=x/16+32;if(cap>maxspan)cap=maxspan;if(cap<32)cap=32;
 uint64_t span=need*(tight?density+density/3+4:density*2+8)+16;if(span>cap)return 0;
 uint64_t lo,hi;if(c>=n){lo=x>span?x-span:2;hi=x;}else{lo=x+1;hi=x>LIMIT-span?LIMIT:x+span;}if(hi<lo)return 0;
 if(lo<3)lo=3;
 if(!(lo&1))lo++;
 if(!(hi&1))hi--;
 if(hi<lo){if(c>=n&&n==1){*out=2;return 1;}return 0;}
 size_t len=(hi-lo)/2+1,np=0;unsigned char *mark=calloc(len,1);if(!mark)return 0;uint32_t *ps=basisv2(a,hi,&np);if(!ps){free(mark);return 0;}
 uint64_t bytes=a->cap*16+a->mapcap*4+len+basiscapv2(a,hi)*4;if(bytes>s->peak_bytes)s->peak_bytes=bytes;s->local_attempts++;s->local_span+=len;
 for(size_t j=1;j<np;j++){uint64_t p=ps[j],p2=p*p;if(p2>hi)break;uint64_t first=((lo+p-1)/p)*p;if(first<p2)first=p2;if(!(first&1))first+=p;if(first>hi)continue;size_t i=(first-lo)/2;for(;i<len;i+=p){mark[i]=1;s->local_marks++;}}
 int ok=0;if(c>=n){for(size_t i=len;i--;){s->local_tests++;if(!mark[i]&&!--need){*out=lo+2*i;ok=1;break;}}if(!ok&&lo==3&&n==1){*out=2;ok=1;}}else{for(size_t i=0;i<len;i++){s->local_tests++;if(!mark[i]&&!--need){*out=lo+2*i;ok=1;break;}}}
 free(ps);free(mark);return ok;
}
int sc32_rank2_v2_count(uint64_t x,int mode,int compact,uint64_t *out,v2_stats *stats){wheel w;v2_stats s={0};v2_chart a={0};a.compact=compact;if(!out||mode<1||mode>3||!init(&w,mode))return 0;int ok=countv2(x,&w,&a,out,&s);releasev2(&a);free(w.prefix);if(stats)*stats=s;return ok;}
/* Local interval budget estimated from the current chart scale, not rank labels. */
static unsigned budgetv2(uint64_t x,int profile){if(profile>=7){uint64_t r=root(x),b=r*root(r)/8;if(b<1024)b=1024;if(b>2097152)b=2097152;return b;}if(profile==2||profile==5)return 4194304;if(profile==3||profile==6){uint64_t b=root(x)*16;return b>8388608?8388608:b<1048576?1048576:b;}return 1048576;}
int sc32_rank2_v2_nth(uint64_t n,int mode,int profile,uint64_t *out,v2_stats *stats){wheel w;v2_stats s={0};v2_chart a={0};a.compact=profile!=0;if(!n||!out||n>LIMIT||mode<1||mode>3||profile<0||profile>8||!init(&w,mode))return 0;int ok=0;if(n==1){*out=2;ok=1;goto end;}
 uint64_t lo=1,lc=0,hi=n*(3*(64-__builtin_clzll(n))+2)/4,hc=0,x,c,prev_x=1,prev_c=0,last_x=1,last_c=0; if(hi>LIMIT)hi=LIMIT;if(hi<3)hi=3;
 for(;;){x=hi;if(!countv2(x,&w,&a,&c,&s))goto end;hc=c;if(repairv2(x,c,n,&a,out,&s,budgetv2(x,profile),profile>=4&&profile!=7)){ok=1;goto end;}if(c>=n){if(a.cells>=2){uint64_t q=x/a.val[1],qc=a.hi[1]+w.k;if(q>lo&&qc<n){lo=q;lc=qc;}}break;}lo=x;lc=c;if(x==LIMIT)goto end;hi=x>LIMIT/2?LIMIT:x*2;
  if(a.cells>=2&&c>a.hi[1]+w.k){uint64_t q=x/a.val[1],qc=a.hi[1]+w.k;__uint128_t est=(__uint128_t)(n-c)*(x-q)/(c-qc);est=est+est/8+64;if(est<=LIMIT-x){uint64_t next=x+(uint64_t)est;if(next<hi)hi=next;}}}
 last_x=hi;last_c=hc;prev_x=lo;prev_c=lc;
 while(hi-lo>1){uint64_t width=hi-lo;x=lo+(uint64_t)(((__uint128_t)(n-lc)*width)/(hc-lc));if(last_c!=prev_c){__int128 nx=(__int128)last_x+((__int128)n-last_c)*((__int128)last_x-prev_x)/((__int128)last_c-prev_c);if(nx>lo&&nx<hi)x=(uint64_t)nx;}if(s.calls%12==0)x=lo+width/2;if(x<=lo)x=lo+1;if(x>=hi)x=hi-1;
  if(!countv2(x,&w,&a,&c,&s))goto end;
  if(repairv2(x,c,n,&a,out,&s,budgetv2(x,profile),profile>=4&&profile!=7)){ok=1;goto end;}
  prev_x=last_x;prev_c=last_c;last_x=x;last_c=c;if(c<n){lo=x;lc=c;}else{hi=x;hc=c;}
 }
 if(hc==n){*out=hi;ok=1;}
 end:releasev2(&a);free(w.prefix);if(stats)*stats=s;return ok;
}
