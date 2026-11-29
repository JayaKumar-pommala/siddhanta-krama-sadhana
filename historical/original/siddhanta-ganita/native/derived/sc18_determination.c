/* SC18 direct determination, no certificate generation. Existing SC support
 * intersection, neighbor power and quadratic trace relations. 0 composite,
 * 1 proven by divisor coverage, 2 candidate, 3 neither/invalid. */
#include <gmp.h>
#include <stdlib.h>
#include <stdint.h>
#include <limits.h>
typedef struct {mpz_t P[3],B2[3]; unsigned long *basis; size_t count; unsigned char wheel[15016];} chart;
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
void *sc18_init(const unsigned long *ps,size_t len,unsigned long B){
 if(B<1021||B>1000000||!len||ps[0]!=2)return NULL;
 chart *h=malloc(sizeof(*h));if(!h)return NULL;
 h->basis=malloc(len*sizeof(*h->basis));if(!h->basis){free(h);return NULL;}h->count=len;
 unsigned long bounds[]={31,1021,B};for(int j=0;j<3;j++){mpz_inits(h->P[j],h->B2[j],NULL);mpz_set_ui(h->P[j],1);mpz_set_ui(h->B2[j],bounds[j]);mpz_mul(h->B2[j],h->B2[j],h->B2[j]);}
 for(size_t i=0;i<len;i++){h->basis[i]=ps[i];int j=ps[i]<=31?0:ps[i]<=1021?1:2;mpz_mul_ui(h->P[j],h->P[j],ps[i]);}
 for(unsigned long r=0;r<=15015;r++)h->wheel[r]=(ugcd(r,30030)==1);
 return h;
}
void sc18_free(chart *h){if(h){for(int i=0;i<3;i++)mpz_clears(h->P[i],h->B2[i],NULL);free(h->basis);free(h);}}
static int known(const chart *h,unsigned long x){size_t a=0,b=h->count;while(a<b){size_t m=a+(b-a)/2;if(h->basis[m]<x)a=m+1;else b=m;}return a<h->count&&h->basis[a]==x;}
static int trace_check(const mpz_t n,unsigned long x,int half,mpz_t a,mpz_t k,mpz_t v){
 mpz_set_ui(a,x*x-1);int chi=mpz_jacobi(a,n);if(!chi)return 0; // n>31^2, D small
 if(chi==1)mpz_sub_ui(k,n,1);else mpz_add_ui(k,n,1);
 int sign=1;if(half){mpz_fdiv_q_2exp(k,k,1);mpz_set_ui(a,2*(x+1));sign=mpz_jacobi(a,n);if(!sign)return 0;}
 ladder(v,2*x,k,n);if(sign>0)return mpz_cmp_ui(v,2)==0;mpz_add_ui(v,v,2);return mpz_cmp(v,n)==0;
}
/* Same ladder arithmetic, fixed-width representation for machine-sized
 * operands. This is a representation optimization, not another test. */
static void ladder_native(mpz_t out,unsigned long t,const mpz_t k,const mpz_t n){
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
 if(mpz_fits_ulong_p(n)&&mpz_fits_ulong_p(k)){
  unsigned long m=mpz_get_ui(n),e=mpz_get_ui(k),a=2,b=t;
  for(size_t i=mpz_sizeinbase(k,2);i-->0;){
   unsigned long c=(unsigned long)(((__uint128_t)a*b)%m);c=c>=t?c-t:m-(t-c);
   if((e>>i)&1){unsigned long d=(unsigned long)(((__uint128_t)b*b)%m);d=d>=2?d-2:m-(2-d);a=c;b=d;}
   else{unsigned long d=(unsigned long)(((__uint128_t)a*a)%m);d=d>=2?d-2:m-(2-d);a=d;b=c;}
  }
  mpz_set_ui(out,a);return;
 }
#endif
 ladder(out,t,k,n);
}
/* Select a nonresidue orientation from x=2..64. The signed character
 * is composed from x-1, x+1 and 2. No nonresidue found => no trace
 * assertion, candidate remains explicitly inconclusive. */
static int directional(const mpz_t n,mpz_t a,mpz_t k,mpz_t v,int extra,int fast64){
 int chars[66]={0},seen[66]={0};unsigned long selected=0;
 for(unsigned long x=2;x<=64;x++){
  unsigned long ids[]={x-1,x+1,2};
  for(int j=0;j<3;j++){unsigned long i=ids[j];if(!seen[i]){mpz_set_ui(a,i);chars[i]=mpz_jacobi(a,n);seen[i]=1;}if(!chars[i])return 0;}
  if(chars[x-1]*chars[x+1]!=-1)continue;
  selected=x;mpz_add_ui(k,n,1);mpz_fdiv_q_2exp(k,k,1);if(fast64)ladder_native(v,2*x,k,n);else ladder(v,2*x,k,n);
  if(chars[2]*chars[x+1]>0){if(mpz_cmp_ui(v,2))return 0;}
  else{mpz_add_ui(v,v,2);if(mpz_cmp(v,n))return 0;}
  break;
 }
 if(!selected)return trace_check(n,2,1,a,k,v)&&trace_check(n,3,1,a,k,v);
 return !extra||selected==2||trace_check(n,2,1,a,k,v);
}
/* modes: 0 support, 1 full trace, 2 signed trace, 3 two signed traces,
 * 4 existing neighbor-power + signed trace, 5 adaptive (31 only beyond B²),
 * 6 adaptive Fermat+two signed traces. */
static int classify(const chart *h,const mpz_t n,int mode,mpz_t a,mpz_t k,mpz_t v){
 if(mpz_cmp_ui(n,2)<0)return 3;
 if(mpz_cmp_ui(n,1021)<=0)return known(h,mpz_get_ui(n));
 if(mpz_even_p(n))return 0;
 if(mode>=8){unsigned long r=mpz_fdiv_ui(n,30030);if(r>15015)r=30030-r;if(!h->wheel[r])return 0;
  if(ugcd(mpz_fdiv_ui(n,6678671UL),6678671UL)!=1)return 0;
  if(mpz_cmp(n,h->B2[0])<=0)return 1;
 }
 for(int j=mode>=8?1:0;j<3;j++){
  if(j>0&&mode>=5&&mpz_cmp(n,h->B2[2])>0)break;
  mpz_gcd(v,n,h->P[j]);if(mpz_cmp_ui(v,1))return 0;
  if(mpz_cmp(n,h->B2[j])<=0)return 1;
 }
 if(mode==0)return 2;
 if(mode>=8&&mpz_perfect_square_p(n))return 0;
 if(mode>=4){mpz_set_ui(a,2);mpz_sub_ui(k,n,1);mpz_powm(v,a,k,n);if(mpz_cmp_ui(v,1))return 0;}
 if(mode>=8)return directional(n,a,k,v,mode==9,mode==11)?2:0;
 if(!trace_check(n,2,mode!=1,a,k,v))return 0;
 if((mode==3||mode==6)&&!trace_check(n,3,1,a,k,v))return 0;
 return 2;
}
/* same native batch boundary and decimal parsing for all profiles. */
int sc18_batch(const chart *h,const char *const *ns,size_t len,int mode,unsigned char *out){
 if(!h||mode<0||mode>11)return 0;
 mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);
 for(size_t i=0;i<len;i++){
  if(mode==10){int s=exact_gmp(ns[i]);out[i]=s<0?3:s;continue;}
  if(mpz_set_str(n,ns[i],10)){out[i]=3;continue;}
  if(mode==7){int s=mpz_cmp_ui(n,2)<0?0:mpz_probab_prime_p(n,25);out[i]=mpz_cmp_ui(n,2)<0?3:s==2?1:s==1?2:0;}
  else out[i]=classify(h,n,mode,a,k,v);
 }mpz_clears(n,a,k,v,NULL);return 1;
}
