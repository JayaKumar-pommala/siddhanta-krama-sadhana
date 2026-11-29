# Shared exact rank relationships

- Rank condition: pi(x)=N and pi(x−1)=N−1.
- Existing wheel W: rho_W(x)=phi(W) floor(x/W)+rho_W(x mod W). Inverting rho gives a candidate coordinate, not prime rank.
- For x≥1, pi(x)=rho_W(x)−1+pi_W(x)−sum E_p(x), over primes p≤sqrt(x), p not dividing W. E_p counts compatible composites with smallest factor p. Partition is disjoint. Exact counting reformulation, not a cheap inverse.
- Quotient closure: floor(x/(dp))=floor(floor(x/d)/p). Recurrence S_j(v)=S_(j−1)(v)−S_(j−1)(floor(v/p))+S_(j−1)(p−1) for v≥p² with appropriate seeds.
- V16 reverse/forward identity: R_j contains squarefree wheel-compatible d≤r=floor(sqrt(x)) not divisible by processed early primes. Lifetime = first early divisor index, else terminal. Original proof and limits: [V16](../../historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v16/README.md).
- Local repair: from a with k=pi(a), choose (N−k)th prime above a when N>k, else (k−N+1)th prime at or below a in reverse order. Exact when repair is complete; native fallback on L3.

No new theorem claimed. Further direct inverse rank discovery is open.
