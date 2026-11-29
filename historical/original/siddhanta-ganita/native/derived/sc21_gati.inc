/* SC21: reuse SC20 chart and unchanged power/trace predicates.
 * Adaptive ordering is an optional residue-bucket policy; no prime labels
 * or modern classifier are consulted by the SC query. LP64 only. */
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
typedef struct {micro *m; uint64_t bound2; unsigned char extra1[1517],extra2[2021],extra3[190747/8+1],policy[32];} gati;
void sc21_free(gati *g){if(g){sc20_free(g->m);free(g);}}
void *sc21_init(const unsigned long *ps,size_t len,unsigned long B){gati *g=calloc(1,sizeof(*g));if(!g)return NULL;g->m=sc20_init_selected(ps,len,B,3);if(!g->m){free(g);return NULL;}g->bound2=(uint64_t)B*B;
 for(unsigned i=0;i<1517;i++)g->extra1[i]=(i%37!=0&&i%41!=0);
 for(unsigned i=0;i<2021;i++)g->extra2[i]=(i%43!=0&&i%47!=0);
 for(unsigned i=0;i<sizeof(g->extra3);i++)g->extra3[i]=255;
 const unsigned ps3[]={53,59,61};for(unsigned j=0;j<3;j++)for(unsigned i=0;i<190747;i+=ps3[j])g->extra3[i>>3]&=~(1u<<(i&7));return g;}
int sc21_policy(gati *g,const unsigned char *p,size_t len){if(!g||!p||len!=32)return 0;for(size_t i=0;i<len;i++)if(p[i]>1)return 0;for(size_t i=0;i<len;i++)g->policy[i]=p[i];return 1;}
/* Selected direction (2..8 or fallback) and N mod 8. */
static unsigned bucket21(const gati *g,uint64_t u){unsigned x=g->m->dir[u%840UL];return (x?x-1:0)*4+((u>>1)&3);}
static int extra21(const gati *g,uint64_t u){return g->extra1[u%1517UL]&&g->extra2[u%2021UL]&&bit20(g->extra3,u%190747UL);}
int sc21_support_probe(const gati *g,uint64_t u){return g?extra21(g,u):-1;}
/* Returns -1 if expensive predicates remain, otherwise final classification. */
static int pre21(const gati *g,uint64_t u,int extra,mpz_t n,mpz_t v){const chart *h=g->m->base;if(u<2)return 3;if(u<=1021)return known(h,u);if(!(u&1)||!support20(g->m,u,3))return 0;
 if(extra&&!extra21(g,u))return 0;
 mpz_set_ui(n,u);if(u<=g->bound2){for(int j=1;j<3;j++){mpz_gcd(v,n,h->P[j]);if(mpz_cmp_ui(v,1))return 0;if(mpz_cmp(n,h->B2[j])<=0)return 1;}}
 if((u&7)==1&&mpz_perfect_square_p(n))return 0;
 return -1;}
static int power21(uint64_t u,mpz_t n,mpz_t a,mpz_t k,mpz_t v,int backend){if(backend==2)return power64(mont_init(u));mpz_set_ui(a,2);if(backend==1)mpz_powm_ui(v,a,u-1,n);else{mpz_sub_ui(k,n,1);mpz_powm(v,a,k,n);}return mpz_cmp_ui(v,1)==0;}
/* Modes: order 0 power first, 1 trace first, 2 learned; bit 2 adds exclusion,
 * bits 3..4 choose ordinary power implementation. 90..92 existing controls. */
int sc21_batch(const gati *g,const uint64_t *ns,size_t len,int mode,unsigned char *out){if(!g||!ns||!out||mode<0)return 0;if(mode>=90)return sc20_batch(g->m,ns,len,mode,out);int order=mode&3,extra=(mode>>2)&1,backend=mode>>3;if(backend>2)return 0;mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);unsigned pos=0,pp=0,both=0,live_reverse=0;
 for(size_t i=0;i<len;i++){uint64_t u=ns[i];int pre=pre21(g,u,extra,n,v);if(pre>=0){out[i]=pre;continue;}if(order==3){/* 32 eligible observations per 256 eligible inputs. No extra predicate calls. */
 if(pos<32){int p=power21(u,n,a,k,v,backend);int t=p&&direction20(g->m,u,n,a,k,v,1,0);pp+=p;both+=t;out[i]=t?2:0;pos++;if(pos==32)live_reverse=pp>=28&&both<=8;continue;}
 out[i]=(live_reverse?(direction20(g->m,u,n,a,k,v,1,0)&&power21(u,n,a,k,v,backend)):(power21(u,n,a,k,v,backend)&&direction20(g->m,u,n,a,k,v,1,0)))?2:0;
 if(++pos==256){pos=pp=both=live_reverse=0;}continue;}
 int rev=order==1||(order==2&&g->policy[bucket21(g,u)]);if(rev)out[i]=direction20(g->m,u,n,a,k,v,1,0)&&power21(u,n,a,k,v,backend)?2:0;else out[i]=power21(u,n,a,k,v,backend)&&direction20(g->m,u,n,a,k,v,1,0)?2:0;}
 mpz_clears(n,a,k,v,NULL);return 1;}
/* Training/diagnostic only: identify bucket, and each independent predicate.
 * Query does not run this probe. */
int sc21_probe(const gati *g,const uint64_t *ns,size_t len,unsigned char *bucket,unsigned char *power,unsigned char *trace){if(!g||!ns||!bucket||!power||!trace)return 0;mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);for(size_t i=0;i<len;i++){uint64_t u=ns[i];if(pre21(g,u,0,n,v)>=0){bucket[i]=255;power[i]=trace[i]=0;continue;}bucket[i]=bucket21(g,u);power[i]=power21(u,n,a,k,v,0);trace[i]=direction20(g->m,u,n,a,k,v,1,0);}mpz_clears(n,a,k,v,NULL);return 1;}
#endif
