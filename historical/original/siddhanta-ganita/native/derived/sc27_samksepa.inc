/* SC27: shorten existing SC25 paths; no new classification predicates.
 * Mode bits: 1 exact word divide; 2 longest safe leading trace state;
 * 4 native leading power (same signed predecessor and triple checks).
 * Exact bitmap and fused baseline are unchanged in all modes. */
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
#include "sc27_prefix.inc"
/* a,b<n => high word of a*b<n. x86 unsigned divq quotient fits.
 * Portable fallback uses the same exact remainder. */
static inline uint64_t red27(uint64_t a,uint64_t b,uint64_t n,int direct){
 wide p=(wide)a*b;
#if defined(__x86_64__) && (defined(__GNUC__) || defined(__clang__))
 if(direct){uint64_t q,r;__asm__("divq %[n]" : "=&a"(q),"=&d"(r) : "0"((uint64_t)p),"1"((uint64_t)(p>>64)),[n]"r"(n) : "cc");return r;}
#else
 (void)direct;
#endif
 return (uint64_t)(p%n);
}
/* Prefix is computed once as an integer, not cached across moduli.
 * The final bit needs only one coordinate, so return a single reduction. */
static uint64_t trace27(uint64_t n,unsigned t,uint64_t e,int mode){
 unsigned row=t/2-2,bits=64-__builtin_clzll(e),depth=(mode&2)?depth27[row]:4;
 unsigned k=bits<depth?bits:depth;int i=(int)(bits-k);unsigned j=(unsigned)(e>>i);
 uint64_t a=prefix27[row][j],b=prefix27[row][j+1];if(a>=n)a%=n;if(b>=n)b%=n;
 while(i--){if(!i)return (e&1)?subm(red27(a,b,n,mode&1),t,n):subm(red27(a,a,n,mode&1),2,n);
  uint64_t c=subm(red27(a,b,n,mode&1),t,n);if((e>>i)&1){b=subm(red27(b,b,n,mode&1),2,n);a=c;}else{a=subm(red27(a,a,n,mode&1),2,n);b=c;}}
 return a;
}
/* Same SC23/24 terminal predicates, with exact direct-reduction ladder. */
static int chain27(uint64_t n,unsigned t,uint64_t e,int sign,unsigned rhythm,int mode){
 unsigned s=__builtin_ctzll(e);uint64_t j=e>>s;
 if(rhythm==3&&j%3==0){uint64_t z=trace27(n,t,j/3,mode);for(unsigned left=s;;left--){int pos=z==2||z==n-1,neg=z==n-2||z==1;if(!left)return sign>0?pos:neg;if(pos||neg)return sign>0;if(!z)return left==1?sign<0:sign>0;uint64_t zz=red27(z,z,n,mode&1);if(zz==3)return left==1?sign<0:sign>0;if(left==1)return 0;z=subm(zz,2,n);}}
 if(!s&&(rhythm==5||rhythm==7)&&j%rhythm==0){uint64_t z=trace27(n,t,j/rhythm,mode);if(z==(sign>0?2:n-2))return 1;uint64_t zz=red27(z,z,n,mode&1);if(rhythm==5)return zz==(sign>0?subm(1,z,n):add24(z,1,n));uint64_t zzz=red27(zz,z,n,mode&1),a=sign>0?add24(zzz,zz,n):subm(zzz,zz,n);return subm(a,dbl22(z,n),n)==(sign>0?1:n-1);}
 uint64_t z=trace27(n,t,j,mode);for(unsigned left=s;;left--){if(!left)return z==(sign>0?2:n-2);if(z==2||z==n-2)return sign>0;if(!z)return left==1?sign<0:sign>0;if(left==1)return 0;z=subm(red27(z,z,n,mode&1),2,n);}
}
/* Base 2 leading prefix <=63 fits in one word. Remaining multiplications
 * by 2 are exact modular doublings. Preserve SC24's signed/triple conditions. */
static uint64_t pow27(uint64_t n,uint64_t e,int mode){unsigned bits=64-__builtin_clzll(e),k=bits<6?bits:6;int i=bits-k;uint64_t z=UINT64_C(1)<<(e>>i);if(z>=n)z%=n;while(i--){z=red27(z,z,n,mode&1);if((e>>i)&1)z=dbl22(z,n);}return z;}
static int power27(uint64_t n,unsigned rhythm,int mode){uint64_t e=n>>1;int sign=sign22(n);if(rhythm==3&&(e&1)&&e%3==0){uint64_t z=pow27(n,e/3,mode);if(z==(sign>0?1:n-1))return 1;uint64_t zz=red27(z,z,n,mode&1);return sign>0?zz==n-1-z:(z>0&&zz==z-1);}
 unsigned s=__builtin_ctzll(e);uint64_t z=pow27(n,e>>s,mode);for(unsigned left=s;;left--){if(!left)return z==(sign>0?1:n-1);if(z==1||z==n-1)return sign>0;uint64_t w=red27(z,z,n,mode&1);if(w==1)return 0;z=w;}}
int sc27_batch(const ek25 *h,const uint64_t *ns,size_t len,int mode,unsigned char *out){if(!h||!ns||!out||mode<0||mode>7)return 0;if(!mode)return sc25_batch(h,ns,len,85,out);mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);for(size_t i=0;i<len;i++){uint64_t u=ns[i];unsigned code=0;int pre=pre25(h,u,85,n,v,&code);if(pre>=0){out[i]=pre;continue;}unsigned x=(code>>1)&15,p=(code>>6)&7,t=code>>9;int sign=(code&32)?1:-1;
 int pass=(mode&4)?power27(u,p,mode):power24(u,n,a,k,v,p,0);out[i]=pass&&(x?chain27(u,2*x,u/2+1,sign,t,mode):directional(n,a,k,v,0,1))?2:0;
 }mpz_clears(n,a,k,v,NULL);return 1;}
uint64_t sc27_trace_probe(uint64_t n,unsigned t,uint64_t e,int mode){if(n<=t||!(n&1)||t<4||t>16||(t&1)||!e||mode<0||mode>7)return UINT64_MAX;return trace27(n,t,e,mode);}
uint64_t sc27_product_probe(uint64_t a,uint64_t b,uint64_t n){if(n<2||a>=n||b>=n)return UINT64_MAX;return red27(a,b,n,1);}
int sc27_power_probe(uint64_t n,unsigned r,int mode){if(n<3||!(n&1)||mode<0||mode>7)return -1;return power27(n,r,mode);}
#endif
