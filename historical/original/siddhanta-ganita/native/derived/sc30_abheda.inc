/* SC30: extract uniform prime-divisor order support from already evaluated
 * signed predecessor/rhythm states, then intersect without CRT inversion.
 * No extra exponentiation in modes 1/2. No external prime test in SC path. */
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
static uint64_t part30(uint64_t n,unsigned p){uint64_t f=1;while(n%p==0){f*=p;n/=p;}return f;}
/* Same power predicates as SC24, also return established support A|n-1. */
static int power30(uint64_t u,mpz_t n,mpz_t a,mpz_t v,unsigned rhythm,uint64_t *A){
 uint64_t e=u>>1;int sign=sign22(u);*A=1;mpz_set_ui(a,2);
 if(rhythm==3 && (e&1) && e%3==0){mpz_powm_ui(v,a,e/3,n);uint64_t z=mpz_get_ui(v);if(sign<0)*A=2;if(z==(sign>0?1:u-1))return 1;uint64_t zz=red27(z,z,u,1);int ok=sign>0?zz==u-1-z:(z>0&&zz==z-1);if(ok)*A*=part30(u-1,3);return ok;}
 if((u&7)!=1){mpz_powm_ui(v,a,e,n);int ok=mpz_cmp_ui(v,sign>0?1:u-1)==0;if(ok&&sign<0)*A=(u-1)&(0-(u-1));return ok;}
 unsigned s=__builtin_ctzll(e);mpz_powm_ui(v,a,e>>s,n);uint64_t z=mpz_get_ui(v);
 for(unsigned i=0;;i++){if(z==u-1){if(i==s)return 0;*A=UINT64_C(1)<<(i+1);return 1;}if(z==1)return 1;if(i==s)return 0;uint64_t w=red27(z,z,u,1);if(w==1)return 0;z=w;}
}
/* For accepted states with p>7 and norm discriminant a unit, traces
 * 2,-2,-1,1,0 and z²=3 force orders 1,2,3,6,4,12 respectively
 * for the powered norm-one element in every residue field. */
static int trace30(uint64_t n,unsigned t,uint64_t e,int sign,unsigned rhythm,uint64_t *B){
 unsigned s=__builtin_ctzll(e);uint64_t j=e>>s;*B=1;
 if(rhythm==3&&j%3==0){uint64_t z=trace27(n,t,j/3,1);for(unsigned i=0;;i++){
  unsigned left=s-i;int pos=z==2||z==n-1,neg=z==n-2||z==1;
  if(pos||neg){int ok=left?sign>0:(sign>0?pos:neg);if(ok){if(neg)*B=UINT64_C(1)<<(i+1);if(z==1||z==n-1)*B*=part30(n+1,3);}return ok;}
  if(!left)return 0;
  if(!z){int ok=left==1?sign<0:sign>0;if(ok)*B=UINT64_C(1)<<(i+2);return ok;}
  uint64_t zz=red27(z,z,n,1);if(zz==3){int ok=left==1?sign<0:sign>0;if(ok)*B=(UINT64_C(1)<<(i+2))*part30(n+1,3);return ok;}
  if(left==1)return 0;z=subm(zz,2,n);
 }}
 if(!s&&(rhythm==5||rhythm==7)&&j%rhythm==0){uint64_t z=trace27(n,t,j/rhythm,1);if(sign<0)*B=2;if(z==(sign>0?2:n-2))return 1;uint64_t zz=red27(z,z,n,1);int ok;if(rhythm==5)ok=zz==(sign>0?subm(1,z,n):add24(z,1,n));else{uint64_t zzz=red27(zz,z,n,1),a=sign>0?add24(zzz,zz,n):subm(zzz,zz,n);ok=subm(a,dbl22(z,n),n)==(sign>0?1:n-1);}if(ok)*B*=part30(n+1,rhythm);return ok;}
 uint64_t z=trace27(n,t,j,1);for(unsigned i=0;;i++){unsigned left=s-i;if(z==2||z==n-2){int ok=left?sign>0:z==(sign>0?2:n-2);if(ok&&z==n-2)*B=UINT64_C(1)<<(i+1);return ok;}if(!left)return 0;if(!z){int ok=left==1?sign<0:sign>0;if(ok)*B=UINT64_C(1)<<(i+2);return ok;}if(left==1)return 0;z=subm(red27(z,z,n,1),2,n);}
}
/* A|n-1,B|n+1 => n itself satisfies the minus CRT class. No inverse.
 * Include known oddness of prime divisors. If first positions both exceed
 * sqrt(n), proof is exact. Optional bounded scan of at most 4 positions. */
static int exclusion30(uint64_t n,uint64_t A,uint64_t B,int cap,uint64_t *checks){
 wide M=(wide)A*B;if(!(A&1)&&!(B&1))M/=2;if(M&1)M*=2;
 if(M>=n)return 1;uint64_t m=(uint64_t)M;
 /* Cheap gate: if more than cap positions in the plus class, stop. */
 wide upper=(wide)m*(cap+1)+1;if(upper<=UINT64_MAX && upper*upper<=n)return 0;
 uint64_t a=m+1,b=n%m;if(b<2)b+=m;
 for(int c=0;c<2;c++){uint64_t p=c?b:a; if(c&&b==a)continue;
  while((wide)p*p<=n){if(!cap)return 0;cap--;(*checks)++;if(n%p==0)return -1;if(p>UINT64_MAX-m)break;p+=m;}
 }return 1;
}
/* mode0 baseline SC28; 1 existing-state supports only; 2 plus <=4 checks;
 * 3 uses observed supports first then remaining smooth witness support,
 * reusing any fully established factors rather than recalculating them. */
static uint64_t fill30(uint64_t n,uint64_t known,support29 s,int trace,unsigned x,mpz_t nn,mpz_t a,mpz_t v,mpz_t base,uint64_t *calls){
 uint64_t missing=1;for(unsigned i=0;i<6;i++)if(s.pow[i]>1 && known%s.pow[i])missing*=s.pow[i];if(missing==1)return known;
 uint64_t E=trace?n+1:n-1,z=0;if(trace)z=trace27(n,2*x,E/missing,1);else{mpz_set_ui(a,2);mpz_powm_ui(base,a,E/missing,nn);}(*calls)++;
 for(unsigned i=0;i<6;i++)if(s.pow[i]>1&&known%s.pow[i]){uint64_t w;if(trace)w=compose29(n,z,missing/primes29[i]);else{mpz_powm_ui(v,base,missing/primes29[i],nn);w=mpz_get_ui(v);}(*calls)++;if(ugcd(n,subm(w,trace?2:1,n))==1){uint64_t g=ugcd(known,s.pow[i]);known*=s.pow[i]/g;}}
 return known;
}
int sc30_batch(const ek25 *h,const uint64_t *ns,size_t len,int mode,unsigned char *out,uint64_t *counts){
 if(!h||!ns||!out||mode<0||mode>3)return 0;if(!mode)return sc28_batch(h,ns,len,3,out,NULL);
 mpz_t n,a,k,v,base;mpz_inits(n,a,k,v,base,NULL);uint64_t c[12]={0};
 for(size_t i=0;i<len;i++){uint64_t u=ns[i];unsigned code=0;int pre=pre25(h,u,85,n,v,&code);if(pre>=0){out[i]=pre;c[0]++;continue;}
  unsigned x=(code>>1)&15,p=(code>>6)&7,t=code>>9;int sign=(code&32)?1:-1;uint64_t A=1,B=1;
  /* Retain SC28's trace-first exact exit. x<=8, D factors <=7, all pre-excluded. */
  if(x&&sign<0&&(u&1023)==1023&&trace_bound28(u)){c[2]++;out[i]=chain27(u,2*x,u/2+1,sign,t,1)?1:0;if(out[i]==1)c[3]++;continue;}
  c[1]++;if(!power30(u,n,a,v,p,&A)){out[i]=0;continue;}
  /* For an established A, every prime divisor is 1 mod A. */
  if(A>1&&(wide)(A+1)*(A+1)>u){out[i]=1;c[4]++;continue;}
  c[2]++;if(!(x?trace30(u,2*x,u/2+1,sign,t,&B):directional(n,a,k,v,0,1))){out[i]=0;continue;}out[i]=2;
  if(A>1)c[5]++;if(B>1)c[6]++;int q=exclusion30(u,A,B,mode==2?4:0,&c[7]);if(q){out[i]=q>0?1:0;if(q>0)c[8]++;continue;}
  if(mode!=3)continue;
  support29 sa=smooth29(u-1),sb={1,{0}};if(x)sb=smooth29(u+1);
  /* Maximum possible support gate, using inverse-free residue intersection. */
  if(exclusion30(u,sa.v,sb.v,0,&c[7])!=1)continue;c[9]++;
  A=fill30(u,A,sa,0,x,n,a,v,base,&c[10]);if((wide)(A+1)*(A+1)>u){out[i]=1;c[11]++;continue;}
  if(x)B=fill30(u,B,sb,1,x,n,a,v,base,&c[10]);if(exclusion30(u,A,B,0,&c[7])==1){out[i]=1;c[11]++;}
 }
 mpz_clears(n,a,k,v,base,NULL);if(counts)for(unsigned j=0;j<12;j++)counts[j]=c[j];return 1;
}
/* Audit interfaces: actual supported order, zero if rejected. Precondition
 * odd n>61 with gcd(n,2*3*5*7)=1, t from SC chart. */
uint64_t sc30_power_probe(uint64_t u,unsigned r){if(u<67||ugcd(u,210)!=1)return 0;mpz_t n,a,v;mpz_inits(n,a,v,NULL);mpz_set_ui(n,u);uint64_t A=1;int ok=power30(u,n,a,v,r,&A);mpz_clears(n,a,v,NULL);return ok?A:0;}
uint64_t sc30_trace_probe(uint64_t n,unsigned t,int sign,unsigned r){if(n<67||ugcd(n,210)!=1||t<4||t>16||(t&1)||(sign!=1&&sign!=-1))return 0;uint64_t B=1;return trace30(n,t,n/2+1,sign,r,&B)?B:0;}
int sc30_exclusion_probe(uint64_t n,uint64_t A,uint64_t B,int cap){if(n<3||!(n&1)||n==UINT64_MAX||!A||!B||(n-1)%A||(n+1)%B||cap<0||cap>4)return -2;uint64_t c=0;return exclusion30(n,A,B,cap,&c);}
#endif
