/* SC20: same SC19 conditions, compact chart layouts and raw unsigned-word
 * batch interface. Direct character table uses quadratic reciprocity for
 * 2,3,5,7. No new primality test. Included after SC19 static definitions. */
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
typedef struct {chart *base; unsigned mask; size_t payload;
 unsigned char *full1,*full2,*full3,*bits1,*bits2,*bits3,*odd1,*alt1,*alt2,*alt3,*big1,*big2,*fused;
 unsigned char dir[840]; signed char sign[840];} micro;
static void table20(unsigned char *a,unsigned char *bits,unsigned long w){for(unsigned long i=0;i<w;i++){int ok=ugcd(i,w)==1;if(a)a[i]=ok;if(bits&&ok)bits[i>>3]|=1u<<(i&7);}}
static int bit20(const unsigned char *p,unsigned long r){return (p[r>>3]>>(r&7))&1;}
void sc20_free(micro *m){if(m){sc19_free(m->base);free(m->full1);free(m->full2);free(m->full3);free(m->bits1);free(m->bits2);free(m->bits3);free(m->odd1);free(m->alt1);free(m->alt2);free(m->alt3);free(m->big1);free(m->big2);free(m->fused);free(m);}}
void *sc20_init_selected(const unsigned long *ps,size_t len,unsigned long B,int layout){if(layout<-1||layout>7)return NULL;micro *m=calloc(1,sizeof(*m));if(!m)return NULL;m->base=sc19_init(ps,len,B);if(!m->base){free(m);return NULL;}
 m->mask=layout<0?255u:1u<<layout;
 #define HAS(k) (m->mask&(1u<<(k)))
 #define ALLOC(field,sz) do{m->field=calloc((sz),1);if(!m->field)goto fail;m->payload+=(sz);}while(0)
 if(HAS(1)||HAS(6)){ALLOC(full1,30030);table20(m->full1,NULL,30030);}
 if(HAS(1)||HAS(3)||HAS(6)||HAS(7)){ALLOC(full2,7429);ALLOC(full3,899);table20(m->full2,NULL,7429);table20(m->full3,NULL,899);}
 if(HAS(2)){ALLOC(bits1,(30030+7)/8);ALLOC(bits2,(7429+7)/8);ALLOC(bits3,(899+7)/8);table20(NULL,m->bits1,30030);table20(NULL,m->bits2,7429);table20(NULL,m->bits3,899);}
 if(HAS(3)){ALLOC(odd1,15015);table20(m->odd1,NULL,15015);}
 if(HAS(4)){ALLOC(alt1,2310);ALLOC(alt2,4199);ALLOC(alt3,20677);table20(m->alt1,NULL,2310);table20(m->alt2,NULL,4199);table20(m->alt3,NULL,20677);}
 if(HAS(5)){ALLOC(big1,(510510+7)/8);ALLOC(big2,(392863+7)/8);table20(NULL,m->big1,510510);table20(NULL,m->big2,392863);}
 mpz_t a,n;mpz_inits(a,n,NULL);for(unsigned r=1;r<840;r+=2){if(ugcd(r,840)!=1)continue;mpz_set_ui(n,r);for(unsigned x=2;x<=8;x++){mpz_set_ui(a,x*x-1);if(mpz_jacobi(a,n)==-1){m->dir[r]=x;mpz_set_ui(a,2*(x+1));m->sign[r]=mpz_jacobi(a,n);break;}}}mpz_clears(a,n,NULL);
 if(HAS(7)){ALLOC(fused,60060);for(unsigned r=1;r<120120;r+=2){if(ugcd(r,15015)!=1)continue;unsigned j=r%840,x=m->dir[j];m->fused[r>>1]=x?2*x+(m->sign[j]>0):1;}}
 #undef ALLOC
 #undef HAS
 return m;
 fail:sc20_free(m);return NULL;}
void *sc20_init(const unsigned long *ps,size_t len,unsigned long B){return sc20_init_selected(ps,len,B,-1);}
size_t sc20_table_bytes(const micro *m){return m?m->payload+1680+19181:0;}
static int support20(const micro *m,uint64_t n,int layout){
 switch(layout){
 case 1:return m->full1[n%30030UL]&&m->full2[n%7429UL]&&m->full3[n%899UL];
 case 2:return bit20(m->bits1,n%30030UL)&&bit20(m->bits2,n%7429UL)&&bit20(m->bits3,n%899UL);
 case 3:return (n&1)&&m->odd1[n%15015UL]&&m->full2[n%7429UL]&&m->full3[n%899UL];
 case 4:return m->alt1[n%2310UL]&&m->alt2[n%4199UL]&&m->alt3[n%20677UL];
 case 5:return bit20(m->big1,n%510510UL)&&bit20(m->big2,n%392863UL);
 case 7:return (n&1)&&m->fused[(n%120120UL)>>1]&&m->full2[n%7429UL]&&m->full3[n%899UL];
 case 6:{if(!m->full1[n%30030UL])return 0;unsigned long r=n%6678671UL;return m->full2[r%7429UL]&&m->full3[r%899UL];}
 default:{unsigned long r=n%30030UL,u=n%7429UL,w=n%899UL;return m->base->wheel[r>15015?30030-r:r]&&m->base->wheel2[u>3714?7429-u:u]&&m->base->wheel3[w>449?899-w:w];}}
}
static int direct_chain20(uint64_t n,uint64_t t,uint64_t e,int sign){unsigned s=__builtin_ctzll(e);uint64_t v=trace64_ctx((mc){n,0,0},t,e>>s,0);for(unsigned left=s;;left--){if(!left)return v==(sign==1?2:n-2);if(v==2||v==n-2)return sign==1;if(!v)return left==1?sign==-1:sign==1;if(left==1)return 0;v=subm((uint64_t)((wide)v*v%n),2,n);}}
static int direction20(const micro *m,uint64_t u,const mpz_t n,mpz_t a,mpz_t k,mpz_t v,int use_table,unsigned code){if(code>1)return direct_chain20(u,code&~1u,u/2+1,(code&1)?1:-1);unsigned r=u%840UL;unsigned x=use_table?m->dir[r]:0;if(x)return direct_chain20(u,2*x,u/2+1,m->sign[r]);return directional(n,a,k,v,0,1);}
static int raw20(const micro *m,uint64_t u,int mode,mpz_t n,mpz_t a,mpz_t k,mpz_t v){const chart *h=m->base;if(u<2)return 3;if(u<=1021)return known(h,u);if(!(u&1))return 0;
 int layout=mode%10;unsigned code=0;if(layout==7){code=m->fused[(u%120120UL)>>1];if(!code||!m->full2[u%7429UL]||!m->full3[u%899UL])return 0;}else if(!support20(m,u,layout))return 0;
 mpz_set_ui(n,u);if(mpz_cmp(n,h->B2[2])<=0){for(int j=1;j<3;j++){mpz_gcd(v,n,h->P[j]);if(mpz_cmp_ui(v,1))return 0;if(mpz_cmp(n,h->B2[j])<=0)return 1;}}
 if(mpz_perfect_square_p(n))return 0;
 if(mode>=20&&mode<30&&!direction20(m,u,n,a,k,v,1,code))return 0;
 mpz_set_ui(a,2);mpz_sub_ui(k,n,1);mpz_powm(v,a,k,n);if(mpz_cmp_ui(v,1))return 0;
 if(mode>=20&&mode<30)return 2;
 return direction20(m,u,n,a,k,v,mode>=10,mode>=10?code:0)?2:0;
}
/* Independent modern control, exact for all uint64_t, using existing seven
 * bounded-MR witness schedule. Same raw batch and reused mpz temporaries. */
static int mr20(uint64_t u,mpz_t n,mpz_t a,mpz_t k,mpz_t v){static const unsigned long ps[]={2,3,5,7,11,13,17,19,23,29,31,37,41},bs[]={2,325,9375,28178,450775,9780504,1795265022};if(u<2)return 3;for(unsigned i=0;i<13;i++){if(u==ps[i])return 1;if(u%ps[i]==0)return 0;}unsigned s=__builtin_ctzll(u-1);mpz_set_ui(n,u);mpz_set_ui(k,(u-1)>>s);for(unsigned i=0;i<7;i++){unsigned long b=bs[i]%u;if(!b)continue;mpz_set_ui(a,b);mpz_powm(v,a,k,n);if(mpz_cmp_ui(v,1)==0||mpz_cmp_ui(v,u-1)==0)continue;unsigned j;for(j=1;j<s;j++){mpz_mul(v,v,v);mpz_mod(v,v,n);if(mpz_cmp_ui(v,u-1)==0)break;if(mpz_cmp_ui(v,1)==0)return 0;}if(j==s)return 0;}return 1;}
int sc20_batch(const micro *m,const uint64_t *ns,size_t len,int mode,unsigned char *out){if(!m||!ns||!out||!((mode>=0&&mode<=7)||(mode>=10&&mode<=17)||(mode>=20&&mode<=27)||(mode>=90&&mode<=92)))return 0;if(mode<90&&!(m->mask&(1u<<(mode%10))))return 0;mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);for(size_t i=0;i<len;i++){uint64_t u=ns[i];if(mode==90){mpz_set_ui(n,u);out[i]=classify(m->base,n,18,a,k,v);}else if(mode==91){mpz_set_ui(n,u);int s=mpz_probab_prime_p(n,25);out[i]=u<2?3:s==2?1:s==1?2:0;}else if(mode==92)out[i]=mr20(u,n,a,k,v);else out[i]=raw20(m,u,mode,n,a,k,v);}mpz_clears(n,a,k,v,NULL);return 1;}
int sc20_support_probe(const micro *m,uint64_t n,int layout){return !m||layout<0||layout>7||!(m->mask&(1u<<layout))?-1:support20(m,n,layout);}
#endif
