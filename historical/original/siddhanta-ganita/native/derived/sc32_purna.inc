/* SC32: resolved-order pruning and cost-aware remaining witness evaluation.
 * All evidence from SC30/31, no external classifier, no recursive proof. */
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
/* Signed endpoint resolves full 2-part. A selected terminal rhythm resolves
 * its prime's full valuation, even if the accepted branch is trivial. */
static support29 potential32(uint64_t E,uint64_t known,unsigned rhythm){
 support29 s={known,{0}};s.pow[0]=known&(0-known);
 E>>=__builtin_ctzll(E);
 #define S32(I,P) do{uint64_t f=1;if(rhythm==(P)){uint64_t k=known;while(k%(P)==0){k/=(P);f*=(P);}}else{while(E%(P)==0){E/=(P);f*=(P);}s.v*=f;}s.pow[I]=f;}while(0)
 S32(1,3);S32(2,5);S32(3,7);S32(4,11);S32(5,13);
 #undef S32
 return s;
}
/* Generic trace for short complement exponents; no leading-zero or unused final coordinate. */
static uint64_t compose32(uint64_t n,uint64_t t,uint64_t e){
 if(e==1)return t;uint64_t a=t,b=subm(red27(t,t,n,1),2,n);
 int i=62-__builtin_clzll(e);for(;i>=0;i--){if(i==0)return (e&1)?subm(red27(a,b,n,1),t,n):subm(red27(a,a,n,1),2,n);
 uint64_t c=subm(red27(a,b,n,1),t,n);if((e>>i)&1){b=subm(red27(b,b,n,1),2,n);a=c;}else{a=subm(red27(a,a,n,1),2,n);b=c;}}return a;
}
/* Use distinct prime factors for common exponent, not full powers. For a
 * single missing factor, the common state is already the witness. */
static uint64_t fill32(uint64_t u,uint64_t known,support29 s,int trace,unsigned x,mpz_t n,mpz_t a,mpz_t v,mpz_t base,uint64_t *calls,int *composite){
 uint64_t R=1;unsigned mask=0;for(unsigned i=0;i<6;i++)if(s.pow[i]>1&&known%s.pow[i]){R*=primes29[i];mask|=1u<<i;}if(!mask)return known;
 uint64_t E=trace?u+1:u-1,z=0;if(trace)z=trace27(u,2*x,E/R,1);else{mpz_set_ui(a,2);mpz_powm_ui(base,a,E/R,n);}(*calls)++;
 for(unsigned i=0;i<6;i++)if(mask&(1u<<i)){uint64_t e=R/primes29[i],w;if(trace){w=compose32(u,z,e);if(e!=1)(*calls)++;}else if(e==1)w=mpz_get_ui(base);else{mpz_powm_ui(v,base,e,n);w=mpz_get_ui(v);(*calls)++;}
 uint64_t g=ugcd(u,subm(w,trace?2:1,u));if(g==1)known*=s.pow[i]/ugcd(known,s.pow[i]);else if(g<u){*composite=1;return known;}}
 return known;
}
/* 0: resolved-factor pruning only, 1: radical witness reuse,
 * 2: radical + choose a direction that can prove by itself first. */
int sc32_batch(const ek25 *h,const uint64_t *ns,size_t len,int mode,unsigned char *out,uint64_t *counts){
 if(!h||!ns||!out||mode<0||mode>2)return 0;
 mpz_t n,a,k,v,base;mpz_inits(n,a,k,v,base,NULL);uint64_t c[13]={0};
 for(size_t i=0;i<len;i++){uint64_t u=ns[i];unsigned code=0;int pre=pre25(h,u,85,n,v,&code);if(pre>=0){out[i]=pre;c[0]++;continue;}
 unsigned x=(code>>1)&15,p=(code>>6)&7,t=code>>9;int sign=(code&32)?1:-1;uint64_t A=1,B=1;
 if(x&&sign<0&&(u&1023)==1023&&trace_bound28(u)){c[2]++;out[i]=chain27(u,2*x,u/2+1,sign,t,1)?1:0;if(out[i]==1)c[3]++;continue;}
 c[1]++;if(!power30(u,n,a,v,p,&A)){out[i]=0;continue;}
 if(A>1&&(wide)(A+1)*(A+1)>u){out[i]=1;c[4]++;continue;}
 c[2]++;if(!(x?trace30(u,2*x,u/2+1,sign,t,&B):directional(n,a,k,v,0,1))){out[i]=0;continue;}out[i]=2;
 if(A>1)c[5]++;if(B>1)c[6]++;int q=exclusion31(u,A,B,4,61,&c[7],&c[12]);if(q){out[i]=q>0?1:0;if(q>0)c[8]++;continue;}
 support29 sa=potential32(u-1,A,p),sb={1,{0}};if(x)sb=potential32(u+1,B,t);
 /* Potential support contains all attainable factors in the earlier witness set.
  * Never infer primality from it. Cap four also covers SC31's post-witness scans. */
 uint64_t scratch=0;int possible=exclusion31(u,sa.v,sb.v,4,61,&scratch,&scratch);if(possible<0){out[i]=0;continue;}if(!possible)continue;c[9]++;
 int composite=0,rev=0;
 if(mode==2&&x&&sb.v>B){uint64_t z=0;rev=exclusion31(u,A,sb.v,0,61,&z,&z)==1;}
 for(int j=0;j<2;j++){int tr=rev?!j:j;
 if(tr&&!x)continue;
 uint64_t known=tr?B:A;support29 s=tr?sb:sa;
 if(mode)known=fill32(u,known,s,tr,x,n,a,v,base,&c[10],&composite);else known=fill30(u,known,s,tr,x,n,a,v,base,&c[10]);
 if(composite){out[i]=0;break;}if(tr)B=known;else A=known;
 q=exclusion31(u,A,B,4,61,&c[7],&c[12]);if(q){out[i]=q>0?1:0;if(q>0)c[11]++;break;}
 }
 }
 mpz_clears(n,a,k,v,base,NULL);if(counts)for(unsigned j=0;j<13;j++)counts[j]=c[j];return 1;
}
#endif
