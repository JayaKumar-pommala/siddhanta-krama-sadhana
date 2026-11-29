/* SC32-R: quotient-compressed exclusion chart. Derived from the SC support
 * invariant; mathematically equivalent to classical combinatorial counting.
 * No prime-index table, no enumeration of preceding primes, no MR internally. */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define LIMIT UINT64_C(100000000000)
typedef struct {uint64_t calls,updates,local_tests,peak_cells;} rank_stats;
static uint64_t root(uint64_t n){uint64_t r=(uint64_t)sqrt((double)n);while((r+1)*(r+1)<=n)++r;while(r*r>n)--r;return r;}
typedef struct {unsigned w,k,phi;unsigned *prefix;unsigned primes[11];} wheel;
static int init(wheel *w,int mode){static const unsigned ps[]={2,3,5,7,11};memset(w,0,sizeof(*w));if(mode<0||mode>3)return 0;w->k=mode?mode+2:0;w->w=1;for(unsigned j=0;j<w->k;j++){w->primes[j]=ps[j];w->w*=ps[j];}w->prefix=calloc(w->w+1,sizeof(unsigned));if(!w->prefix)return 0;for(unsigned i=1;i<=w->w;i++){int ok=1;for(unsigned j=0;j<w->k;j++)if(i%ps[j]==0){ok=0;break;}w->prefix[i]=w->prefix[i-1]+ok;}w->phi=w->prefix[w->w];return 1;}
static inline uint64_t initial(uint64_t v,const wheel *w){if(!v)return 0;if(!w->k)return v-1;uint64_t z=v/w->w*w->phi+w->prefix[v%w->w]-1;for(unsigned j=0;j<w->k;j++)z+=v>=w->primes[j];return z;}
static int count(uint64_t x,const wheel *w,uint64_t *out,uint64_t **basis,uint64_t *bound,rank_stats *s){if(x<2){*out=0;if(basis)*basis=NULL;if(bound)*bound=0;return 1;}if(x>LIMIT)return 0;uint64_t r=root(x);uint64_t *mem=malloc(2*(r+1)*sizeof(uint64_t));if(!mem)return 0;uint64_t *lo=mem,*hi=mem+r+1;s->calls++;if(2*(r+1)>s->peak_cells)s->peak_cells=2*(r+1);lo[0]=0;hi[0]=0;
 for(uint64_t i=1;i<=r;i++){lo[i]=initial(i,w);hi[i]=initial(x/i,w);}uint64_t start=w->k?w->primes[w->k-1]+1:2;
 for(uint64_t p=start;p<=r;p++){if(lo[p]==lo[p-1])continue;uint64_t before=lo[p-1],p2=p*p,last=x/p2;if(last>r)last=r;uint64_t split=r/p;
  /* For i*p<=r, quotient is a high cell; otherwise low. Ascending i
   * reads only not-yet-updated high cells; low updates follow. */
  uint64_t i=1,stop=split<last?split:last;
  for(;i<=stop;i++)hi[i]-=hi[i*p]-before;
  uint64_t xp=x/p;for(;i<=last;i++)hi[i]-=lo[xp/i]-before;
  s->updates+=last;
  if(p2<=r){uint64_t v=r,q=v/p;while(v>=p2){uint64_t first=q*p,delta=lo[q]-before; if(first<p2)first=p2;do{lo[v]-=delta;}while(v--!=first);q--;}s->updates+=r-p2+1;}
 }
 *out=hi[1];if(basis){*basis=mem;*bound=r;}else free(mem);return 1;}
int sc32_rank_count(uint64_t x,int mode,uint64_t *out,rank_stats *s){wheel w;rank_stats st={0};if(!out||!init(&w,mode))return 0;int ok=count(x,&w,out,NULL,NULL,&st);free(w.prefix);if(s)*s=st;return ok;}
/* Exact rank-guided search. Interpolation only chooses the next chart.
 * The bracket is maintained by exact counts, never by approximation. */
static int nth(uint64_t n,int mode,uint64_t *out,rank_stats *stats,int secant){if(!n||!out||n>LIMIT)return 0;wheel w;rank_stats s={0};if(!init(&w,mode))return 0;uint64_t lo=1,lc=0,hi=n, hc=0,x=0,c=0,*basis=NULL,bound=0;int ok=0;
 unsigned bits=64-__builtin_clzll(n);if(n>LIMIT/bits)hi=LIMIT;else hi=n*bits;if(hi<2)hi=2;
 for(;;){if(!count(hi,&w,&hc,&basis,&bound,&s))goto end;if(hc==n){x=hi;goto found;}free(basis);basis=NULL;if(hc>n)break;lo=hi;lc=hc;if(hi==LIMIT)goto end;hi=hi>LIMIT/2?LIMIT:hi*2;}
 uint64_t prev_x=hi,prev_c=hc,last_x=lo,last_c=lc;
 while(hi-lo>1){uint64_t width=hi-lo; /* integer interpolation, guaranteed progress */
  x=lo+(uint64_t)(((__uint128_t)(n-lc)*width)/(hc-lc));if(secant&&last_c!=prev_c){__int128_t nx=(__int128_t)last_x+((__int128_t)n-last_c)*((__int128_t)last_x-prev_x)/((__int128_t)last_c-prev_c);if(nx>lo&&nx<hi)x=(uint64_t)nx;}
  /* Force bisection periodically to avoid stagnation. */
  if(s.calls%12==0)x=lo+width/2;
  if(x<=lo)x=lo+1;
  if(x>=hi)x=hi-1;
  if(!count(x,&w,&c,&basis,&bound,&s))goto end;
  if(c==n)goto found;
  prev_x=last_x;prev_c=last_c;last_x=x;last_c=c;free(basis);basis=NULL;if(c<n){lo=x;lc=c;}else{hi=x;hc=c;}
 }
 /* Monotonic rank changes by at most one. This branch is defensive. */
 x=hi;if(!count(x,&w,&c,&basis,&bound,&s)||c!=n)goto end;
 found: /* pi(x)=n; recover largest prime <=x using exact local division.
 No preceding prime enumeration. Build only the already determined basis. */
 if(x==2){*out=2;ok=1;goto end;}if(!(x&1))x--;while(x>=3){int prime=1;s.local_tests++;for(uint64_t p=2;p*p<=x;p++){if(basis[p]!=basis[p-1]&&x%p==0){prime=0;break;}}if(prime){*out=x;ok=1;goto end;}x-=2;}*out=2;ok=1;
 end:free(basis);free(w.prefix);if(stats)*stats=s;return ok;
}

int sc32_rank_nth(uint64_t n,int mode,uint64_t *out,rank_stats *s){return nth(n,mode,out,s,0);}
int sc32_rank_nth_secant(uint64_t n,int mode,uint64_t *out,rank_stats *s){return nth(n,mode,out,s,1);}

#include "sc32_rank2.inc"

#include "sc32_rank2_v1.inc"

#include "sc32_rank2_v2.inc"

#include "sc32_rank2_v3.inc"

#include "sc32_rank2_v4.inc"

#include "sc32_rank2_v5.inc"

#include "sc32_rank2_v6.inc"

#include "sc32_rank2_v7.inc"

#include "sc32_rank2_v8.inc"

#include "sc32_rank2_v9.inc"

#include "sc32_rank2_v10.inc"

#include "sc32_rank2_v11.inc"

#include "sc32_rank2_v12.inc"

#include "sc32_rank2_v13.inc"

#include "sc32_rank2_v14.inc"

#include "sc32_rank2_v15.inc"

#include "sc32_rank2_v16.inc"
