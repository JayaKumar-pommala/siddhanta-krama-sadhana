/* SC30 REFERENCE ONLY. Not called by SC determination.
 * Same SC25 prefilter for paired comparison, then deterministic seven-base
 * Miller-Rabin with GMP or native Montgomery arithmetic. GMP BPSW/25 controls. */
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
static const uint64_t bases30_ref[]={2,325,9375,28178,450775,9780504,1795265022};
static int mr30_ref(uint64_t u,mpz_t n,mpz_t a,mpz_t k,mpz_t v,int native){
 unsigned s=__builtin_ctzll(u-1);uint64_t d=(u-1)>>s;mc m={0,0,0};if(native)m=mont_init(u);else mpz_set_ui(k,d);
 for(unsigned i=0;i<7;i++){uint64_t b=bases30_ref[i]%u;if(!b)continue;uint64_t z,one,neg;
  if(native){one=m.r;neg=u-one;b=to_m(m,b);z=b;for(int j=62-__builtin_clzll(d);j>=0;j--){z=mm(m,z,z);if((d>>j)&1)z=mm(m,z,b);}}
  else{one=1;neg=u-1;mpz_set_ui(a,b);mpz_powm(v,a,k,n);z=mpz_get_ui(v);}
  if(z==one||z==neg)continue;unsigned j;for(j=1;j<s;j++){z=native?mm(m,z,z):red27(z,z,u,1);if(z==neg)break;if(z==one)return 0;}if(j==s)return 0;
 }return 1;
}
int sc30_ref_batch(const ek25 *h,const uint64_t *ns,size_t len,int mode,unsigned char *out){
 if(!h||!ns||!out||mode<0||mode>3)return 0;mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);
 for(size_t i=0;i<len;i++){uint64_t u=ns[i];unsigned code=0;if(mode!=3){int pre=pre25(h,u,85,n,v,&code);if(pre>=0){out[i]=pre;continue;}}else{if(u<2){out[i]=3;continue;}mpz_set_ui(n,u);}
  if(mode<2)out[i]=mr30_ref(u,n,a,k,v,mode==1);else{int r=mpz_probab_prime_p(n,mode==2?25:24);out[i]=r==2?1:r==1?2:0;}
 }mpz_clears(n,a,k,v,NULL);return 1;
}
const char *sc30_gmp_version(void){return gmp_version;}
#endif
