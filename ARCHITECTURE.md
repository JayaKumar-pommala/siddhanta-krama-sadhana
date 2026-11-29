# Nth-prime GMLRA architecture

See [original generic specification](docs/GMLRA_ORIGINAL.md). The levels are independently selectable, with shared mathematical kernels and separate version registries.

| Level | Contract | Initial integration profile |
|---|---|---|
| L1 शीघ्रवेध | Heuristic coordinate, or explicitly proven bounds when available | Recovered V5 calibrated proposal (no bound asserted) |
| L2 निर्धारण | Exact P_N or unresolved | V16 split single-chart attempt, no fallback |
| L3 सम्पूर्णनिर्धारण | Exact P_N in supported domain or explicit implementation failure | V14 stable; optional V16 split (native fallback) |
| L4 प्रमाण | Exact P_N with replayable native endpoint evidence, or unresolved | Native V14 endpoint replay; independent Lehmer validation separately |

```mermaid
flowchart TD
 L4 <--> L3
 L3 <--> L2
 L2 <--> L1
 L1 -. comparison .-> R[Independent references]
 L2 -. comparison .-> R
 L3 -. comparison .-> R
 L4 -. comparison .-> R
```

Downward transfer extracts sufficient relations and cheaper operations; upward transfer conveys counterexamples, bounds and optimized exact operations. No mandatory serial execution of levels. Native L4 evidence is a replay record, not a portable proof certificate; formal proof and independent native implementation of rank verification remain open. The independently compiled original Lehmer reference validates endpoint counts, never supplies the returned prime. Shared native source preserved under historical/original. Core packages validate domain and outcomes; native bridges contain only additive extraction of existing operations. The original archive is preserved byte-for-byte, not reorganized destructively.
