/* SC18 direct determination, no certificate generation. Existing SC support
 * intersection, neighbor power and quadratic trace relations. 0 composite,
 * 1 proven by divisor coverage, 2 candidate, 3 neither/invalid. */
#include <gmp.h>
#include <stdlib.h>
#include <stdint.h>
#include <limits.h>
typedef struct {mpz_t P[3],B2[3]; unsigned long *basis; size_t count; unsigned char wheel[15016], wheel2[3715], wheel3[450];} chart;
static unsigned long ugcd(unsigned long a,unsigned long b){while(b){unsigned long t=a%b;a=b;b=t;}return a;}
extern int exact_gmp(const char *text);
static void ladder(mpz_t out,unsigned long t,const mpz_t k,const mpz_t n){
 mpz_t a,b,c,d;mpz_inits(a,b,c,d,NULL);mpz_set_ui(a,2);mpz_set_ui(b,t);mpz_mod(b,b,n);
 for(size_t i=mpz_sizeinbase(k,2);i-->0;){
  mpz_mul(c,a,b);mpz_sub_ui(c,c,t);mpz_mod(c,c,n);
  if(mpz_tstbit(k,i)){mpz_mul(d,b,b);mpz_sub_ui(d,d,2);mpz_mod(d,d,n);mpz_set(a,c);mpz_set(b,d);}
  else{mpz_mul(d,a,a);mpz_sub_ui(d,d,2);mpz_mod(d,d,n);mpz_set(a,d);mpz_set(b,c);}
 }mpz_set(out,a);mpz_clears(a,b,c,d,NULL);
}
void *sc19_init(const unsigned long *ps,size_t len,unsigned long B){
 if(B<1021||B>1000000||!len||ps[0]!=2)return NULL;
 chart *h=malloc(sizeof(*h));if(!h)return NULL;
 h->basis=malloc(len*sizeof(*h->basis));if(!h->basis){free(h);return NULL;}h->count=len;
 unsigned long bounds[]={31,1021,B};for(int j=0;j<3;j++){mpz_inits(h->P[j],h->B2[j],NULL);mpz_set_ui(h->P[j],1);mpz_set_ui(h->B2[j],bounds[j]);mpz_mul(h->B2[j],h->B2[j],h->B2[j]);}
 for(size_t i=0;i<len;i++){h->basis[i]=ps[i];int j=ps[i]<=31?0:ps[i]<=1021?1:2;mpz_mul_ui(h->P[j],h->P[j],ps[i]);}
 for(unsigned long r=0;r<=15015;r++)h->wheel[r]=(ugcd(r,30030)==1);
 for(unsigned long r=0;r<=3714;r++)h->wheel2[r]=(ugcd(r,7429)==1);
 for(unsigned long r=0;r<=449;r++)h->wheel3[r]=(ugcd(r,899)==1);
 return h;
}
void sc19_free(chart *h){if(h){for(int i=0;i<3;i++)mpz_clears(h->P[i],h->B2[i],NULL);free(h->basis);free(h);}}
static int known(const chart *h,unsigned long x){size_t a=0,b=h->count;while(a<b){size_t m=a+(b-a)/2;if(h->basis[m]<x)a=m+1;else b=m;}return a<h->count&&h->basis[a]==x;}
static int trace_check(const mpz_t n,unsigned long x,int half,mpz_t a,mpz_t k,mpz_t v){
 mpz_set_ui(a,x*x-1);int chi=mpz_jacobi(a,n);if(!chi)return 0; // n>31^2, D small
 if(chi==1)mpz_sub_ui(k,n,1);else mpz_add_ui(k,n,1);
 int sign=1;if(half){mpz_fdiv_q_2exp(k,k,1);mpz_set_ui(a,2*(x+1));sign=mpz_jacobi(a,n);if(!sign)return 0;}
 ladder(v,2*x,k,n);if(sign>0)return mpz_cmp_ui(v,2)==0;mpz_add_ui(v,v,2);return mpz_cmp(v,n)==0;
}
/* SC19: same trace ladder, omit leading/trailing unused coordinates.
 * Rotation chain: evaluate the odd index and propagate through doubling.
 * At a prime, x²=4 has only ±2 roots and x²=0 only zero.
 * Candidate status remains non-proof above the coverage bound. */
static void short_ladder(mpz_t out,unsigned long t,const mpz_t k,const mpz_t n){
 mpz_t a,b,c,d;mpz_inits(a,b,c,d,NULL);
 mpz_set_ui(a,t);mpz_mod(a,a,n);
 size_t bits=mpz_sizeinbase(k,2);
 if(bits==1){mpz_set(out,a);goto done;}
 mpz_mul(b,a,a);mpz_sub_ui(b,b,2);mpz_mod(b,b,n);
 for(size_t i=bits-1;i-->0;){
  if(i==0){if(mpz_tstbit(k,i)){mpz_mul(a,a,b);mpz_sub_ui(a,a,t);}else{mpz_mul(a,a,a);mpz_sub_ui(a,a,2);}mpz_mod(a,a,n);break;}
  mpz_mul(c,a,b);mpz_sub_ui(c,c,t);mpz_mod(c,c,n);
  if(mpz_tstbit(k,i)){mpz_mul(d,b,b);mpz_sub_ui(d,d,2);mpz_mod(d,d,n);mpz_swap(a,c);mpz_swap(b,d);}
  else{mpz_mul(d,a,a);mpz_sub_ui(d,d,2);mpz_mod(d,d,n);mpz_swap(a,d);mpz_swap(b,c);}
 }mpz_set(out,a);
 done:mpz_clears(a,b,c,d,NULL);
}
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
typedef __uint128_t wide;
typedef struct {uint64_t n,inv,r;} mc;
static mc mont_init(uint64_t n){uint64_t x=1;for(int i=0;i<6;i++)x*=2-n*x;mc m={n,0-x,(uint64_t)(((wide)1<<64)%n)};return m;}
static uint64_t mm(mc m,uint64_t a,uint64_t b){wide t=(wide)a*b,z=(wide)((uint64_t)t*m.inv)*m.n;uint64_t low=(uint64_t)t+(uint64_t)z;wide high=(t>>64)+(z>>64)+(low<(uint64_t)t);if(high>=m.n)high-=m.n;return (uint64_t)high;}
static uint64_t subm(uint64_t a,uint64_t b,uint64_t n){return a>=b?a-b:n-(b-a);}
static uint64_t to_m(mc m,uint64_t a){return (uint64_t)((wide)a*m.r%m.n);}
static uint64_t trace64_ctx(mc m,uint64_t t,uint64_t e,int mont){
 uint64_t n=m.n;uint64_t two=mont?to_m(m,2):2,tt=mont?to_m(m,t):t,a=tt,b;
 if(e==1)return a;
 #define MUL(x,y) (mont?mm(m,(x),(y)):(uint64_t)((wide)(x)*(y)%n))
 b=subm(MUL(a,a),two,n);int i=63-__builtin_clzll(e)-1;
 for(;i>=0;i--){if(i==0){a=(e&1)?subm(MUL(a,b),tt,n):subm(MUL(a,a),two,n);break;}
  uint64_t c=subm(MUL(a,b),tt,n);
  if((e>>i)&1){b=subm(MUL(b,b),two,n);a=c;}else{a=subm(MUL(a,a),two,n);b=c;}
 }
 #undef MUL
 return a;
}
static uint64_t trace64(uint64_t n,uint64_t t,uint64_t e,int mont){mc m=mont?mont_init(n):(mc){n,0,0};uint64_t v=trace64_ctx(m,t,e,mont);return mont?mm(m,v,1):v;}
static int power64(mc m){uint64_t e=m.n-1,v=m.r;for(int i=63-__builtin_clzll(e);i>=0;i--){v=mm(m,v,v);if((e>>i)&1)v=v>=m.n-v?v-(m.n-v):v+v;}return v==m.r;}
static int chain64(mc m,unsigned long t,uint64_t e,int sign){
 unsigned s=__builtin_ctzll(e);uint64_t two=to_m(m,2),neg=m.n-two,v=trace64_ctx(m,t,e>>s,1);
 for(unsigned left=s;;left--){if(!left)return v==(sign==1?two:neg);if(v==two||v==neg)return sign==1;if(!v)return left==1?sign==-1:sign==1;if(left==1)return 0;v=subm(mm(m,v,v),two,m.n);}
}
#endif
static void fast_trace(mpz_t out,unsigned long t,const mpz_t k,const mpz_t n,int mont){
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
 if(mpz_fits_ulong_p(n)&&mpz_fits_ulong_p(k)){mpz_set_ui(out,trace64(mpz_get_ui(n),t,mpz_get_ui(k),mont));return;}
#endif
 short_ladder(out,t,k,n);
}
/* This checks a necessary predecessor relation, not a new primality oracle. */
static int chain(const mpz_t n,unsigned long t,mpz_t k,int sign,mpz_t v,int mode){
 if(mode==0){fast_trace(v,t,k,n,0);return sign==1?mpz_cmp_ui(v,2)==0:(mpz_add_ui(v,v,2),mpz_cmp(v,n)==0);}
 mp_bitcnt_t s=mpz_scan1(k,0);mpz_fdiv_q_2exp(k,k,s);
 if(mode==3)short_ladder(v,t,k,n);else fast_trace(v,t,k,n,mode==2);
 for(mp_bitcnt_t i=0;;i++){
  int pos=mpz_cmp_ui(v,2)==0,zero=mpz_sgn(v)==0;
  mpz_add_ui(v,v,2);int neg=mpz_cmp(v,n)==0;mpz_sub_ui(v,v,2);
  mp_bitcnt_t left=s-i;
  if(!left)return sign==1?pos:neg;
  if(pos||neg)return sign==1;
  if(zero)return left==1?sign==-1:sign==1;
  if(left==1)return 0;
  mpz_mul(v,v,v);mpz_sub_ui(v,v,2);mpz_mod(v,v,n);
 }
}
static int dir_one(const mpz_t n,unsigned long x,mpz_t a,mpz_t k,mpz_t v,int mode){
 mpz_set_ui(a,x*x-1);int chi=mpz_jacobi(a,n);if(!chi)return 0;
 if(chi==1)mpz_sub_ui(k,n,1);else mpz_add_ui(k,n,1);mpz_fdiv_q_2exp(k,k,1);
 mpz_set_ui(a,2*(x+1));int sign=mpz_jacobi(a,n);if(!sign)return 0;
 return chain(n,2*x,k,sign,v,mode);
}
static int directional(const mpz_t n,mpz_t a,mpz_t k,mpz_t v,int extra,int mode){
 int chars[66]={0},seen[66]={0};unsigned long selected=0;
 for(unsigned long x=2;x<=64;x++){
  unsigned long ids[]={x-1,x+1,2};
  for(int j=0;j<3;j++){unsigned long i=ids[j];if(!seen[i]){mpz_set_ui(a,i);chars[i]=mpz_jacobi(a,n);seen[i]=1;}if(!chars[i])return 0;}
  if(chars[x-1]*chars[x+1]!=-1)continue;
  selected=x;mpz_add_ui(k,n,1);mpz_fdiv_q_2exp(k,k,1);
  if(!chain(n,2*x,k,chars[2]*chars[x+1],v,mode))return 0;
  break;
 }
 if(!selected)return dir_one(n,2,a,k,v,mode)&&dir_one(n,3,a,k,v,mode);
 return !extra||selected==2||dir_one(n,2,a,k,v,mode);
}
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
static int fused_directional(const mpz_t n,mpz_t a,mc m){
 int chars[66]={0},seen[66]={0};
 for(unsigned long x=2;x<=64;x++){
  unsigned long ids[]={x-1,x+1,2};
  for(int j=0;j<3;j++){unsigned long i=ids[j];if(!seen[i]){mpz_set_ui(a,i);chars[i]=mpz_jacobi(a,n);seen[i]=1;}if(!chars[i])return 0;}
  if(chars[x-1]*chars[x+1]==-1)return chain64(m,2*x,m.n/2+1,chars[2]*chars[x+1]);
 }
 for(unsigned long x=2;x<=3;x++){mpz_set_ui(a,x*x-1);int chi=mpz_jacobi(a,n);mpz_set_ui(a,2*(x+1));int sign=mpz_jacobi(a,n);if(!chi||!sign||!chain64(m,2*x,m.n/2+(chi==-1),sign))return 0;}
 return 1;
}
#endif
/* Public arithmetic probe for independent recurrence validation. */
int sc19_trace_probe(const char *ns,unsigned long t,const char *es,int mode,char *out,size_t cap){
 mpz_t n,e,v;mpz_inits(n,e,v,NULL);int ok=0;
 if(!mpz_set_str(n,ns,10)&&!mpz_set_str(e,es,10)&&mpz_cmp_ui(n,t)>0&&mpz_odd_p(n)&&mpz_sgn(e)>0){
 if(mode==3)short_ladder(v,t,e,n);else fast_trace(v,t,e,n,mode==2);
 if(mpz_sizeinbase(v,10)+2<=cap){mpz_get_str(out,10,v);ok=1;}}
 mpz_clears(n,e,v,NULL);return ok;
}
/* modes: 0 support, 1 full trace, 2 signed trace, 3 two signed traces,
 * 4 existing neighbor-power + signed trace, 5 adaptive (31 only beyond B²),
 * 6 adaptive Fermat+two signed traces. */
static int classify(const chart *h,const mpz_t n,int mode,mpz_t a,mpz_t k,mpz_t v){
 if(mpz_cmp_ui(n,2)<0)return 3;
 if(mpz_cmp_ui(n,1021)<=0)return known(h,mpz_get_ui(n));
 if(mpz_even_p(n))return 0;
 if(mode>=8){unsigned long r=(mode>=18&&mpz_fits_ulong_p(n))?mpz_get_ui(n)%30030UL:mpz_fdiv_ui(n,30030);if(r>15015)r=30030-r;if(!h->wheel[r])return 0;
  if(mode>=18){unsigned long u,w;if(mpz_fits_ulong_p(n)){unsigned long z=mpz_get_ui(n);u=z%7429UL;w=z%899UL;}else{unsigned long z=mpz_fdiv_ui(n,6678671UL);u=z%7429UL;w=z%899UL;}if(u>3714)u=7429-u;if(w>449)w=899-w;if(!h->wheel2[u]||!h->wheel3[w])return 0;}
  else if(ugcd(mpz_fdiv_ui(n,6678671UL),6678671UL)!=1)return 0;
  if(mpz_cmp(n,h->B2[0])<=0)return 1;
 }
 for(int j=mode>=8?1:0;j<3;j++){
  if(j>0&&mode>=5&&mpz_cmp(n,h->B2[2])>0)break;
  mpz_gcd(v,n,h->P[j]);if(mpz_cmp_ui(v,1))return 0;
  if(mpz_cmp(n,h->B2[j])<=0)return 1;
 }
 if(mode==0)return 2;
 if(mode>=8&&mpz_perfect_square_p(n))return 0;
 #if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
 if((mode==16||mode==17||mode==19)&&mpz_fits_ulong_p(n)){mc m=mont_init(mpz_get_ui(n));return (mode==17?(fused_directional(n,a,m)&&power64(m)):(power64(m)&&fused_directional(n,a,m)))?2:0;}
#endif
 if(mode>=4){mpz_set_ui(a,2);mpz_sub_ui(k,n,1);mpz_powm(v,a,k,n);if(mpz_cmp_ui(v,1))return 0;}
 if(mode>=8)return directional(n,a,k,v,mode==15,mode==11?0:(mode==13||mode==16||mode==17||mode==19)?2:mode==14?3:1)?2:0;
 if(!trace_check(n,2,mode!=1,a,k,v))return 0;
 if((mode==3||mode==6)&&!trace_check(n,3,1,a,k,v))return 0;
 return 2;
}
/* same native batch boundary and decimal parsing for all profiles. */
int sc19_batch(const chart *h,const char *const *ns,size_t len,int mode,unsigned char *out){
 if(!h||mode<11||mode>19)return 0;
 mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);
 for(size_t i=0;i<len;i++){
  if(mode==10){int s=exact_gmp(ns[i]);out[i]=s<0?3:s;continue;}
  if(mpz_set_str(n,ns[i],10)){out[i]=3;continue;}
  if(mode==7){int s=mpz_cmp_ui(n,2)<0?0:mpz_probab_prime_p(n,25);out[i]=mpz_cmp_ui(n,2)<0?3:s==2?1:s==1?2:0;}
  else out[i]=classify(h,n,mode,a,k,v);
 }mpz_clears(n,a,k,v,NULL);return 1;
}

#include "sc20_micro.inc"

#include "sc21_gati.inc"

#include "sc22_trikala.inc"

#include "sc23_laya.inc"

#include "sc24_samanvaya.inc"

#include "sc25_ekikrta.inc"

#include "sc26_bahu.inc"

#include "sc27_samksepa.inc"

#include "sc28_mula.inc"

#include "sc29_vyapaka.inc"

#include "sc30_abheda.inc"
#include "sc31_sammiti.inc"

#include "../modern/sc30_reference.inc"

#include "sc32_purna.inc"
