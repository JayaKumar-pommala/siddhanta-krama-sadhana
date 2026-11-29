/* SC28: direct order bounds from existing predecessor states.
 * Mode 0 unchanged SC27 direct; 1 power-only audit; 2 trace-only audit;
 * 3 exact order shortcut + full SC27 fallback. Audit modes weaken screening.
 * No recursive certificate or external primality classifier. */
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
/* When 2^(i+1)>sqrt(n), the state -1 at index odd*2^i forces
 * every prime factor p to satisfy 2^(i+1)|(p-1). */
static int power_order28(uint64_t u,mpz_t n,mpz_t a,mpz_t v){
 uint64_t e=u>>1;unsigned s=__builtin_ctzll(e);int sign=sign22(u);
 mpz_set_ui(a,2);mpz_powm_ui(v,a,e>>s,n);uint64_t z=mpz_get_ui(v);
 for(unsigned i=0;;i++){
  if(z==u-1){if((i==s)!=(sign<0))return 0;wide b=(wide)1<<(i+1);return b*b>u?1:2;}
  if(z==1)return sign>0?2:0;
  if(i==s)return 0;
  uint64_t next=red27(z,z,u,1);if(next==1)return 0;z=next;
 }
}
/* For a negative trace endpoint at e=(n+1)/2, even e, the order of
 * x+sqrt(x²-1) mod every p|n has 2-part 2^(v2(e)+1). It divides p±1.
 * If (2^(v2(e)+1)-1)^2>n, n cannot have a small prime divisor. */
static int trace_bound28(uint64_t u){uint64_t e=u/2+1;unsigned s=__builtin_ctzll(e);if(!s)return 0;wide b=((wide)1<<(s+1))-1;return b*b>u;}
static int power_bound28(uint64_t u){uint64_t e=u>>1;unsigned s=__builtin_ctzll(e);if(!s)return 0;wide b=(wide)1<<(s+1);return b*b>u;}
/* Joint norm/trace chart for two precisely eligible residue positions.
 * For x=2, n=5 mod 24, beta=1+sqrt(3), j=(n+1)/6.
 * beta^j=a+b sqrt(3), w=a^2-3b^2=(-2)^j.
 * Power iff w^3=2; trace iff a^2=0 or a^2+9b^2=0.
 * For x=3, n=5 mod 8, rhythm=0, beta=2+sqrt(2), j=(n+1)/2.
 * Norm=2^j; power iff norm=-2; trace iff a^2=0.
 * The two-product square uses (a+b)(a+d*b)-(d+1)*ab.
 * All congruences hold for odd composite moduli too, since norm is a unit. */
static inline uint64_t scale28(uint64_t z,unsigned d,uint64_t n){uint64_t zz=dbl22(z,n);return d==2?zz:add24(zz,z,n);}
static void pair28(uint64_t n,uint64_t j,unsigned d,uint64_t *A,uint64_t *B){
 uint64_t a=d==3?1:2,b=1;
 for(int i=62-__builtin_clzll(j);i>=0;i--){
  uint64_t ab=red27(a,b,n,1),v=red27(add24(a,b,n),add24(a,scale28(b,d,n),n),n,1);
  a=subm(v,d==3?dbl22(dbl22(ab,n),n):scale28(ab,3,n),n);b=dbl22(ab,n);
  if((j>>i)&1){uint64_t old=a;if(d==3){a=add24(a,scale28(b,3,n),n);b=add24(old,b,n);}else{a=dbl22(add24(a,b,n),n);b=add24(old,dbl22(b,n),n);}}
 }
 *A=red27(a,a,n,1);*B=red27(b,b,n,1);
}
static int joint28(uint64_t n,unsigned x,unsigned rhythm){
 uint64_t A,B,e=n/2+1;
 if(x==2 && n%24==5 && rhythm==3){pair28(n,e/3,3,&A,&B);uint64_t three=scale28(B,3,n);if(A&&add24(A,scale28(three,3,n),n))return 0;uint64_t w=subm(A,three,n);return red27(red27(w,w,n,1),w,n,1)==2;}
 if(x==3 && (n&7)==5 && !rhythm){pair28(n,e,2,&A,&B);return !A&&B==1;}
 return -1;
}
int sc28_batch(const ek25 *h,const uint64_t *ns,size_t len,int mode,unsigned char *out,uint64_t *counts){
 if(!h||!ns||!out||mode<0||mode>5)return 0;
 if(!mode)return sc27_batch(h,ns,len,1,out);
 mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);uint64_t pc=0,tc=0,pe=0,te=0,precount=0,jc=0;
 for(size_t i=0;i<len;i++){
  uint64_t u=ns[i];unsigned code=0;int pre=pre25(h,u,85,n,v,&code);if(pre>=0){out[i]=pre;precount++;continue;}
  unsigned x=(code>>1)&15,p=(code>>6)&7,t=code>>9;int sign=(code&32)?1:-1;
  #define T28 (x?chain27(u,2*x,u/2+1,sign,t,1):directional(n,a,k,v,0,1))
  #define P28 power24(u,n,a,k,v,p,0)
  if(mode==2){tc++;out[i]=T28?2:0;continue;}
  if((mode==3||mode==5) && x && sign<0 && (u&1023)==1023 && trace_bound28(u)){tc++;out[i]=T28?1:0;if(out[i]==1)te++;continue;}
  if(mode>=4){int joint=joint28(u,x,t);if(joint>=0){jc++;out[i]=joint?2:0;continue;}}
  int pass;
  if((mode==3||mode==5) && (u&1023)==1 && !p && power_bound28(u)){pc++;pass=power_order28(u,n,a,v);if(pass==1){out[i]=1;pe++;continue;}}
  else{pc++;pass=P28?2:0;}
  if(!pass){out[i]=0;continue;}
  if(mode==1){out[i]=2;continue;}
  tc++;out[i]=T28?2:0;
  #undef T28
  #undef P28
 }
 mpz_clears(n,a,k,v,NULL);if(counts){counts[0]=precount;counts[1]=pc;counts[2]=tc;counts[3]=pe;counts[4]=te;counts[5]=jc;}return 1;
}
#endif
