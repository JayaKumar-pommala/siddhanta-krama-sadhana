/* Cycle 21 modern proof acceleration. Norm-one trace recurrence, not a
   Sanskrit primality theorem. Returns 1 for a valid PLUS order witness,
   0 for failed conditions, -1 for invalid arguments. No primality assertion. */
#include <gmp.h>
static void trace(mpz_t out,const mpz_t t,const mpz_t k,const mpz_t n){
    mpz_t a,b,c,d;mpz_inits(a,b,c,d,NULL);
    mpz_set_ui(a,2);mpz_mod(a,a,n);mpz_mod(b,t,n);
    for(size_t i=mpz_sizeinbase(k,2);i-->0;){
        mpz_mul(c,a,b);mpz_sub(c,c,t);mpz_mod(c,c,n);
        if(mpz_tstbit(k,i)){
            mpz_mul(d,b,b);mpz_sub_ui(d,d,2);mpz_mod(d,d,n);
            mpz_set(a,c);mpz_set(b,d);
        }else{
            mpz_mul(d,a,a);mpz_sub_ui(d,d,2);mpz_mod(d,d,n);
            mpz_set(a,d);mpz_set(b,c);
        }
    }
    mpz_set(out,a);mpz_clears(a,b,c,d,NULL);
}
/* Caller supplies output buffer of decimal modulus length + 3. */
int sg_quadratic_trace(const char *ts,const char *ks,const char *ns,char *out){
    mpz_t t,k,n,v;mpz_inits(t,k,n,v,NULL);int ok=-1;
    if(mpz_set_str(t,ts,10)||mpz_set_str(k,ks,10)||mpz_set_str(n,ns,10)||mpz_cmp_ui(n,2)<0||mpz_sgn(k)<0)goto end;
    trace(v,t,k,n);mpz_get_str(out,10,v);ok=1;
end:mpz_clears(t,k,n,v,NULL);return ok;
}
int sg_plus_order(const char *ns,const char *ds,const char *qs,const char *xs,const char *ys){
    mpz_t n,D,q,x,y,v,k,t,g;mpz_inits(n,D,q,x,y,v,k,t,g,NULL);int ok=-1;
    if(mpz_set_str(n,ns,10)||mpz_set_str(D,ds,10)||mpz_set_str(q,qs,10)||mpz_set_str(x,xs,10)||mpz_set_str(y,ys,10))goto end;
    if(mpz_cmp_ui(n,3)<0||mpz_even_p(n)||mpz_cmp_ui(D,1)<0||mpz_cmp(D,n)>=0||mpz_cmp_ui(q,2)<0||mpz_cmp(q,n)>=0||mpz_sgn(x)<0||mpz_cmp(x,n)>=0||mpz_sgn(y)<0||mpz_cmp(y,n)>=0)goto end;
    ok=0;mpz_gcd(g,D,n);if(mpz_cmp_ui(g,1))goto end;
    mpz_mul(v,y,y);mpz_mul(v,v,D);mpz_mul(t,x,x);mpz_sub(t,t,v);mpz_mod(t,t,n);if(mpz_cmp_ui(t,1))goto end;
    mpz_add_ui(k,n,1);if(!mpz_divisible_p(k,q))goto end;
    mpz_mul_ui(t,x,2);mpz_mod(t,t,n);trace(v,t,k,n);if(mpz_cmp_ui(v,2))goto end;
    mpz_divexact(k,k,q);trace(v,t,k,n);mpz_sub_ui(v,v,2);mpz_gcd(g,v,n);if(mpz_cmp_ui(g,1)==0)ok=1;
end:mpz_clears(n,D,q,x,y,v,k,t,g,NULL);return ok;
}
/* Same-GMP control: carry both quadratic coordinates, output twice x.
   No norm assumption for evaluation itself. Caller buffer as above. */
int sg_pair_trace(const char *xs,const char *ys,const char *ds,const char *ks,const char *ns,char *out){
    mpz_t x,y,D,k,n,a,b,u,v,w;mpz_inits(x,y,D,k,n,a,b,u,v,w,NULL);int ok=-1;
    if(mpz_set_str(x,xs,10)||mpz_set_str(y,ys,10)||mpz_set_str(D,ds,10)||mpz_set_str(k,ks,10)||mpz_set_str(n,ns,10)||mpz_cmp_ui(n,2)<0||mpz_sgn(k)<0)goto end;
    mpz_mod(x,x,n);mpz_mod(y,y,n);mpz_mod(D,D,n);mpz_set_ui(a,1);mpz_set_ui(b,0);
    for(size_t i=0;i<mpz_sizeinbase(k,2);i++){
        if(mpz_tstbit(k,i)){
            mpz_mul(u,a,x);mpz_mul(w,b,y);mpz_mul(w,w,D);mpz_add(u,u,w);mpz_mod(u,u,n);
            mpz_mul(v,a,y);mpz_addmul(v,b,x);mpz_mod(v,v,n);mpz_set(a,u);mpz_set(b,v);
        }
        if(i+1<mpz_sizeinbase(k,2)){
            mpz_mul(u,x,x);mpz_mul(w,y,y);mpz_mul(w,w,D);mpz_add(u,u,w);mpz_mod(u,u,n);
            mpz_mul(v,x,y);mpz_mul_ui(v,v,2);mpz_mod(v,v,n);mpz_set(x,u);mpz_set(y,v);
        }
    }
    mpz_mul_ui(a,a,2);mpz_mod(a,a,n);mpz_get_str(out,10,a);ok=1;
end:mpz_clears(x,y,D,k,n,a,b,u,v,w,NULL);return ok;
}
