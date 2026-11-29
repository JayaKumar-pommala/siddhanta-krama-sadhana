/* SC31: complementary-factor symmetry, based on verified SC30 supports.
 * No extra exponentiation in modes 0/1. Odd n, A|n-1, B|n+1.
 * Every prime factor is 1 or n mod M=lcm(A,B,2). Since n^2=1 mod M,
 * every divisor has one of these classes. For r!=1, complementary factors
 * must occupy opposite classes. Scan the smaller complete factor interval. */
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
static int exclusion31(uint64_t n,uint64_t A,uint64_t B,unsigned cap,unsigned floor,uint64_t *checks,uint64_t *pairproof){
 wide M=(wide)A*B;if(!(A&1)&&!(B&1))M/=2;if(M&1)M*=2;
 if(M>=n){(*pairproof)++;return 1;}uint64_t m=(uint64_t)M;
 /* Conservative fast gate: each class has at least cap+1 positions between
  * floor and sqrt(n), so neither interval can be exhausted with this cap. */
 wide gate=(wide)m*(cap+1)+floor;
 if(gate<=UINT32_MAX&&gate*gate<=n)return 0;
 uint64_t r=n%m; /* r is a unit and an involution, so r cannot be 0. */
 wide a=1,b=r;
 if(a<=floor)a+=((floor-a)/m+1)*M;
 if(b<=floor)b+=((floor-b)/m+1)*M;
 if(a>n||b>n||a*b>n){(*pairproof)++;return 1;}
 uint64_t lo=(uint64_t)a,hi=n/(uint64_t)b;
 if(r==1){ /* equal classes: only smaller factor need be checked */
  uint64_t p=lo;while((wide)p*p<=n){if(!cap)return 0;cap--;(*checks)++;if(n%p==0)return -1;if(p>UINT64_MAX-m)break;p+=m;}return 1;
 }
 uint64_t lo2=(uint64_t)b,hi2=n/(uint64_t)a;
 uint64_t c1=(hi-lo)/m+1,c2=(hi2-lo2)/m+1;
 if(c2<c1){lo=lo2;hi=hi2;c1=c2;}
 if(c1>cap){
  /* Combine with the older square-root chart. If neither complete interval
   * fits the budget, keep the candidate. No speculative factor checks. */
  if(!cap)return 0;
  uint64_t first[2]={(uint64_t)a,(uint64_t)b};unsigned need=0;
  for(unsigned c=0;c<2;c++)for(uint64_t p=first[c];(wide)p*p<=n;){if(++need>cap)return 0;if(p>UINT64_MAX-m)break;p+=m;}
  for(unsigned c=0;c<2;c++)for(uint64_t p=first[c];(wide)p*p<=n;){(*checks)++;if(n%p==0)return -1;if(p>UINT64_MAX-m)break;p+=m;}
  return 1;
 }
 for(uint64_t p=lo;;){(*checks)++;if(n%p==0)return -1;if(hi-p<m)break;p+=m;}
 return 1;
}
int sc31_exclusion_probe(uint64_t n,uint64_t A,uint64_t B,int cap,unsigned floor){if(n<3||!(n&1)||n==UINT64_MAX||!A||!B||(n-1)%A||(n+1)%B||cap<0||cap>64||floor<2||floor>61)return -2;uint64_t c=0,d=0;return exclusion31(n,A,B,cap,floor,&c,&d);}
int sc31_batch(const ek25 *h,const uint64_t *ns,size_t len,int mode,unsigned char *out,uint64_t *counts){
 if(!h||!ns||!out||mode<0||mode>2)return 0;
 mpz_t n,a,k,v,base;mpz_inits(n,a,k,v,base,NULL);uint64_t c[13]={0};
 for(size_t i=0;i<len;i++){uint64_t u=ns[i];unsigned code=0;int pre=pre25(h,u,85,n,v,&code);if(pre>=0){out[i]=pre;c[0]++;continue;}
  unsigned x=(code>>1)&15,p=(code>>6)&7,t=code>>9;int sign=(code&32)?1:-1;uint64_t A=1,B=1;
  /* Retain SC28's trace-first exact exit. x<=8, D factors <=7, all pre-excluded. */
  if(x&&sign<0&&(u&1023)==1023&&trace_bound28(u)){c[2]++;out[i]=chain27(u,2*x,u/2+1,sign,t,1)?1:0;if(out[i]==1)c[3]++;continue;}
  c[1]++;if(!power30(u,n,a,v,p,&A)){out[i]=0;continue;}
  /* For an established A, every prime divisor is 1 mod A. */
  if(A>1&&(wide)(A+1)*(A+1)>u){out[i]=1;c[4]++;continue;}
  c[2]++;if(!(x?trace30(u,2*x,u/2+1,sign,t,&B):directional(n,a,k,v,0,1))){out[i]=0;continue;}out[i]=2;
  if(A>1)c[5]++;if(B>1)c[6]++;int q=exclusion31(u,A,B,mode?4:0,61,&c[7],&c[12]);if(q){out[i]=q>0?1:0;if(q>0)c[8]++;continue;}
  if(mode!=2)continue;
  support29 sa=smooth29(u-1),sb={1,{0}};if(x)sb=smooth29(u+1);
  /* Maximum possible support gate, using inverse-free residue intersection. */
  uint64_t scratch=0;if(exclusion31(u,sa.v,sb.v,0,61,&scratch,&scratch)!=1)continue;c[9]++;
  A=fill30(u,A,sa,0,x,n,a,v,base,&c[10]);if((wide)(A+1)*(A+1)>u){out[i]=1;c[11]++;continue;}
  if(x)B=fill30(u,B,sb,1,x,n,a,v,base,&c[10]);q=exclusion31(u,A,B,4,61,&c[7],&c[12]);if(q){out[i]=q>0?1:0;if(q>0)c[11]++;}
 }
 mpz_clears(n,a,k,v,base,NULL);if(counts)for(unsigned j=0;j<13;j++)counts[j]=c[j];return 1;
}
#endif
