/* Cycle 19: C/GMP port of Cycle 14 shared square-block evaluation.
 * Classification only. No MR, trial factor localization or GMP prime test.
 * uint64_t coefficients, unsigned __int128 small operations, GMP exact
 * packed polynomial convolution. Linux GCC/Clang 64-bit research profile.
 * Return 1 prime, 0 composite/neither, -1 unsupported input, -2 invalid.
 * Memory allocation failure aborts the research process (not a prime result).
 */
#include <gmp.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <stddef.h>
#include <limits.h>
#include <assert.h>
typedef uint64_t U;
typedef unsigned __int128 W;
typedef struct {size_t n; U *v;} Poly;
typedef struct Node {Poly p; struct Node *l,*r;} Node;
static void *xz(size_t n,size_t s){if(s && n>SIZE_MAX/s) abort();void*p=calloc(n,s);if(!p)abort();return p;}
static Poly allocp(size_t n){Poly a={n,xz(n,sizeof(U))};return a;}
static void drop(Poly a){free(a.v);}
static Poly slice(const Poly a,size_t n){if(n>a.n)n=a.n;Poly b=allocp(n);memcpy(b.v,a.v,n*sizeof(U));return b;}
static Poly trim(Poly a){while(a.n>1&&!a.v[a.n-1])--a.n;return a;}
static U mulmod(U a,U b,U n){return (U)((W)a*b%n);}
static U addmod(U a,U b,U n){return (U)(((W)a+b)%n);}
static U submod(U a,U b,U n){return a>=b?a-b:n-(b-a);}
static U negmod(U a,U n){return a?n-a:0;}
static size_t minsz(size_t a,size_t b){return a<b?a:b;}
static unsigned bits(U x){return x?64-__builtin_clzll(x):0;}
static U gcd64(U a,U b){while(b){U t=a%b;a=b;b=t;}return a;}
static U root64(U n){U lo=0,hi=UINT64_C(1)<<32;while(hi-lo>1){U m=lo+(hi-lo)/2;if((W)m*m<=n)lo=m;else hi=m;}return lo;}
/* Exact convolution: coefficients are reduced, nonnegative. Pack each into
 * L words so 2*bits(n-1)+bits(min length) <= 64L. No carries between slots.
 * GMP uses its own integer multiplication dispatch; unpack and reduce.
 */
static Poly pmul(Poly a,Poly b,U n){
    Poly c=allocp(a.n+b.n-1);size_t small=minsz(a.n,b.n);
    if(small<=8){for(size_t i=0;i<a.n;i++)for(size_t j=0;j<b.n;j++)c.v[i+j]=(U)(((W)a.v[i]*b.v[j]+c.v[i+j])%n);return c;}
    size_t L=(2*bits(n-1)+bits(small)+63)/64;
    U *aa=xz(a.n*L,sizeof(U)),*bb=xz(b.n*L,sizeof(U)),*cc=xz(c.n*L,sizeof(U));
    for(size_t i=0;i<a.n;i++)aa[i*L]=a.v[i];
    for(size_t i=0;i<b.n;i++)bb[i*L]=b.v[i];
    mpz_t x,y,z;mpz_inits(x,y,z,NULL);
    mpz_import(x,a.n*L,-1,sizeof(U),0,0,aa);mpz_import(y,b.n*L,-1,sizeof(U),0,0,bb);
    mpz_mul(z,x,y);size_t written=0;
    mpz_export(cc,&written,-1,sizeof(U),0,0,z);assert(written<=c.n*L);
    for(size_t i=0;i<c.n;i++){U v=0;for(size_t j=L;j>0;j--)v=(U)((((W)v<<64)|cc[i*L+j-1])%n);c.v[i]=v;}
    mpz_clears(x,y,z,NULL);free(aa);free(bb);free(cc);return c;
}
static Poly linear(U x,U n){Poly p=allocp(2);p.v[0]=negmod(x,n);p.v[1]=1;return p;}
static Poly prod(const U *r,size_t cnt,U n){if(!cnt){Poly a=allocp(1);a.v[0]=1;return a;}if(cnt==1)return linear(*r,n);size_t h=cnt/2;Poly a=prod(r,h,n),b=prod(r+h,cnt-h,n),c=pmul(a,b,n);drop(a);drop(b);return c;}
static Poly rev(Poly a,size_t k){k=minsz(k,a.n);Poly b=allocp(k);for(size_t i=0;i<k;i++)b.v[i]=a.v[a.n-1-i];return b;}
static Poly invseries(Poly f,size_t k,U n){Poly g=allocp(1);g.v[0]=1;while(g.n<k){size_t t=minsz(k,2*g.n);Poly fs={minsz(f.n,t),f.v};Poly fg=pmul(fs,g,n);Poly cor=allocp(t);for(size_t i=0;i<minsz(fg.n,t);i++)cor.v[i]=negmod(fg.v[i],n);cor.v[0]=addmod(cor.v[0],2%n,n);Poly h=pmul(g,cor,n),next=allocp(t);memcpy(next.v,h.v,minsz(h.n,t)*sizeof(U));drop(fg);drop(cor);drop(h);drop(g);g=next;}return g;}
static Poly rem_monic(Poly a,Poly b,U n){size_t d=b.n-1;if(!d)return allocp(1);if(a.n<=d)return slice(a,a.n);size_t k=a.n-d;
    if(d<=12||k<=8){Poly c=slice(a,a.n);for(size_t j=a.n;j-->d;){U v=c.v[j];if(v)for(size_t i=0;i<d;i++)c.v[j-d+i]=submod(c.v[j-d+i],mulmod(v,b.v[i],n),n);}c.n=d;return trim(c);}
    Poly ar=rev(a,k),br=rev(b,b.n),iv=invseries(br,k,n),qr=pmul(ar,iv,n),q=allocp(k);
    for(size_t i=0;i<k;i++)q.v[k-1-i]=i<qr.n?qr.v[i]:0;
    Poly qb=pmul(q,b,n),c=allocp(d);for(size_t i=0;i<d;i++)c.v[i]=submod(a.v[i],qb.v[i],n);
    drop(ar);drop(br);drop(iv);drop(qr);drop(q);drop(qb);return trim(c);
}
static Node *tree(const U *points,size_t cnt,U n){Node *t=xz(1,sizeof(Node));if(cnt==1){t->p=linear(*points,n);return t;}size_t h=cnt/2;t->l=tree(points,h,n);t->r=tree(points+h,cnt-h,n);t->p=pmul(t->l->p,t->r->p,n);return t;}
static void untree(Node*t){if(!t)return;untree(t->l);untree(t->r);drop(t->p);free(t);}
static void evaluate(Poly a,Node*t,U n,U*out,size_t *pos){Poly r=rem_monic(a,t->p,n);if(!t->l)out[(*pos)++]=r.v[0];else{evaluate(r,t->l,n,out,pos);evaluate(r,t->r,n,out,pos);}drop(r);}
/* Exposed for independent Python polynomial tests, including composite moduli. */
int sg_poly_values(const U *a,size_t an,const U *points,size_t cnt,U n,U*out){if(n<2||!an||!a||(cnt&&(!points||!out)))return -2;if(!cnt)return 0;Poly p=allocp(an);U*q=xz(cnt,sizeof(U));for(size_t i=0;i<an;i++)p.v[i]=a[i]%n;for(size_t i=0;i<cnt;i++)q[i]=points[i]%n;Node*t=tree(q,cnt,n);size_t pos=0;evaluate(trim(p),t,n,out,&pos);untree(t);drop(p);free(q);return 0;}
static const U residues[]={1,7,11,13,17,19,23,29};
/* Shared interval product identical to Cycle 14's complete groups + clipped tail.
 * m=0 selects the same balanced group width heuristic. Bound is capped at
 * 2^32-1 (all possible divisors of uint64 input). Group width is similarly bounded.
 */
int sg_interval_product(U bound,U n,U m,U*out){if(n<2||!out||bound>UINT32_MAX||m>UINT32_MAX/30)return -2;if(!m){m=root64((bound+1)/120);if(!m)m=1;}U width=30*m,full=(bound+1)/width,acc=1;
    if(full){U c=15*m;U *off=xz(4*m,sizeof(U)),*pts=xz(full,sizeof(U)),*vals=xz(full,sizeof(U));size_t j=0;
        for(U k=0;k<m;k++){
            for(size_t i=0;i<8;i++){U z=30*k+residues[i];if(z<c)off[j++]=mulmod((c-z)%n,(c-z)%n,n);}
        }
        assert(j==4*m);
        Poly f=prod(off,j,n);U x=c%n,h=width%n,q=mulmod(x,x,n),h2=mulmod(h,h,n);
        for(U i=0;i<full;i++){pts[i]=q;q=addmod(addmod(q,mulmod(addmod(h,h,n),x,n),n),h2,n);x=addmod(x,h,n);}
        Node*t=tree(pts,full,n);size_t pos=0;evaluate(f,t,n,vals,&pos);for(U i=0;i<full;i++)acc=mulmod(acc,vals[i],n);
        untree(t);drop(f);free(off);free(pts);free(vals);
    }
    for(U k=full*m;k<=bound/30;k++)for(size_t i=0;i<8;i++){U d=30*k+residues[i];if(d>bound)break;acc=mulmod(acc,d%n,n);}
    *out=acc;return 0;
}
int sg_cycle14_u64(U n){if(n<2)return 0;for(U p=2;p<=5;p+=(p==2?1:2))if(n%p==0)return n==p;U b=root64(n);if(b*b==n)return 0;U r;if(sg_interval_product(b,n,0,&r))return -1;return gcd64(n,r)==1;}
int sg_cycle14_gmp(const char*text){mpz_t n;mpz_init(n);if(mpz_set_str(n,text,10)){mpz_clear(n);return -2;}if(mpz_cmp_ui(n,2)<0){mpz_clear(n);return 0;}if(mpz_sizeinbase(n,2)>64){mpz_clear(n);return -1;}U v=0;size_t count;mpz_export(&v,&count,-1,sizeof(U),0,0,n);mpz_clear(n);return sg_cycle14_u64(v);}
