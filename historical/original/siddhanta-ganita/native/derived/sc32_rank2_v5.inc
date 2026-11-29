/* SC32-R2-V5: scheduling approximation fitted to independently generated
 * SC V4 chart outputs. Coefficients only; exact determination remains the
 * same chart/repair and V4 fallback. No previous rank lookup at runtime. */
#include "sc32_rank2_v5_fit.inc"
typedef struct {v4_stats base;uint64_t calibrated,initial_x,initial_count,one_chart;} v5_stats;
static uint64_t estimatev5(uint64_t n){
 const double lows[]={32.,10000.,10000000.},highs[]={10000.,10000000.,4118054813.};
 unsigned i=n<10000?0:n<10000000?1:2;
 double t=(2*log((double)n)-log(lows[i])-log(highs[i]))/(log(highs[i])-log(lows[i]));
 if(t>1)t=1;double b=0,c=0;
 for(int j=8;j>=1;j--){double z=2*t*b-c+fitv5[i][j];c=b;b=z;}
 double x=(double)n*(t*b-c+fitv5[i][0]);
 if(!(x>=3))return 3;if(x>=LIMIT)return LIMIT;return (uint64_t)(x+.5);
}
int sc32_rank2_v5_nth(uint64_t n,int mode,int profile,uint64_t *out,v5_stats *stats){
 wheel w;v5_stats s={0};v2_chart a={0};v3_cache cache={0};a.compact=1;
 if(!n||!out||n>LIMIT||mode<1||mode>3||profile<0||profile>2||!init(&w,mode))return 0;
 int ok=0;if(n==1){*out=2;ok=1;goto end;}
 uint64_t lo=1,lc=0,hi=LIMIT,hc=0,x,c,px=0,pc=0;
 x=n*(3*(64-__builtin_clzll(n))+2)/4;if(x>LIMIT)x=LIMIT;if(x<3)x=3;
 if(n>=32){x=estimatev5(n);s.calibrated=1;}
 s.initial_x=x;
 for(unsigned it=0;;it++){
  if(x<=lo||x>hi)x=lo+(hi-lo)/2;if(x<=lo)x=lo+1;
  if(!countv3(x,&w,&a,&c,&s.base.base,&cache,9))goto end;
  if(!it)s.initial_count=c;
  if(repairv2(x,c,n,&a,out,&s.base.base.base,profile==2?2097152:budgetv2(x,1),profile!=0)){ok=1;goto end;}
  if(c<n){lo=x;lc=c;if(x==LIMIT)goto end;}else{hi=x;hc=c;}
  if(a.cells>=2){uint64_t q,qc=anchorv4(x,&a,1,&q);s.base.anchors_used++;
   if(q>lo&&q<hi){if(qc<n){lo=q;lc=qc;}else{hi=q;hc=qc;}}}
  if(hi-lo==1){if(hc==n){*out=hi;ok=1;}goto end;}
  uint64_t next=0;
  /* Local secant of actual full probes, otherwise chart's high anchors. */
  if(px&&pc!=c){__int128 z=(__int128)x+((__int128)n-c)*((__int128)x-px)/((__int128)c-pc);if(z>lo&&z<hi)next=(uint64_t)z;}
  if(!next)next=choosev4(n,x,c,&a,&s.base);
  if(next<=lo||next>=hi){if(hc>lc)next=lo+(uint64_t)(((__uint128_t)(n-lc)*(hi-lo))/(hc-lc));else next=x>LIMIT/2?LIMIT:x*2;}
  if(it%8==7||next<=lo||next>=hi){if(!hc&&next==LIMIT){}else next=lo+(hi-lo)/2;}
  px=x;pc=c;x=next;
 }
 end:if(ok&&s.base.base.base.calls==1)s.one_chart=1;releasev2(&a);free(w.prefix);if(stats)*stats=s;return ok;
}
