/* SC22: previous/current/next states of the existing ordinary power and trace
 * directions. Half-power sign and predecessor checks are necessary conditions
 * for primes, not an exact primality theorem. No external classifier called. */
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
static int sign22(uint64_t n){return ((n&7)==1||(n&7)==7)?1:-1;}
static uint64_t dbl22(uint64_t v,uint64_t n){return v>=n-v?v-(n-v):v+v;}
/* Start from the already-known leading bit, reuse the Montgomery chart. */
static uint64_t pow22(mc m,uint64_t e){uint64_t v=dbl22(m.r,m.n);for(int i=62-__builtin_clzll(e);i>=0;i--){v=mm(m,v,v);if((e>>i)&1)v=dbl22(v,m.n);}return v;}
static int native22(mc m,int mode){uint64_t e=m.n>>1;int sign=sign22(m.n);uint64_t neg=m.n-m.r;
 if(mode==3)return pow22(m,e)==(sign>0?m.r:neg);
 if(mode==5)return pow22(m,m.n-1)==m.r;
 unsigned s=__builtin_ctzll(e);uint64_t v=pow22(m,e>>s);
 for(unsigned left=s;;left--){if(!left)return v==(sign>0?m.r:neg);if(v==m.r||v==neg)return sign>0;uint64_t w=mm(m,v,v);if(w==m.r)return 0;v=w;}
}
static int gmp22(uint64_t u,mpz_t n,mpz_t a,mpz_t k,mpz_t v,int mode){if(mode==0)return power21(u,n,a,k,v,0);if(mode==6)return power21(u,n,a,k,v,1);uint64_t e=u>>1;int sign=sign22(u);mpz_set_ui(a,2);
 if(mode==1||(mode==7&&(u&7)!=1)){mpz_powm_ui(v,a,e,n);return mpz_cmp_ui(v,sign>0?1:u-1)==0;}
 unsigned s=__builtin_ctzll(e);mpz_powm_ui(v,a,e>>s,n);if(mode==7){uint64_t z=mpz_get_ui(v);for(unsigned left=s;;left--){if(!left)return z==1;if(z==1||z==u-1)return 1;uint64_t w=(uint64_t)((wide)z*z%u);if(w==1)return 0;z=w;}}for(unsigned left=s;;left--){uint64_t z=mpz_get_ui(v);if(!left)return z==(sign>0?1:u-1);if(z==1||z==u-1)return sign>0;mpz_mul(v,v,v);mpz_mod(v,v,n);if(mpz_cmp_ui(v,1)==0)return 0;}
}
static int trace22(const gati *g,uint64_t u,mpz_t n,mpz_t a,mpz_t k,mpz_t v,int shared,mc m){if(!shared)return direction20(g->m,u,n,a,k,v,1,0);unsigned r=u%840UL,x=g->m->dir[r];if(x)return chain64(m,2*x,u/2+1,g->m->sign[r]);return fused_directional(n,a,m);}
/* modes 0..6 power choice; bit 3 mont trace; bit 4 trace first; bit 5 live.
 * Both original conditions retained; half variants strengthen power condition. */
int sc22_batch(const gati *g,const uint64_t *ns,size_t len,int mode,unsigned char *out){if(!g||!ns||!out||mode<0||mode>=128)return 0;
 int ptype=mode&7,adaptive_chain=(mode>>6)&1,shared=(mode>>3)&1,order=(mode>>4)&1,live=(mode>>5)&1;mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);unsigned pos=0,pp=0,both=0,rev=0;
 for(size_t i=0;i<len;i++){uint64_t u=ns[i];int pre=pre21(g,u,1,n,v);if(pre>=0){out[i]=pre;continue;}int effective=adaptive_chain?(rev?7:6):ptype;int native=effective>=3&&effective<=5;mc m=(native||shared)?mont_init(u):(mc){u,0,0};
 #define P22 (native?native22(m,effective):gmp22(u,n,a,k,v,effective))
 #define T22 trace22(g,u,n,a,k,v,shared,m)
 if(live&&pos<32){int p=P22,t=p&&T22;pp+=p;both+=t;out[i]=t?2:0;if(++pos==32)rev=pp>=28&&both<=8;}
 else{out[i]=((live?(adaptive_chain?0:(int)rev):order)?(T22&&P22):(P22&&T22))?2:0;if(live&&++pos==256)pos=pp=both=rev=0;}
 #undef P22
 #undef T22
 }mpz_clears(n,a,k,v,NULL);return 1;
}
/* Compare individual power predicates, outside timed determination. */
int sc22_power_probe(uint64_t u,int mode){if(u<3||!(u&1)||mode<0||mode>7)return -1;if(mode>=3&&mode<=5)return native22(mont_init(u),mode);mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);mpz_set_ui(n,u);int z=gmp22(u,n,a,k,v,mode);mpz_clears(n,a,k,v,NULL);return z;}
#endif
