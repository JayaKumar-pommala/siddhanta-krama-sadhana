/* SC25: unify existing exclusion, direction, and rhythm chart operations.
 * No new classifier. Exact bounded marking is the same divisor-support rule.
 * Modes: low 2 bits layout (0 separate,1 fused,2 split), 4 exact small bitmap,
 * 8 existing Montgomery trace arithmetic,16 prefix,32 live,64 sevenfold. */
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
typedef struct {gati *g; uint16_t region[60060], smallregion[840]; unsigned char p143[143],small[62501];} ek25;
/* bit 0 eligible; bits 1..4 x; bit 5 positive sign; bits 6..11 schedule. */
static uint16_t code25(const micro *m,unsigned r){return 1u|(m->dir[r]<<1)|((m->sign[r]>0)<<5)|(schedule24(r)<<6);}
void sc25_free(ek25 *h){if(h){sc21_free(h->g);free(h);}}
void *sc25_init(const unsigned long *ps,size_t len,unsigned long B){ek25 *h=calloc(1,sizeof(*h));if(!h)return NULL;h->g=sc21_init(ps,len,B);if(!h->g){free(h);return NULL;}micro *m=h->g->m;
 for(unsigned r=1;r<840;r+=2)if(ugcd(r,840)==1)h->smallregion[r]=code25(m,r);
 for(unsigned r=1;r<120120;r+=2)if(m->odd1[r%15015])h->region[r>>1]=h->smallregion[r%840];
 for(unsigned r=0;r<143;r++)h->p143[r]=r%11&&r%13;
 /* Odd positions u=2i+1 through 999999. Mark all odd multiples p² onward,
  * from the existing validated basis, and exclude 1. */
 for(size_t i=0;i<sizeof(h->small);i++)h->small[i]=255;h->small[0]&=~1u;
 for(size_t j=1;j<len&&ps[j]<=1000;j++){unsigned long p=ps[j];for(unsigned long u=p*p;u<=1000000;u+=2*p){unsigned long i=u>>1;h->small[i>>3]&=~(1u<<(i&7));}}
 return h;}
static unsigned lookup25(const ek25 *h,uint64_t u,int layout){const micro *m=h->g->m;unsigned code;
 if(layout==1){code=h->region[(u%120120UL)>>1];if(!code)return 0;}
 else if(layout==2){code=h->smallregion[u%840UL];if(!code||!h->p143[u%143UL])return 0;}
 else {if(!m->odd1[u%15015UL])return 0;code=h->smallregion[u%840UL];}
 return m->full2[u%7429UL]&&m->full3[u%899UL]&&extra21(h->g,u)?code:0;
}
static int pre25(const ek25 *h,uint64_t u,int mode,mpz_t n,mpz_t v,unsigned *code){if(u<2)return 3;if(u==2)return 1;if(!(u&1))return 0;if((mode&4)&&u<=1000000)return bit20(h->small,u>>1);if(u<=1021)return known(h->g->m->base,u);
 *code=lookup25(h,u,mode&3);if(!*code)return 0;mpz_set_ui(n,u);
 if(u<=h->g->bound2){const chart *b=h->g->m->base;for(int j=1;j<3;j++){mpz_gcd(v,n,b->P[j]);if(mpz_cmp_ui(v,1))return 0;if(mpz_cmp(n,b->B2[j])<=0)return 1;}}
 if((u&7)==1&&mpz_perfect_square_p(n))return 0;return -1;}
/* Same SC23/24 trace recurrences, but keep terminal states in the existing
 * Montgomery representation. No extra conversions per ladder iteration. */
static int monttrace25(uint64_t n,unsigned t,uint64_t e,int sign,unsigned rhythm,int prefix){mc m=init23(n);uint64_t one=m.r,two=dbl22(one,n),neg=n-two,minus=n-one;unsigned s=__builtin_ctzll(e);uint64_t j=e>>s;
 if(rhythm==3&&j%3==0){uint64_t z=trace23(m,t,j/3,1,prefix),three=add24(two,one,n);for(unsigned left=s;;left--){int pos=z==two||z==minus,ne=z==neg||z==one;if(!left)return sign>0?pos:ne;if(pos||ne)return sign>0;if(!z)return left==1?sign<0:sign>0;uint64_t zz=mul23(m,z,z);if(zz==three)return left==1?sign<0:sign>0;if(left==1)return 0;z=subm(zz,two,n);}}
 if(!s&&(rhythm==5||rhythm==7)&&j%rhythm==0){uint64_t z=trace23(m,t,j/rhythm,1,prefix);if(z==(sign>0?two:neg))return 1;uint64_t zz=mul23(m,z,z);if(rhythm==5)return zz==(sign>0?subm(one,z,n):add24(z,one,n));uint64_t zzz=mul23(m,zz,z),a=sign>0?add24(zzz,zz,n):subm(zzz,zz,n);return subm(a,dbl22(z,n),n)==(sign>0?one:minus);}
 uint64_t z=trace23(m,t,j,1,prefix);for(unsigned left=s;;left--){if(!left)return z==(sign>0?two:neg);if(z==two||z==neg)return sign>0;if(!z)return left==1?sign<0:sign>0;if(left==1)return 0;z=subm(mul23(m,z,z),two,n);}}
int sc25_batch(const ek25 *h,const uint64_t *ns,size_t len,int mode,unsigned char *out){if(!h||!ns||!out||mode<0||mode>127||(mode&3)==3)return 0;mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);unsigned pos=0,pp=0,both=0,rev=0;
 for(size_t i=0;i<len;i++){uint64_t u=ns[i];unsigned code=0;int pre=pre25(h,u,mode,n,v,&code);if(pre>=0){out[i]=pre;continue;}unsigned x=(code>>1)&15,p=(code>>6)&7,t=code>>9;int sign=(code&32)?1:-1;if(t==7&&!(mode&64))t=0;
 #define P25 power24(u,n,a,k,v,p,0)
 #define T25 (x?((mode&8)?monttrace25(u,2*x,u/2+1,sign,t,!!(mode&16)):trace24(u,2*x,u/2+1,sign,t,!!(mode&16))):directional(n,a,k,v,0,1))
 if((mode&32)&&pos<32){int z=P25,w=z&&T25;pp+=z;both+=w;out[i]=w?2:0;if(++pos==32)rev=pp>=28&&both<=8;}
 else{out[i]=(rev?(T25&&P25):(P25&&T25))?2:0;if((mode&32)&&++pos==256)pos=pp=both=rev=0;}
 #undef P25
 #undef T25
 }mpz_clears(n,a,k,v,NULL);return 1;}
int sc25_lookup_probe(const ek25 *h,uint64_t u,int layout){return h&&u>1021&&(u&1)&&layout>=0&&layout<=2?(int)lookup25(h,u,layout):-1;}
int sc25_trace_probe(uint64_t n,unsigned t,uint64_t e,int s,unsigned rhythm,int prefix){if(n<=t||n<19||!(n&1)||!e||t<4||t>16||(t&1)||(s!=1&&s!=-1)||(rhythm!=0&&rhythm!=3&&rhythm!=5&&rhythm!=7))return -1;return monttrace25(n,t,e,s,rhythm,prefix);}
size_t sc25_table_bytes(void){return sizeof(ek25)-sizeof(gati*);}
#endif
