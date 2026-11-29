/* Exact bounded MR with the same witness schedule as Cycle 16/17.
   Comparison only. 1 prime, 0 composite, -1 unsupported, -2 invalid. */
#include <gmp.h>
#include <stdint.h>
static const unsigned long small[]={2,3,5,7,11,13,17,19,23,29,31,37,41};
static const unsigned long b64[]={2,325,9375,28178,450775,9780504,1795265022};
static const unsigned long b3[]={2,7,61};
int exact_gmp(const char *text){
  mpz_t n,lim,nm1,d,a,x;
  mpz_inits(n,lim,nm1,d,a,x,NULL);
  int result=-2;
  if(mpz_set_str(n,text,10))goto finish;
  if(mpz_cmp_ui(n,2)<0){result=0;goto finish;}
  mpz_set_str(lim,"3317044064679887385961981",10);
  if(mpz_cmp(n,lim)>=0){result=-1;goto finish;}
  for(int i=0;i<13;i++){if(mpz_cmp_ui(n,small[i])==0){result=1;goto finish;}if(mpz_divisible_ui_p(n,small[i])){result=0;goto finish;}}
  if(mpz_cmp_ui(n,1681)<0){result=1;goto finish;}
  const unsigned long *bases=small; int count;
  if(mpz_cmp_ui(n,2047)<0)count=1;
  else if(mpz_cmp_ui(n,1373653)<0)count=2;
  else if(mpz_cmp_ui(n,25326001)<0)count=3;
  else if(mpz_cmp_ui(n,4759123141UL)<0){bases=b3;count=3;}
  else if(mpz_sizeinbase(n,2)<=64){bases=b64;count=7;}
  else{mpz_set_str(lim,"318665857834031151167461",10);count=mpz_cmp(n,lim)<0?12:13;}
  mpz_sub_ui(nm1,n,1);mp_bitcnt_t s=mpz_scan1(nm1,0);mpz_fdiv_q_2exp(d,nm1,s);
  for(int i=0;i<count;i++){
    mpz_set_ui(a,bases[i]);mpz_mod(a,a,n);if(mpz_sgn(a)==0)continue;
    mpz_powm(x,a,d,n);
    if(mpz_cmp_ui(x,1)==0||mpz_cmp(x,nm1)==0)continue;
    int pass=0;
    for(mp_bitcnt_t k=1;k<s;k++){mpz_mul(x,x,x);mpz_mod(x,x,n);if(mpz_cmp(x,nm1)==0){pass=1;break;}if(mpz_cmp_ui(x,1)==0)break;}
    if(!pass){result=0;goto finish;}
  }
  result=1;
finish:mpz_clears(n,lim,nm1,d,a,x,NULL);return result;
}
