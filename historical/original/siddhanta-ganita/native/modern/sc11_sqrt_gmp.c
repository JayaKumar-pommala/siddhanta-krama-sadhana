/* SC11 search accelerator only. Verified root or no root; no proof of primality.
 * Bounded Tonelli-Shanks, identical prime-field branch structure to SG22.
 */
#include <gmp.h>
#include <stddef.h>
int sg_sc11_sqrt(const char *as,const char *ns,char *out,size_t cap){
 mpz_t a,n,nm1,e,q,z,c,r,t,b,u;mpz_inits(a,n,nm1,e,q,z,c,r,t,b,u,NULL);int rc=-1;
 if(mpz_set_str(a,as,10)||mpz_set_str(n,ns,10)||mpz_cmp_ui(n,3)<0||mpz_even_p(n))goto done;
 mpz_mod(a,a,n);if(!mpz_sgn(a)){mpz_set_ui(r,0);goto verify;}
 rc=0; if(mpz_jacobi(a,n)!=1)goto done;
 mpz_sub_ui(nm1,n,1);mp_bitcnt_t s=mpz_scan1(nm1,0);mpz_fdiv_q_2exp(e,nm1,1);
 mpz_powm(u,a,e,n);if(mpz_cmp_ui(u,1))goto done;
 if(s==1){mpz_add_ui(e,n,1);mpz_fdiv_q_2exp(e,e,2);mpz_powm(r,a,e,n);goto verify;}
 mpz_fdiv_q_2exp(q,nm1,s);int found=0;
 for(unsigned long j=2;j<128&&mpz_cmp_ui(n,j)>0;j++){
  mpz_set_ui(z,j);if(mpz_jacobi(z,n)!=-1)continue;mpz_powm(u,z,e,n);if(mpz_cmp(u,nm1)==0){found=1;break;}
 }
 if(!found)goto done;
 mpz_powm(c,z,q,n);mpz_add_ui(e,q,1);mpz_fdiv_q_2exp(e,e,1);mpz_powm(r,a,e,n);mpz_powm(t,a,q,n);
 mp_bitcnt_t m=s;
 while(mpz_cmp_ui(t,1)){
  mpz_mul(u,t,t);mpz_mod(u,u,n);mp_bitcnt_t i=1;
  while(i<m&&mpz_cmp_ui(u,1)){mpz_mul(u,u,u);mpz_mod(u,u,n);i++;}if(i>=m)goto done;
  mpz_set_ui(e,0);mpz_setbit(e,m-i-1);mpz_powm(b,c,e,n);mpz_mul(r,r,b);mpz_mod(r,r,n);mpz_mul(c,b,b);mpz_mod(c,c,n);mpz_mul(t,t,c);mpz_mod(t,t,n);m=i;
 }
 verify:mpz_mul(u,r,r);mpz_mod(u,u,n);if(mpz_cmp(u,a)){rc=0;goto done;}
 if(mpz_sizeinbase(r,10)+2>cap){rc=-1;goto done;}mpz_get_str(out,10,r);rc=1;
 done:mpz_clears(a,n,nm1,e,q,z,c,r,t,b,u,NULL);return rc;
}
