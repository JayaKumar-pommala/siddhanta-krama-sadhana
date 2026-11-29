/* SC24: synchronize existing power/trace indices using one residue chart.
 * Sevenfold trace terminal factorization, no additional external classifier.
 * LP64 / uint128, same statuses and baseline predicates. */
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
static inline uint64_t add24(uint64_t a,uint64_t b,uint64_t n){return a>=n-b?a-(n-b):a+b;}
static inline uint64_t mul24(uint64_t a,uint64_t b,uint64_t n){return (uint64_t)((wide)a*b%n);}
/* C_7(z)-2s=(z-2s)(z^3+s*z^2-2*z-s)^2, s=+/-1. */
static int terminal7_24(uint64_t n,uint64_t z,int s){if(z==(s>0?2:n-2))return 1;uint64_t zz=mul24(z,z,n),zzz=mul24(zz,z,n),two=dbl22(z,n);uint64_t a=s>0?add24(zzz,zz,n):subm(zzz,zz,n);return subm(a,two,n)==(s>0?1:n-1);}
/* e and e+1 share the same N mod 840; choose 3/5/7 terminal transforms
 * only when eligible. Original strong trace chain is retained elsewhere. */
static unsigned schedule24(unsigned r){unsigned p=0,t=0;/* r odd */
 if(r%3==1 && (r&3)==3)p=3;
 if(r%3==2)t=3;else if(r%5==4&&(r&3)==1)t=5;else if(r%7==6&&(r&3)==1)t=7;
 return p|(t<<3);}
static int trace24(uint64_t n,unsigned t,uint64_t e,int s,unsigned rhythm,int prefix){if(rhythm==7 && (e&1)&&e%7==0){uint64_t z=prefix?trace23((mc){n,0,0},t,e/7,0,1):trace64_ctx((mc){n,0,0},t,e/7,0);return terminal7_24(n,z,s);}if(rhythm==3||rhythm==5)return rhythm23(n,t,e,s,prefix,1);return prefix?chain23(n,t,e,s,0):direct_chain20(n,t,e,s);}
static int power24(uint64_t u,mpz_t n,mpz_t a,mpz_t k,mpz_t v,unsigned rhythm,int native){if(rhythm==3)return rhythm_power23(u,n,a,k,v);return native?power_chain23(u,1):gmp22(u,n,a,k,v,7);}
/* modes: 0 synchronized 3/5, 1 adds 7, 2 prefix, 4 native power,
 * 8 live reversal. No arithmetic state from a different modulus is reused. */
int sc24_batch(const gati *g,const uint64_t *ns,size_t len,int mode,unsigned char *out){if(!g||!ns||!out||mode<0||mode>15)return 0;unsigned char sched[840];for(unsigned r=1;r<840;r+=2)sched[r]=schedule24(r);mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);unsigned pos=0,pp=0,both=0,rev=0;
 for(size_t i=0;i<len;i++){uint64_t u=ns[i];int pre=pre21(g,u,1,n,v);if(pre>=0){out[i]=pre;continue;}unsigned r=u%840UL,x=g->m->dir[r],p=sched[r]&7,t=sched[r]>>3;if(t==7&&!(mode&1))t=0;
 /* Schedule 0 must still enforce SC23's eligible trace rhythm if r has no table direction: fallback is exactly SC23 fallback. */
 #define P24 power24(u,n,a,k,v,p,!!(mode&4))
 #define T24 (x?trace24(u,2*x,u/2+1,g->m->sign[r],t,!!(mode&2)):directional(n,a,k,v,0,1))
 if((mode&8)&&pos<32){int z=P24,w=z&&T24;pp+=z;both+=w;out[i]=w?2:0;if(++pos==32)rev=pp>=28&&both<=8;}
 else{out[i]=(rev?(T24&&P24):(P24&&T24))?2:0;if((mode&8)&&++pos==256)pos=pp=both=rev=0;}
 #undef P24
 #undef T24
 }mpz_clears(n,a,k,v,NULL);return 1;}
int sc24_trace_probe(uint64_t n,unsigned t,uint64_t e,int s){if(n<=t||!(n&1)||!e||(s!=1&&s!=-1))return -1;return trace24(n,t,e,s,7,0);}
int sc24_schedule_probe(unsigned r){return r<840&&(r&1)?(int)schedule24(r):-1;}
#endif
