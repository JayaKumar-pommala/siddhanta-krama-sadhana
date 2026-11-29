/* SC29: smooth order intersections from existing power/trace endpoints.
 * No external classifier or recursive certificates. The prime divisors of
 * a passing modulus satisfy p=1 mod A and p=+/-1 mod B. */
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
static const unsigned primes29[]={2,3,5,7,11,13};
typedef struct {uint64_t v,pow[6];} support29;
static support29 smooth29(uint64_t n){support29 a={1,{0}};unsigned k=__builtin_ctzll(n);a.v=a.pow[0]=UINT64_C(1)<<k;n>>=k;
 #define S29(I,P) do{uint64_t f=1;while(n%(P)==0){n/=(P);f*=(P);}a.pow[I]=f;a.v*=f;}while(0)
 S29(1,3);S29(2,5);S29(3,7);S29(4,11);S29(5,13);
 #undef S29
 return a;}
/* Does either residue class have an integer in [2,L]? For +/- signs,
 * plus: 1 mod lcm; minus: p=1+A*k, A*k=-2 mod B. */
static int excludes29(uint64_t A,uint64_t B,uint64_t L,mpz_t a,mpz_t b,mpz_t c){
 uint64_t g=ugcd(A,B);wide m=(wide)A*(B/g);if(m+1<=L)return 0;
 if(2%g)return 1;
 uint64_t bb=B/g;if(bb==1)return 1; /* minus coincides with plus */
 mpz_set_ui(a,A/g);mpz_set_ui(b,bb);if(!mpz_invert(c,a,b))return 0;
 uint64_t inv=mpz_get_ui(c),k=(uint64_t)(((wide)inv*(2/g))%bb);k=k?bb-k:0;
 if(!k)return 1;return (wide)A*k+1>L;
}
static uint64_t root29(uint64_t n){uint64_t l=0,r=UINT64_C(1)<<32;while(r-l>1){uint64_t m=l+(r-l)/2;if((wide)m*m<=n)l=m;else r=m;}return l;}
static uint64_t power_support29(uint64_t u,support29 s,mpz_t n,mpz_t a,mpz_t v,uint64_t *calls){
 uint64_t A=1;mpz_set_ui(a,2);for(unsigned i=0;i<6;i++)if(s.pow[i]>1){mpz_powm_ui(v,a,(u-1)/primes29[i],n);(*calls)++;if(ugcd(u,subm(mpz_get_ui(v),1,u))==1)A*=s.pow[i];}return A;}
static uint64_t trace_support29(uint64_t u,unsigned x,support29 s,uint64_t *calls){
 uint64_t B=1;for(unsigned i=0;i<6;i++)if(s.pow[i]>1){uint64_t z=trace27(u,2*x,(u+1)/primes29[i],1);(*calls)++;if(ugcd(u,subm(z,2,u))==1)B*=s.pow[i];}return B;}
/* Composition V_(ab)(t)=V_b(V_a(t)), valid over any modulus.
 * Generalized trace parameter (not restricted to the small chart directions). */
static uint64_t compose29(uint64_t n,uint64_t t,uint64_t e){
 uint64_t a=2,b=t;int i=63-__builtin_clzll(e);
 for(;i>=0;i--){uint64_t c=subm(red27(a,b,n,1),t,n);if((e>>i)&1){a=c;b=subm(red27(b,b,n,1),2,n);}else{a=subm(red27(a,a,n,1),2,n);b=c;}}
 return a;
}
static uint64_t power_shared29(uint64_t u,support29 s,mpz_t n,mpz_t a,mpz_t v,mpz_t base,uint64_t *calls){
 uint64_t A=1;int negative=sign22(u)<0;if(s.pow[0]>1&&negative)A=s.pow[0];
 if(s.v==A)return A;
 mpz_set_ui(a,2);mpz_powm_ui(base,a,(u-1)/s.v,n);(*calls)++;
 for(unsigned i=0;i<6;i++)if(s.pow[i]>1&&!(i==0&&negative)){mpz_powm_ui(v,base,s.v/primes29[i],n);(*calls)++;if(ugcd(u,subm(mpz_get_ui(v),1,u))==1)A*=s.pow[i];}
 return A;
}
static uint64_t trace_shared29(uint64_t u,unsigned x,int sign,support29 s,uint64_t *calls){
 uint64_t B=1;if(s.pow[0]>1&&sign<0)B=s.pow[0];if(s.v==B)return B;
 uint64_t z=trace27(u,2*x,(u+1)/s.v,1);(*calls)++;
 for(unsigned i=0;i<6;i++)if(s.pow[i]>1&&!(i==0&&sign<0)){uint64_t w=compose29(u,z,s.v/primes29[i]);(*calls)++;if(ugcd(u,subm(w,2,u))==1)B*=s.pow[i];}return B;
}
/* mode0 baseline SC28; mode1 single-direction and joint smooth bounds;
 * mode2 post-screen intersection (no smooth early power exits). */
int sc29_batch(const ek25 *h,const uint64_t *ns,size_t len,int mode,unsigned char *out,uint64_t *counts){
 if(!h||!ns||!out||mode<0||mode>3)return 0;if(!mode)return sc28_batch(h,ns,len,3,out,NULL);
 mpz_t n,a,k,v,ca,cb,cc,base;mpz_inits(n,a,k,v,ca,cb,cc,base,NULL);uint64_t c[10]={0};
 for(size_t i=0;i<len;i++){
 uint64_t u=ns[i];unsigned code=0;int pre=pre25(h,u,85,n,v,&code);if(pre>=0){out[i]=pre;c[0]++;continue;}
 unsigned x=(code>>1)&15,p=(code>>6)&7,t=code>>9;int sign=(code&32)?1:-1;
 #define T29 (x?chain27(u,2*x,u/2+1,sign,t,1):directional(n,a,k,v,0,1))
 if(x&&sign<0&&(u&1023)==1023&&trace_bound28(u)){c[2]++;out[i]=T29?1:0;if(out[i]==1)c[3]++;continue;}
 int pass;if((u&1023)==1&&!p&&power_bound28(u)){c[1]++;pass=power_order28(u,n,a,v);if(pass==1){out[i]=1;c[3]++;continue;}}
 else{c[1]++;pass=power24(u,n,a,k,v,p,0)?2:0;}if(!pass){out[i]=0;continue;}
 /* u+1 cannot overflow here: UINT64_MAX is divisible by 3 and pre-excluded. */
 support29 sa=smooth29(u-1),sb={1,{0}};if(x&&ugcd(u,(uint64_t)x*x-1)==1)sb=smooth29(u+1);
 uint64_t A=1,B=1,L=0;int eligible=0,haveA=0;
 /* lcm <= product, so cheap gate avoids most CRTs and roots. */
 wide product=(wide)sa.v*sb.v;if(product>=UINT64_C(1)<<32 || product*product>=u){L=root29(u);eligible=excludes29(sa.v,sb.v,L,ca,cb,cc);}
 if(eligible){c[4]++;if(mode!=2&&sa.v>=L){A=mode==3?power_shared29(u,sa,n,a,v,base,&c[5]):power_support29(u,sa,n,a,v,&c[5]);haveA=1;if(excludes29(A,1,L,ca,cb,cc)){out[i]=1;c[6]++;continue;}}}
 c[2]++;if(!T29){out[i]=0;continue;}out[i]=2;
 if(!eligible)continue;
 if(!haveA)A=mode==3?power_shared29(u,sa,n,a,v,base,&c[5]):power_support29(u,sa,n,a,v,&c[5]);
 if(excludes29(A,1,L,ca,cb,cc)){out[i]=1;c[6]++;continue;}
 if(!x||sb.v==1)continue;
 B=mode==3?trace_shared29(u,x,sign,sb,&c[7]):trace_support29(u,x,sb,&c[7]);
 if(excludes29(1,B,L,ca,cb,cc)){out[i]=1;c[8]++;continue;}
 if(excludes29(A,B,L,ca,cb,cc)){out[i]=1;c[9]++;}
 #undef T29
 }
 mpz_clears(n,a,k,v,ca,cb,cc,base,NULL);if(counts)for(unsigned i=0;i<10;i++)counts[i]=c[i];return 1;
}
uint64_t sc29_compose_probe(uint64_t n,uint64_t t,uint64_t e){if(n<3||t>=n||!e)return UINT64_MAX;return compose29(n,t,e);}
int sc29_crt_probe(uint64_t A,uint64_t B,uint64_t L){if(!A||!B)return -1;mpz_t a,b,c;mpz_inits(a,b,c,NULL);int x=excludes29(A,B,L,a,b,c);mpz_clears(a,b,c,NULL);return x;}
#endif
