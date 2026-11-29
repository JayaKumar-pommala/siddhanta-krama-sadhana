/* Cycle 23: Jacobian mixed addition and doubling; generation accelerator.
 * X/Z^2,Y/Z^3. No inversion until normalization. Over composite moduli
 * exceptional branches may not describe the group over every divisor;
 * never use this kernel alone to accept a primality proof. The independent
 * guarded affine certificate verifier remains authoritative.
 */
#include <gmp.h>
#include <stddef.h>
#include <string.h>
#define ADD(r,a,b) do{mpz_add(r,a,b);mpz_mod(r,r,n);}while(0)
#define SUB(r,a,b) do{mpz_sub(r,a,b);mpz_mod(r,r,n);}while(0)
#define MUL(r,a,b) do{mpz_mul(r,a,b);mpz_mod(r,r,n);}while(0)
#define SCALE(r,a,k) do{mpz_mul_ui(r,a,k);mpz_mod(r,r,n);}while(0)
static void dbl(mpz_t X,mpz_t Y,mpz_t Z,const mpz_t A,const mpz_t n,mpz_t *s){
 if(!mpz_sgn(Z)||!mpz_sgn(Y)){mpz_set_ui(Z,0);return;}
 /* S=4XY²; M=3X²+A Z⁴; X'=M²-2S; Y'=M(S-X')-8Y⁴; Z'=2YZ */
 MUL(s[0],Y,Y); MUL(s[1],X,s[0]); SCALE(s[1],s[1],4);
 MUL(s[2],X,X); SCALE(s[2],s[2],3); MUL(s[3],Z,Z); MUL(s[3],s[3],s[3]); MUL(s[3],s[3],A); ADD(s[2],s[2],s[3]);
 MUL(s[4],s[2],s[2]); SCALE(s[5],s[1],2); SUB(s[4],s[4],s[5]);
 SUB(s[5],s[1],s[4]); MUL(s[5],s[2],s[5]); MUL(s[0],s[0],s[0]); SCALE(s[0],s[0],8); SUB(s[5],s[5],s[0]);
 MUL(Z,Y,Z); SCALE(Z,Z,2); mpz_set(X,s[4]);mpz_set(Y,s[5]);
}
static void mixed(mpz_t X,mpz_t Y,mpz_t Z,const mpz_t x,const mpz_t y,const mpz_t A,const mpz_t n,mpz_t *s){
 if(!mpz_sgn(Z)){mpz_set(X,x);mpz_set(Y,y);mpz_set_ui(Z,1);return;}
 /* H=x Z²-X; r=y Z³-Y; X'=r²-H³-2XH²;
  * Y'=r(XH²-X')-YH³; Z'=ZH. */
 MUL(s[0],Z,Z); MUL(s[1],x,s[0]); SUB(s[1],s[1],X);
 MUL(s[2],s[0],Z); MUL(s[2],y,s[2]); SUB(s[2],s[2],Y);
 if(!mpz_sgn(s[1])){if(!mpz_sgn(s[2]))dbl(X,Y,Z,A,n,s);else mpz_set_ui(Z,0);return;}
 MUL(s[3],s[1],s[1]); MUL(s[4],s[3],s[1]); MUL(s[5],X,s[3]);
 MUL(s[6],s[2],s[2]); SUB(s[6],s[6],s[4]); SCALE(s[7],s[5],2); SUB(s[6],s[6],s[7]);
 SUB(s[7],s[5],s[6]); MUL(s[7],s[2],s[7]); MUL(s[8],Y,s[4]); SUB(s[7],s[7],s[8]);
 MUL(Z,Z,s[1]);mpz_set(X,s[6]);mpz_set(Y,s[7]);
}
/* Return 1 finite, 0 infinity, -1 invalid/normalization failure. */
int sg_ec_mul_projective(const char *ks,const char *xs,const char *ys,const char *as,const char *ns,char *ox,char *oy,size_t cap){
 mpz_t k,x,y,A,n,X,Y,Z,inv,s[9];mpz_inits(k,x,y,A,n,X,Y,Z,inv,NULL);for(int i=0;i<9;i++)mpz_init(s[i]);int rc=-1;
 if(mpz_set_str(k,ks,10)||mpz_set_str(x,xs,10)||mpz_set_str(y,ys,10)||mpz_set_str(A,as,10)||mpz_set_str(n,ns,10)||mpz_sgn(k)<0||mpz_cmp_ui(n,5)<0)goto done;
 mpz_mod(x,x,n);mpz_mod(y,y,n);mpz_mod(A,A,n);mpz_set_ui(Z,0);
 for(size_t i=mpz_sizeinbase(k,2);i-- >0;){dbl(X,Y,Z,A,n,s);if(mpz_tstbit(k,i))mixed(X,Y,Z,x,y,A,n,s);}
 if(!mpz_sgn(Z)){rc=0;goto done;}if(!mpz_invert(inv,Z,n))goto done;
 MUL(s[0],inv,inv); MUL(X,X,s[0]); MUL(s[0],s[0],inv); MUL(Y,Y,s[0]);
 if(mpz_sizeinbase(X,10)+2>cap||mpz_sizeinbase(Y,10)+2>cap)goto done;
 mpz_get_str(ox,10,X);mpz_get_str(oy,10,Y);rc=1;
 done:for(int i=0;i<9;i++)mpz_clear(s[i]);mpz_clears(k,x,y,A,n,X,Y,Z,inv,NULL);return rc;
}
/* Same GMP arithmetic, affine control; checked denominator, no field
 * assumption on inversion. Benchmark control only, not a certificate API. */
static int affine_add(mpz_t X,mpz_t Y,int *inf,const mpz_t x,const mpz_t y,int qinf,const mpz_t A,const mpz_t n,mpz_t *s){
 if(qinf)return 1;
 if(*inf){mpz_set(X,x);mpz_set(Y,y);*inf=0;return 1;}
 if(mpz_cmp(X,x)==0){ADD(s[0],Y,y);if(!mpz_sgn(s[0])){*inf=1;return 1;}
  if(mpz_cmp(Y,y)!=0)return 0;
  SCALE(s[0],Y,2);MUL(s[1],X,X);SCALE(s[1],s[1],3);ADD(s[1],s[1],A);
 }else{SUB(s[0],x,X);SUB(s[1],y,Y);}
 if(!mpz_invert(s[2],s[0],n))return 0;
 MUL(s[1],s[1],s[2]);MUL(s[3],s[1],s[1]);SUB(s[3],s[3],X);SUB(s[3],s[3],x);
 SUB(s[4],X,s[3]);MUL(s[4],s[4],s[1]);SUB(s[4],s[4],Y);mpz_set(X,s[3]);mpz_set(Y,s[4]);return 1;
}
int sg_ec_mul_affine_control(const char *ks,const char *xs,const char *ys,const char *as,const char *ns,char *ox,char *oy,size_t cap){
 mpz_t k,x,y,A,n,X,Y,s[5];mpz_inits(k,x,y,A,n,X,Y,NULL);for(int i=0;i<5;i++)mpz_init(s[i]);int rc=-1,inf=1;
 if(mpz_set_str(k,ks,10)||mpz_set_str(x,xs,10)||mpz_set_str(y,ys,10)||mpz_set_str(A,as,10)||mpz_set_str(n,ns,10)||mpz_sgn(k)<0||mpz_cmp_ui(n,5)<0)goto done;
 mpz_mod(x,x,n);mpz_mod(y,y,n);mpz_mod(A,A,n);
 for(size_t i=mpz_sizeinbase(k,2);i-- >0;){if(!affine_add(X,Y,&inf,X,Y,inf,A,n,s))goto done;if(mpz_tstbit(k,i)&&!affine_add(X,Y,&inf,x,y,0,A,n,s))goto done;}
 if(inf){rc=0;goto done;}if(mpz_sizeinbase(X,10)+2>cap||mpz_sizeinbase(Y,10)+2>cap)goto done;
 mpz_get_str(ox,10,X);mpz_get_str(oy,10,Y);rc=1;
 done:for(int i=0;i<5;i++)mpz_clear(s[i]);mpz_clears(k,x,y,A,n,X,Y,NULL);return rc;
}
