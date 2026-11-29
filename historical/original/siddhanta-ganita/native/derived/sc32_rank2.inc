/* SC32-R2: odd quotient chart closure and bounded local rank correction.
 * All mathematics follows the prior exclusion recurrence. No external
 * count or prime algorithm, and no cross-query cache. */
typedef struct {uint64_t calls,updates,local_tests,peak_cells,local_span,local_marks,peak_bytes,local_attempts;} rank2_stats;
typedef struct {uint32_t *lo;uint64_t *hi;size_t cap;uint64_t r;} rank2_chart;
static void release2(rank2_chart *a){free(a->lo);free(a->hi);memset(a,0,sizeof(*a));}
static int alloc2(rank2_chart *a,size_t cap){if(cap<=a->cap)return 1;uint32_t *l=realloc(a->lo,cap*sizeof(*l));if(!l)return 0;a->lo=l;uint64_t *h=realloc(a->hi,cap*sizeof(*h));if(!h)return 0;a->hi=h;a->cap=cap;return 1;}
static inline uint64_t init2(uint64_t v,const wheel *w){if(v>=w->primes[w->k-1])return v/w->w*w->phi+w->prefix[v%w->w]-1+w->k;return initial(v,w);}
/* Only odd low arguments and odd high denominators are needed after the
 * initial wheel includes 2. For v>=3, C(v)=C(v|1 minus if even),
 * and each subsequent p is odd, so odd denominator closure is exact. */
static int count2(uint64_t x,const wheel *w,rank2_chart *a,uint64_t *out,rank2_stats *s){
 if(x<3){*out=x==2;return 1;}if(x>LIMIT)return 0;
 uint64_t r=root(x),cells=(r+1)/2;if(!alloc2(a,cells))return 0;a->r=r;s->calls++;
 if(2*cells>s->peak_cells)s->peak_cells=2*cells;
 if(a->cap*12>s->peak_bytes)s->peak_bytes=a->cap*12;
 uint32_t *lo=a->lo;uint64_t *hi=a->hi;
 for(uint64_t i=0;i<cells;i++){uint64_t v=2*i+1;lo[i]=(uint32_t)init2(v,w);hi[i]=init2(x/v,w);}
 for(uint64_t p=w->primes[w->k-1]+2;p<=r;p+=2){uint64_t k=p>>1;if(lo[k]==lo[k-1])continue;uint32_t before=lo[k-1];uint64_t p2=p*p,last=x/p2;if(last>r)last=r;uint64_t split=r/p,i=1,stop=split<last?split:last;
  for(;i<=stop;i+=2)hi[i>>1]-=hi[(i*p)>>1]-before;
  uint64_t xp=x/p;
  if(xp<=UINT32_MAX){uint32_t z=(uint32_t)xp;for(;i<=last;i+=2)hi[i>>1]-=lo[(z/(uint32_t)i-1)>>1]-before;}
  else{for(;i<=last;i+=2)hi[i>>1]-=lo[(xp/i-1)>>1]-before;}
  s->updates+=(last+1)/2;
  if(p2<=r){uint64_t v=(r-1)|1;if(v>r)v-=2; /* largest odd <=r */
   uint64_t q=(v/p-1)>>1;while(v>=p2){uint64_t first=(2*q+1)*p,delta=lo[q]-before;if(first<p2)first=p2;do{lo[v>>1]-=(uint32_t)delta;v-=2;}while(v>=first);q--;}
   s->updates+=(r-p2)/2+1;
  }
 }
 *out=hi[0];return 1;
}
/* Reconstruct only the divisor basis from the low chart. Extend a few
 * rows if a forward correction interval crosses a square boundary. */
static uint32_t *basis2(const rank2_chart *a,uint64_t end,size_t *np){uint64_t r=root(end);uint32_t *ps=malloc((r/2+1)*sizeof(*ps));if(!ps)return NULL;size_t k=0;if(r>=2)ps[k++]=2;
 for(uint64_t p=3;p<=r;p+=2){int prime=1;if(p<=a->r)prime=a->lo[p>>1]!=a->lo[(p>>1)-1];else{for(size_t i=0;i<k&&(uint64_t)ps[i]*ps[i]<=p;i++){if(p%ps[i]==0){prime=0;break;}}}if(prime)ps[k++]=(uint32_t)p;}*np=k;return ps;}
/* Exact rank anchor plus a strictly local window. A failed local attempt
 * is harmless; fall back to the original exact rank bracket. No full
 * prefix enumeration and no index lookup. */
static int repair2(uint64_t x,uint64_t c,uint64_t n,rank2_chart *a,uint64_t *out,rank2_stats *s,unsigned maxspan){
 uint64_t need=c>=n?c-n+1:n-c, density=c?x/c:1;
 uint64_t cap=x/16+32;if(cap>maxspan)cap=maxspan;if(cap<32)cap=32;
 uint64_t span=need*(density*2+8)+16;if(span>cap)return 0;
 uint64_t lo,hi;if(c>=n){lo=x>span?x-span:2;hi=x;}else{lo=x+1;hi=x>LIMIT-span?LIMIT:x+span;}if(hi<lo)return 0;
 if(lo<3)lo=3;
 if(!(lo&1))lo++;
 if(!(hi&1))hi--;
 if(hi<lo){if(c>=n&&n==1){*out=2;return 1;}return 0;}
 size_t len=(hi-lo)/2+1,np=0;unsigned char *mark=calloc(len,1);if(!mark)return 0;uint32_t *ps=basis2(a,hi,&np);if(!ps){free(mark);return 0;}
 uint64_t bytes=a->cap*12+len+(root(hi)/2+1)*4;if(bytes>s->peak_bytes)s->peak_bytes=bytes;s->local_attempts++;s->local_span+=len;
 for(size_t j=1;j<np;j++){uint64_t p=ps[j],p2=p*p;if(p2>hi)break;uint64_t first=((lo+p-1)/p)*p;if(first<p2)first=p2;if(!(first&1))first+=p;if(first>hi)continue;size_t i=(first-lo)/2;for(;i<len;i+=p){mark[i]=1;s->local_marks++;}}
 int ok=0;if(c>=n){for(size_t i=len;i--;){s->local_tests++;if(!mark[i]&&!--need){*out=lo+2*i;ok=1;break;}}if(!ok&&lo==3&&n==1){*out=2;ok=1;}}else{for(size_t i=0;i<len;i++){s->local_tests++;if(!mark[i]&&!--need){*out=lo+2*i;ok=1;break;}}}
 free(ps);free(mark);return ok;
}
/* Mode 0 compressed chart + existing secant search; 1 local correction;
 * mode 2 adaptive wider local window; no prior index lookup or estimator
 * from a modern prime-counting routine. */
int sc32_rank2_count(uint64_t x,int mode,uint64_t *out,rank2_stats *stats){wheel w;rank2_stats s={0};rank2_chart a={0};if(!out||mode<1||mode>3||!init(&w,mode))return 0;int ok=count2(x,&w,&a,out,&s);release2(&a);free(w.prefix);if(stats)*stats=s;return ok;}
int sc32_rank2_nth(uint64_t n,int mode,int profile,uint64_t *out,rank2_stats *stats){wheel w;rank2_stats s={0};rank2_chart a={0};if(!n||!out||n>LIMIT||mode<1||mode>3||profile<0||profile>3||!init(&w,mode))return 0;int ok=0;if(n==1){*out=2;ok=1;goto end;}
 uint64_t lo=1,lc=0,hi=n*(64-__builtin_clzll(n)),hc=0,x,c,prev_x=1,prev_c=0,last_x=1,last_c=0; if(profile==3)hi=n*(3*(64-__builtin_clzll(n))+2)/4; if(hi>LIMIT)hi=LIMIT;if(hi<3)hi=3;
 for(;;){x=hi;if(!count2(x,&w,&a,&c,&s))goto end;hc=c;if((profile||c==n)&&repair2(x,c,n,&a,out,&s,profile>=2?1048576:65536)){ok=1;goto end;}if(c>=n){if(profile==3&&a.r>=3){uint64_t q=x/3,qc=a.hi[1];if(q>lo&&qc<n){lo=q;lc=qc;}}break;}lo=x;lc=c;if(x==LIMIT)goto end;hi=x>LIMIT/2?LIMIT:x*2;
  if(profile==3&&a.r>=3&&c>a.hi[1]){uint64_t q=x/3,qc=a.hi[1];__uint128_t est=(__uint128_t)(n-c)*(x-q)/(c-qc);est=est+est/8+64;if(est<=LIMIT-x){uint64_t next=x+(uint64_t)est;if(next<hi)hi=next;}}}
 last_x=hi;last_c=hc;prev_x=lo;prev_c=lc;
 while(hi-lo>1){uint64_t width=hi-lo;x=lo+(uint64_t)(((__uint128_t)(n-lc)*width)/(hc-lc));if(last_c!=prev_c){__int128 nx=(__int128)last_x+((__int128)n-last_c)*((__int128)last_x-prev_x)/((__int128)last_c-prev_c);if(nx>lo&&nx<hi)x=(uint64_t)nx;}if(s.calls%12==0)x=lo+width/2;if(x<=lo)x=lo+1;if(x>=hi)x=hi-1;
  if(!count2(x,&w,&a,&c,&s))goto end;
  if((profile||c==n)&&repair2(x,c,n,&a,out,&s,profile>=2?1048576:65536)){ok=1;goto end;}
  prev_x=last_x;prev_c=last_c;last_x=x;last_c=c;if(c<n){lo=x;lc=c;}else{hi=x;hc=c;}
 }
 if(hc==n){*out=hi;ok=1;}
 end:release2(&a);free(w.prefix);if(stats)*stats=s;return ok;
}
