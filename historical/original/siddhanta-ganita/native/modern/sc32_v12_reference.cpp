/* Independent reference-only exact rank comparisons. No dependency on SC. */
#include "sc32_rank_reference.cpp"
// Meissel and Legendre are deliberately bounded for practical reference timings.
static U count_variant(Lehmer* h,U x,int m){
 if(x<=S)return h->pi[x];
 if(m==0)return h->count(x);
 if(m==1){U a=h->pi[root(x,3)],b=h->pi[root(x,2)];U z=h->phi(x,a)+a-1;for(U i=a;i<b;i++)z-=count_variant(h,x/h->p[i],1)-i;return z;}
 U a=h->pi[root(x,2)];return h->phi(x,a)+a-1;
}
// Exact rank repair from supplied anchor, with conventional independent marking.
// Predictor supplied by caller for matched scheduling; no SC counts or basis used.
extern "C" int sc32_v12_ref_seeded(Lehmer*h,U n,U x,int m,U*out){
 if(!h||!out||!n||x>LIM||m<0||m>2||(m==1&&x>100000000)||(m==2&&x>10000000))return 0;
 if(n==1){*out=2;return 1;}h->memo.clear();U c=count_variant(h,x,m),need=c>=n?c-n+1:n-c;
 U span=need*(2*(c?x/c:1)+8)+64;if(span>4000000)return 0;
 U lo=c>=n?(x>span?x-span:2):x+1,hi=c>=n?x:std::min(LIM,x+span);if(lo>hi)return 0;
 std::vector<unsigned char> mark(hi-lo+1,0);
 for(U p:h->p){if(p*p>hi)break;U first=std::max(p*p,((lo+p-1)/p)*p);for(U i=first;i<=hi;i+=p)mark[i-lo]=1;}
 if(c>=n){for(U i=hi;;i--){if(i>=2&&!mark[i-lo]&&!--need){*out=i;return 1;}if(i==lo)break;}}
 else{for(U i=lo;i<=hi;i++)if(i>=2&&!mark[i-lo]&&!--need){*out=i;return 1;}}
 return 0;
}
// Reference only: segmented enumeration from 2; no rank lookup or reuse.
extern "C" int sc32_v12_ref_segmented(Lehmer*h,U n,U*out){
 if(!h||!out||!n||n>1000000)return 0;const U B=32768;U seen=0;
 std::vector<unsigned char> mark(B);
 for(U lo=2;lo<LIM;lo+=B){U hi=lo+B-1;std::fill(mark.begin(),mark.end(),0);
  for(U p:h->p){if(p*p>hi)break;U first=std::max(p*p,((lo+p-1)/p)*p);for(U i=first;i<=hi;i+=p)mark[i-lo]=1;}
  for(U i=0;i<B;i++)if(!mark[i]&&++seen==n){*out=lo+i;return 1;}
 }return 0;
}
extern "C" int sc32_v12_ref_count(Lehmer*h,U x,int m,U*out){if(!h||!out||x>LIM||m<0||m>2||(m==1&&x>100000000)||(m==2&&x>10000000))return 0;h->memo.clear();*out=count_variant(h,x,m);return 1;}
