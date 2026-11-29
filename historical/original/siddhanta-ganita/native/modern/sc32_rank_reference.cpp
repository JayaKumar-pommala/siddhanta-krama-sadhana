/* Modern reference only: Lehmer prime count, independent native code. */
#include <vector>
#include <unordered_map>
#include <cstdint>
#include <cmath>
#include <algorithm>
#include <new>
#include <cstring>
using U=uint64_t;using W=__uint128_t;
static constexpr U LIM=100000000000ULL;static constexpr int S=316228,PHI_N=32768,PHI_A=64;
static U root(U n,int e){U a=(U)std::pow((long double)n,1.L/e);auto powi=[e](U x){W z=1;for(int i=0;i<e;i++)z*=x;return z;};while(powi(a+1)<=n)++a;while(powi(a)>n)--a;return a;}
struct Lehmer{
 std::vector<int> p,pi;std::vector<uint32_t> table;std::unordered_map<U,U> memo;
 Lehmer():pi(S+1),table(PHI_N*PHI_A){std::vector<char> c(S+1);for(int i=2;i<=S;i++){if(!c[i]){p.push_back(i);if((int64_t)i*i<=S)for(int j=i*i;j<=S;j+=i)c[j]=1;}pi[i]=p.size();}for(int x=0;x<PHI_N;x++)table[x]=x;for(int a=1;a<PHI_A;a++)for(int x=0;x<PHI_N;x++)table[a*PHI_N+x]=table[(a-1)*PHI_N+x]-table[(a-1)*PHI_N+x/p[a-1]];}
 U phi(U x,int a){if(!a)return x;if(a<PHI_A&&x<PHI_N)return table[a*PHI_N+x];if(x<(U)p[a-1])return x?1:0;if(x<=S&&(U)p[a-1]*p[a-1]>x)return pi[x]-a+1;return phi(x,a-1)-phi(x/p[a-1],a-1);}
 U count(U x){if(x<=S)return pi[x];auto it=memo.find(x);if(it!=memo.end())return it->second;U a=count(root(x,4)),b=count(root(x,2)),c=count(root(x,3));U total=phi(x,a)+(b+a-2)*(b-a+1)/2;for(U i=a;i<b;i++){U w=x/p[i];total-=count(w);if(i<c){U lim=count(root(w,2));for(U j=i;j<lim;j++)total-=count(w/p[j])-j;}}memo.emplace(x,total);return total;}
 bool prime(U n){if(n<2)return false;for(U d:p){if(d*d>n)return true;if(n%d==0)return n==d;}return true;}
};
extern "C" void *sc32_ref_init(){try{return new Lehmer();}catch(...){return nullptr;}}
extern "C" void sc32_ref_free(Lehmer *h){delete h;}
extern "C" int sc32_ref_count(Lehmer*h,U x,U*out){if(!h||!out||x>LIM)return 0;h->memo.clear();*out=h->count(x);return 1;}
extern "C" int sc32_ref_nth(Lehmer*h,U n,U*out){if(!h||!out||!n||n>LIM)return 0;h->memo.clear();U lo=1,lc=0,hi=std::min<U>(LIM,n*(64-__builtin_clzll(n))),hc=0,x=0,c=0;hi=std::max<U>(hi,2);while((hc=h->count(hi))<n){if(hi==LIM)return 0;lo=hi;lc=hc;hi=std::min(LIM,2*hi);}if(hc==n)x=hi;else{U px=hi,pc=hc,lx=lo,cc=lc;unsigned calls=0;while(hi-lo>1){U width=hi-lo;x=lo+(W)(n-lc)*width/(hc-lc);if(cc!=pc){__int128 z=(__int128)lx+((__int128)n-cc)*((__int128)lx-px)/((__int128)cc-pc);if(z>lo&&z<hi)x=(U)z;}if(++calls%12==0)x=lo+width/2;x=std::max(lo+1,std::min(hi-1,x));c=h->count(x);if(c==n)break;px=lx;pc=cc;lx=x;cc=c;if(c<n){lo=x;lc=c;}else{hi=x;hc=c;}}if(c!=n)x=hi;}while(!h->prime(x))--x;*out=x;return 1;}
