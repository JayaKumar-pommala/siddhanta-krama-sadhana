/* SC23: precomputed leading-index states of existing power and trace
 * recurrences. Same SC22 predicates, no new primality algorithm. */
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
static const uint64_t prefix23[8][17]={
 {2ULL,2ULL,2ULL,2ULL,2ULL,2ULL,2ULL,2ULL,2ULL,2ULL,2ULL,2ULL,2ULL,2ULL,2ULL,2ULL,2ULL},
 {2ULL,4ULL,14ULL,52ULL,194ULL,724ULL,2702ULL,10084ULL,37634ULL,140452ULL,524174ULL,1956244ULL,7300802ULL,27246964ULL,101687054ULL,379501252ULL,1416317954ULL},
 {2ULL,6ULL,34ULL,198ULL,1154ULL,6726ULL,39202ULL,228486ULL,1331714ULL,7761798ULL,45239074ULL,263672646ULL,1536796802ULL,8957108166ULL,52205852194ULL,304278004998ULL,1773462177794ULL},
 {2ULL,8ULL,62ULL,488ULL,3842ULL,30248ULL,238142ULL,1874888ULL,14760962ULL,116212808ULL,914941502ULL,7203319208ULL,56711612162ULL,446489578088ULL,3515205012542ULL,27675150522248ULL,217885999165442ULL},
 {2ULL,10ULL,98ULL,970ULL,9602ULL,95050ULL,940898ULL,9313930ULL,92198402ULL,912670090ULL,9034502498ULL,89432354890ULL,885289046402ULL,8763458109130ULL,86749292044898ULL,858729462339850ULL,8500545331353602ULL},
 {2ULL,12ULL,142ULL,1692ULL,20162ULL,240252ULL,2862862ULL,34114092ULL,406506242ULL,4843960812ULL,57721023502ULL,687808321212ULL,8195978831042ULL,97663937651292ULL,1163771272984462ULL,13867591338162252ULL,165247324784962562ULL},
 {2ULL,14ULL,194ULL,2702ULL,37634ULL,524174ULL,7300802ULL,101687054ULL,1416317954ULL,19726764302ULL,274758382274ULL,3826890587534ULL,53301709843202ULL,742397047217294ULL,10340256951198914ULL,144021200269567502ULL,2005956546822746114ULL},
 {2ULL,16ULL,254ULL,4048ULL,64514ULL,1028176ULL,16386302ULL,261152656ULL,4162056194ULL,66331746448ULL,1057145886974ULL,16848002445136ULL,268510893235202ULL,4279326289318096ULL,68200709735854334ULL,1086932029484351248ULL,17322711762013765634ULL},
 };
/* Fast initialization: R = 2^64 mod n, no 128-bit division. */
static mc init23(uint64_t n){uint64_t x=1;for(int i=0;i<6;i++)x*=2-n*x;uint64_t r=UINT64_MAX%n+1;if(r==n)r=0;return (mc){n,0-x,r};}
/* Same Montgomery reduction, explicit single-word carry. */
static inline uint64_t mul23(mc m,uint64_t a,uint64_t b){wide t=(wide)a*b,z=(wide)((uint64_t)t*m.inv)*m.n;uint64_t l=(uint64_t)t,lo=l+(uint64_t)z;uint64_t h=(uint64_t)(t>>64),zh=(uint64_t)(z>>64);uint64_t u=h+zh,c=u<h;uint64_t v=u+(lo<l);c|=v<u;return c||v>=m.n?v-m.n:v;}
static uint64_t conv23(mc m,uint64_t a){return (uint64_t)((wide)a*m.r%m.n);}
/* A leading prefix is an index, not a modulus-specific witness. For base 2,
 * prefix <=31 gives exact 2^prefix; skip the corresponding ladder states. */
static uint64_t power23(mc m,uint64_t e,int prefix){int bits=64-__builtin_clzll(e);int k=prefix&&bits>=5?5:1;int i=bits-k;uint64_t v=conv23(m,1ULL<<(e>>i));while(i--){v=mul23(m,v,v);if((e>>i)&1)v=dbl22(v,m.n);}return v;}
static int power_chain23(uint64_t n,int prefix){mc m=init23(n);uint64_t e=n>>1,sign=sign22(n)>0?m.r:n-m.r;unsigned s=__builtin_ctzll(e);uint64_t v=power23(m,e>>s,prefix);for(unsigned left=s;;left--){if(!left)return v==sign;if(v==m.r||v==n-m.r)return sign==m.r;uint64_t w=mul23(m,v,v);if(w==m.r)return 0;v=w;}}
/* V_j and V_(j+1) are exact integer chart states for small j. The leading
 * four bits select j<=15. Both values fit in uint64 for t<=16. */
static uint64_t trace23(mc m,uint64_t t,uint64_t e,int mont,int prefix){uint64_t n=m.n;if(t<2||t>16||(t&1))return trace64_ctx(m,t,e,mont);int bits=64-__builtin_clzll(e);int k=prefix&&bits>=4?4:1;int i=bits-k;unsigned j=e>>i;const uint64_t *row=prefix23[t/2-1];uint64_t a=row[j],b=row[j+1];uint64_t two=mont?dbl22(m.r,n):2,tt=mont?conv23(m,t):t;
 if(mont){a=conv23(m,a);b=conv23(m,b);}else{if(a>=n)a%=n;if(b>=n)b%=n;}
 #define L23(x,y) (mont?mul23(m,(x),(y)):(uint64_t)((wide)(x)*(y)%n))
 while(i--){if(i==0){a=(e&1)?subm(L23(a,b),tt,n):subm(L23(a,a),two,n);break;}uint64_t c=subm(L23(a,b),tt,n);if((e>>i)&1){b=subm(L23(b,b),two,n);a=c;}else{a=subm(L23(a,a),two,n);b=c;}}
 #undef L23
 return a;}
static int chain23(uint64_t n,unsigned t,uint64_t e,int sign,int mont){mc m=mont?init23(n):(mc){n,0,0};unsigned s=__builtin_ctzll(e);uint64_t two=mont?dbl22(m.r,n):2,neg=n-two,v=trace23(m,t,e>>s,mont,1);for(unsigned left=s;;left--){if(!left)return v==(sign>0?two:neg);if(v==two||v==neg)return sign>0;if(!v)return left==1?sign<0:sign>0;if(left==1)return 0;v=subm(mont?mul23(m,v,v):(uint64_t)((wide)v*v%n),two,n);}}
static int direction23(const micro *m,uint64_t u,mpz_t n,mpz_t a,mpz_t k,mpz_t v,int mont){unsigned r=u%840UL,x=m->dir[r];if(x)return chain23(u,2*x,u/2+1,m->sign[r],mont);return directional(n,a,k,v,0,1);}
/* Rhythmic terminal factorization. For odd e=3j the old signed trace
 * condition is implied by the stronger prime-field condition V_j=2s or
 * V_j=-s (s=+/-1). Extended mode transfers these checks through doubling. */
static int rhythm23(uint64_t n,unsigned t,uint64_t e,int sign,int prefix,int extended){
 if(e%3==0&&((e&1)||extended)){unsigned s=__builtin_ctzll(e);uint64_t j=(e>>s)/3;uint64_t z=prefix?trace23((mc){n,0,0},t,j,0,1):trace64_ctx((mc){n,0,0},t,j,0);
  for(unsigned left=s;;left--){int pos=z==2||z==n-1,neg=z==n-2||z==1;if(!left)return sign>0?pos:neg;if(pos||neg)return sign>0;if(!z)return left==1?sign<0:sign>0;uint64_t zz=(uint64_t)((wide)z*z%n);if(zz==3)return left==1?sign<0:sign>0;if(left==1)return 0;z=subm(zz,2,n);}}
 if(extended&&(e&1)&&e%5==0){uint64_t j=e/5,z=prefix?trace23((mc){n,0,0},t,j,0,1):trace64_ctx((mc){n,0,0},t,j,0);if(z==(sign>0?2:n-2))return 1;uint64_t zz=(uint64_t)((wide)z*z%n);return zz==(sign>0?subm(1,z,n):(z==n-1?0:z+1));}
 return prefix?chain23(n,t,e,sign,0):direct_chain20(n,t,e,sign);
}
static int rhythm_direction23(const micro *m,uint64_t u,mpz_t n,mpz_t a,mpz_t k,mpz_t v,int prefix,int extended){unsigned r=u%840UL,x=m->dir[r];if(x)return rhythm23(u,2*x,u/2+1,m->sign[r],prefix,extended);return directional(n,a,k,v,0,1);}
/* Ordinary power: e odd and divisible by three. The prime-field roots of
 * a^3-sign are a=sign or a^2+sign*a+1=0; implies original signed condition. */
static int rhythm_power23(uint64_t u,mpz_t n,mpz_t a,mpz_t k,mpz_t v){uint64_t e=u>>1;if(!(e&1)||e%3)return gmp22(u,n,a,k,v,7);int s=sign22(u);mpz_set_ui(a,2);mpz_powm_ui(v,a,e/3,n);uint64_t z=mpz_get_ui(v);if(z==(s>0?1:u-1))return 1;uint64_t zz=(uint64_t)((wide)z*z%u);return s>0?zz==u-1-z:((z>0&&zz==z-1));}
/* Bit 0: native leading-power states; bit 1: leading-trace states; bit 2:
 * Montgomery trace; bit 3: trace first. All enforce SC22 conditional chain. */
int sc23_batch(const gati *g,const uint64_t *ns,size_t len,int mode,unsigned char *out){if(!g||!ns||!out||mode<0||mode>127)return 0;mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);for(size_t i=0;i<len;i++){uint64_t u=ns[i];int pre=pre21(g,u,1,n,v);if(pre>=0){out[i]=pre;continue;}
 #define P23 ((mode&32)?rhythm_power23(u,n,a,k,v):((mode&1)?power_chain23(u,1):gmp22(u,n,a,k,v,7)))
 #define T23 ((mode&16)?rhythm_direction23(g->m,u,n,a,k,v,!!(mode&2),!!(mode&64)):((mode&2)?direction23(g->m,u,n,a,k,v,!!(mode&4)):direction20(g->m,u,n,a,k,v,1,0)))
 out[i]=((mode&8)?(T23&&P23):(P23&&T23))?2:0;
 #undef P23
 #undef T23
 }mpz_clears(n,a,k,v,NULL);return 1;}
int sc23_rhythm_probe(uint64_t n,unsigned t,uint64_t e,int sign){if(n<=t||!(n&1)||!e||(sign!=1&&sign!=-1))return -1;return rhythm23(n,t,e,sign,0,1);}
int sc23_power_rhythm_probe(uint64_t u){if(u<3||!(u&1))return -1;mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);mpz_set_ui(n,u);int z=rhythm_power23(u,n,a,k,v);mpz_clears(n,a,k,v,NULL);return z;}
int sc23_power_probe(uint64_t n){return n>2&&(n&1)?power_chain23(n,1):-1;}
uint64_t sc23_trace_probe(uint64_t n,unsigned t,uint64_t e,int mont){if(n<=t||!(n&1)||t<2||t>16||(t&1)||!e)return UINT64_MAX;mc m=mont?init23(n):(mc){n,0,0};uint64_t v=trace23(m,t,e,mont,1);return mont?mul23(m,v,1):v;}
#endif
