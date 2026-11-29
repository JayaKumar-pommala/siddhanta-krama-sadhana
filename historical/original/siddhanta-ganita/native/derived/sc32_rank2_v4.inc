/* SC32-R2-V4: reuse exact high-chart anchors; rank-density interpolation
 * selects probes only. All returned ranks follow exact chart/local exclusion.
 * No cross-query state, reference engine or precomputed nth-prime table. */
typedef struct {v3_stats base;uint64_t anchors_used,predict_calls,anchor_probes,anchor_repairs;} v4_stats;
/* Fit the observed average rank spacing against log-coordinate. This is a
 * numerical interpolation heuristic, not an asserted prime-count formula. */
static uint64_t predictv4(uint64_t x,uint64_t c,uint64_t q,uint64_t qc,uint64_t n){
 if(!qc||!c||q>=x||qc>=c)return 0;
 double d=(double)x/c,s=(d-(double)q/qc)/log((double)x/q);
 if(!(s>0&&s<4))return 0;
 double y=(double)n*d;
 for(unsigned k=0;k<5;k++){if(y<2||y>2.0*LIMIT)return 0;y=(double)n*(d+s*log(y/x));}
 if(!(y>=2&&y<=2.0*LIMIT))return 0;
 return y>LIMIT?LIMIT:(uint64_t)(y+.5);
}
/* A completed high state is pi(floor(x/v_i)) minus the applicable wheel
 * primes. Only its final state is reused; no stale intermediate rows. */
static uint64_t anchorv4(uint64_t x,v2_chart *a,uint64_t i,uint64_t *q){
 *q=x/a->val[i];uint64_t c=a->hi[i];for(unsigned j=0;j<a->w->k;j++)c+=*q>=a->w->primes[j];return c;
}
static uint64_t choosev4(uint64_t n,uint64_t x,uint64_t c,v2_chart *a,v4_stats *s){
 if(a->cells<2||c<10)return 0;uint64_t q,qc=anchorv4(x,a,1,&q);s->anchors_used++;s->predict_calls++;
 return predictv4(x,c,q,qc,n);
}
/* profile 0: high-anchor extrapolation after first full chart;
 * 1: inexpensive preliminary anchor chart at n; 2: at 4*n;
 * 3: preliminary at 4*n plus tight local repair; 4..7: at n/2, n/8, n/32, n/128.
 * Profiles differ only in scheduling, not in exactness. */
int sc32_rank2_v4_nth(uint64_t n,int mode,int profile,uint64_t *out,v4_stats *stats){
 wheel w;v4_stats s={0};v2_chart a={0};v3_cache cache={0};a.compact=1;
 if(!n||!out||n>LIMIT||mode<1||mode>3||profile<0||profile>7||!init(&w,mode))return 0;
 int ok=0;if(n==1){*out=2;ok=1;goto end;}
 uint64_t lo=1,lc=0,hi=LIMIT,hc=0,x,c,px=0,pc=0;
 x=n*(3*(64-__builtin_clzll(n))+2)/4;if(x>LIMIT)x=LIMIT;if(x<3)x=3;
 if(profile&&n>=10000){uint64_t start=profile==1?n:profile==4?n/2:profile==5?n/8:profile==6?n/32:profile==7?n/128:n*4;if(start>=LIMIT)start=LIMIT;
  if(!countv3(start,&w,&a,&c,&s.base,&cache,9))goto end;s.anchor_probes++;
  if(repairv2(start,c,n,&a,out,&s.base.base,budgetv2(start,1),profile==3)){s.anchor_repairs++;ok=1;goto end;}
  if(c<n){lo=start;lc=c;if(start==LIMIT)goto end;}else{hi=start;hc=c;}
  uint64_t pred=choosev4(n,start,c,&a,&s);if(pred>lo&&pred<=hi)x=pred;
  if(x<=lo||x>hi)x=lo+(hi-lo)/2;
 }
 for(unsigned it=0;;it++){
  if(x<=lo||x>hi)x=lo+(hi-lo)/2;if(x<=lo)x=lo+1;
  if(!countv3(x,&w,&a,&c,&s.base,&cache,9))goto end;
  if(repairv2(x,c,n,&a,out,&s.base.base,budgetv2(x,1),profile==3)){ok=1;goto end;}
  if(c<n){lo=x;lc=c;if(x==LIMIT)goto end;}else{hi=x;hc=c;}
  if(a.cells>=2){uint64_t q,qc=anchorv4(x,&a,1,&q);s.anchors_used++;
   if(q>lo&&q<hi){if(qc<n){lo=q;lc=qc;}else{hi=q;hc=qc;}}}
  if(hi-lo==1){if(hc==n){*out=hi;ok=1;}goto end;}
  uint64_t next=0;
  /* Local secant of actual full probes, otherwise chart's high anchors. */
  if(px&&pc!=c){__int128 z=(__int128)x+((__int128)n-c)*((__int128)x-px)/((__int128)c-pc);if(z>lo&&z<hi)next=(uint64_t)z;}
  if(!next)next=choosev4(n,x,c,&a,&s);
  if(next<=lo||next>=hi){if(hc>lc)next=lo+(uint64_t)(((__uint128_t)(n-lc)*(hi-lo))/(hc-lc));else next=x>LIMIT/2?LIMIT:x*2;}
  if(it%8==7||next<=lo||next>=hi){if(!hc&&next==LIMIT){}else next=lo+(hi-lo)/2;}
  px=x;pc=c;x=next;
 }
 end:releasev2(&a);free(w.prefix);if(stats)*stats=s;return ok;
}
/* Diagnostic: obtain a completed high-chart quotient anchor. */
int sc32_rank2_v4_anchor_probe(uint64_t x,int mode,uint64_t i,uint64_t *q,uint64_t *c){
 wheel w;v2_chart a={0};v3_cache cache={0};v3_stats s={0};uint64_t total;int ok=0;a.compact=1;
 if(!q||!c||x<3||x>LIMIT||mode<1||mode>3||!init(&w,mode))return 0;
 if(countv3(x,&w,&a,&total,&s,&cache,9)&&i<a.cells){*c=anchorv4(x,&a,i,q);ok=1;}
 releasev2(&a);free(w.prefix);return ok;
}
