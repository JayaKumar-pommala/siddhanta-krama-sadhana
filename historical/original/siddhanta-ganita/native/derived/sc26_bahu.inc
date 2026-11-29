/* SC26: shared input charts. Same fixed SC25 fused_small_prefix predicates.
 * No cross-modulus modular states or external classifier in query.
 * Modes: 0 scalar control; 1 adjacent reuse; 2 exact-key cache;
 * 3 verified arithmetic progression; 4 adaptive cache/progression;
 * 5 two-stage batch; 6 progression bitset (vs byte marking);
 * 7 selective profile with group-wide GCD and small bitmap routing. */
#if ULONG_MAX == UINT64_MAX && defined(__SIZEOF_INT128__)
#include <string.h>
static int eval26(uint64_t u,unsigned code,mpz_t n,mpz_t a,mpz_t k,mpz_t v){
 unsigned x=(code>>1)&15,p=(code>>6)&7,t=code>>9;int sign=(code&32)?1:-1;
 return power24(u,n,a,k,v,p,0)&&(x?trace24(u,2*x,u/2+1,sign,t,1):directional(n,a,k,v,0,1))?2:0;
}
static int one26(const ek25 *h,uint64_t u,mpz_t n,mpz_t a,mpz_t k,mpz_t v){unsigned code=0;int pre=pre25(h,u,85,n,v,&code);return pre>=0?pre:eval26(u,code,n,a,k,v);}
static int after_support26(const ek25 *h,uint64_t u,unsigned code,mpz_t n,mpz_t a,mpz_t k,mpz_t v){
 mpz_set_ui(n,u);if(u<=h->g->bound2){const chart *b=h->g->m->base;for(int j=1;j<3;j++){mpz_gcd(v,n,b->P[j]);if(mpz_cmp_ui(v,1))return 0;if(mpz_cmp(n,b->B2[j])<=0)return 1;}}
 if((u&7)==1&&mpz_perfect_square_p(n))return 0;
 return eval26(u,code,n,a,k,v);
}
/* Verify every input; reject wrapping and decreasing streams. */
static int stride26(const uint64_t *ns,size_t len,uint64_t *step){if(len<2||ns[1]<ns[0])return 0;*step=ns[1]-ns[0];for(size_t i=2;i<len;i++)if(ns[i]<ns[i-1]||ns[i]-ns[i-1]!=*step)return 0;return 1;}
/* Solve start+i*step=0 mod p by walking at most p positions.
 * p divides step: every or no index. Otherwise one class modulo p. */
static unsigned hit26(uint64_t start,uint64_t step,unsigned p,unsigned *period){unsigned r=start%p,d=step%p;if(!d){*period=1;return r?p:0;}*period=p;for(unsigned i=0;i<p;i++){if(!r)return i;r+=d;if(r>=p)r-=p;}return p;}
static const unsigned support26[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61};
static int progression26(const ek25 *h,const uint64_t *ns,size_t len,uint64_t step,int bits,unsigned char *out){
 if(!step){mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);int z=one26(h,ns[0],n,a,k,v);mpz_clears(n,a,k,v,NULL);memset(out,z,len);return 1;}
 if(ns[len-1]<=1000000)return sc25_batch(h,ns,len,85,out); /* existing exact chart */
 unsigned char *marks=bits?calloc(len/8+1,1):out;if(!marks)return 0;if(!bits)memset(marks,0,len);
 for(unsigned j=0;j<sizeof(support26)/sizeof(*support26);j++){unsigned p=support26[j],period,first=hit26(ns[0],step,p,&period);if(first>=p)continue;
  if(period==1){memset(marks,bits?255:1,bits?len/8+1:len);break;}
  for(size_t i=first;i<len;){if(bits)marks[i>>3]|=1u<<(i&7);else marks[i]=1;if(len-i<=period)break;i+=period;}}
 mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);unsigned fixed=step%840==0,code=fixed?h->smallregion[ns[0]%840]:0;
 for(size_t i=0;i<len;i++){uint64_t u=ns[i];if(u<=1000000){out[i]=one26(h,u,n,a,k,v);continue;}if(bits?bit20(marks,i):marks[i]){out[i]=0;continue;}unsigned c=fixed?code:h->smallregion[u%840];out[i]=after_support26(h,u,c,n,a,k,v);}
 mpz_clears(n,a,k,v,NULL);if(bits)free(marks);return 1;}
typedef struct {uint64_t key;unsigned char status,used;} cell26;
static size_t hash26(uint64_t u){u^=u>>30;u*=UINT64_C(0xbf58476d1ce4e5b9);u^=u>>27;u*=UINT64_C(0x94d049bb133111eb);u^=u>>31;return u&65535;}
static int cached26(const ek25 *h,const uint64_t *ns,size_t len,int full,unsigned char *out){cell26 *tab=full?calloc(65536,sizeof(*tab)):NULL;if(full&&!tab)return 0;mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);uint64_t prev=0;int last=0;
 for(size_t i=0;i<len;i++){uint64_t u=ns[i];if(i&&u==prev){out[i]=last;continue;}cell26 *c=full?tab+hash26(u):NULL;if(c&&c->used&&c->key==u)last=c->status;else{last=one26(h,u,n,a,k,v);if(c){c->key=u;c->status=last;c->used=1;}}prev=u;out[i]=last;}
 mpz_clears(n,a,k,v,NULL);free(tab);return 1;}
/* Split the batch into inexpensive exclusion / exact and remaining states.
 * A 256-entry scratch chart, retaining original order. */
static int staged26(const ek25 *h,const uint64_t *ns,size_t len,unsigned char *out){mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);for(size_t i=0;i<len;){size_t cnt=len-i<256?len-i:256;unsigned short indices[256],codes[256];unsigned used=0;
 for(size_t j=0;j<cnt;j++){uint64_t u=ns[i+j];unsigned c=0;int pre=pre25(h,u,85,n,v,&c);if(pre>=0)out[i+j]=pre;else{indices[used]=j;codes[used++]=c;}}
 for(unsigned j=0;j<used;j++){size_t z=i+indices[j];mpz_set_ui(n,ns[z]);out[z]=eval26(ns[z],codes[j],n,a,k,v);}i+=cnt;}
 mpz_clears(n,a,k,v,NULL);return 1;}
int sc26_batch(const ek25 *h,const uint64_t *ns,size_t len,int mode,unsigned char *out){if(!h||!ns||!out||mode<0||mode>7)return 0;if(!len)return 1;if(mode==0)return sc25_batch(h,ns,len,85,out);if(mode==1||mode==2)return cached26(h,ns,len,mode==2,out);if(mode==5)return staged26(h,ns,len,out);
 /* Group-wide support: gcd(A,d) divides A+i*d. For a positive
  * first value, only A==g could itself be prime. */
 if(mode==7&&ns[0]<=1000000&&ns[len-1]<=1000000)return sc25_batch(h,ns,len,85,out);
 uint64_t step;if(stride26(ns,len,&step)){
  if(mode==7&&step&&ns[0]>0){uint64_t g=ugcd(ns[0],step);if(g>1){memset(out,0,len);if(ns[0]==g){mpz_t n,a,k,v;mpz_inits(n,a,k,v,NULL);out[0]=one26(h,ns[0],n,a,k,v);mpz_clears(n,a,k,v,NULL);}return 1;}}
  return progression26(h,ns,len,step,mode==6,out);}
 if(mode==7&&len>=128){size_t hits=0,adj=0;for(size_t i=1;i<128;i++){if(ns[i]==ns[i-1])adj++;for(size_t j=0;j<i;j++)if(ns[i]==ns[j]){hits++;break;}}if(hits>=4)return cached26(h,ns,len,adj*2<hits,out);}
 if(mode==4){/* Bounded repeat probe, no primality labels. A missed repeat only costs time. */
  size_t count=len<128?len:128,hits=0;for(size_t i=1;i<count;i++){for(size_t j=0;j<i;j++)if(ns[i]==ns[j]){hits++;break;}}if(hits>=4)return cached26(h,ns,len,1,out);}
 return sc25_batch(h,ns,len,85,out);}
int sc26_hit_probe(uint64_t start,uint64_t step,unsigned p){if(p<2||p>61)return -1;int ok=0;for(unsigned j=0;j<sizeof(support26)/sizeof(*support26);j++)if(support26[j]==p)ok=1;if(!ok)return -1;unsigned period,first=hit26(start,step,p,&period);return first>=p?-1:(int)(first+64*period);}
#endif
