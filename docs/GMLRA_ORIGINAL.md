# Generic Multi-Level Mathematical Research Architecture (GMLRA)

Reusable architecture for mathematical investigations, algorithm development, computational science, astronomical engines, optimization and other independent research projects.

The framework separates performance, mathematical determination, completeness and formal verification into independently selectable levels, while allowing validated improvements to propagate between them.

## 1. Generic research levels

| Level | Generic name | Primary objective |
|---|---|---|
| L1 | शीघ्रवेध — Rapid determination | Maximum performance with established screening or preliminary accuracy |
| L2 | निर्धारण — Mathematical determination | Native mathematical determination under established conditions |
| L3 | सम्पूर्णनिर्धारण — Complete determination | Complete and exact determination using the native research framework |
| L4 | प्रमाण — Formal verification | Independently verifiable mathematical proof, certificate or evidence |

Each level must have its own implementation, output contract, validation criteria, performance metrics and version history. Users must be able to select any level independently. Unresolved inputs must be reported honestly, especially where complete coverage has not yet been established.

## 2. Progressive mathematical enhancement architecture

```mermaid
flowchart TD
    L4["L4 — Formal verification"] <--> L3["L3 — Complete determination"]
    L3 <--> L2["L2 — Mathematical determination"]
    L2 <--> L1["L1 — Rapid determination"]
    L1 -. independent comparison .-> R["Reference and validation layer"]
    L2 -. independent comparison .-> R
    L3 -. independent comparison .-> R
    L4 -. independent comparison .-> R
```

L4 discovers stronger proofs and sufficient conditions; L3 establishes complete mathematical coverage; L2 improves native mathematical relationships and accuracy; L1 minimizes time, space and computational complexity.

The levels share mathematical discoveries, but do not necessarily execute the same algorithms. Higher levels must not impose unnecessary computational costs on lower levels. Existing algorithms, scientific standards, published results and external implementations form an independent reference layer, not a native determination fallback.

## 3. Core architectural principles

| ID | Principle | Requirement |
|---|---|---|
| AP-01 | Independence | Every level remains independently executable |
| AP-02 | Native determination | The research engine uses its own established mathematical framework |
| AP-03 | External separation | Existing external algorithms remain independent references |
| AP-04 | Mathematical correctness | No performance improvement may weaken the declared mathematical guarantee |
| AP-05 | Progressive enhancement | Successful discoveries must be evaluated across all compatible levels |
| AP-06 | Bidirectional propagation | Improvements can flow from higher to lower levels and vice versa |
| AP-07 | Minimum computation | Execute only the operations required for the selected level |
| AP-08 | Version preservation | Never overwrite earlier mathematical implementations |
| AP-09 | Evidence-based acceptance | Accept improvements only after mathematical and experimental validation |
| AP-10 | User selection | Users decide the required determination level |
| AP-11 | Transparency | Report unresolved results instead of silently invoking external methods |
| AP-12 | Reproducibility | Every experiment must retain inputs, outputs, formulas and execution evidence |

## 4. Cross-level improvement propagation

Whenever a mathematical or computational improvement is discovered, evaluate its applicability to every level.

| Improvement | Propagation |
|---|---|
| L4 discovers a stronger mathematical proof | Evaluate for L3, L2 and L1 |
| L3 discovers a sufficient mathematical condition | Evaluate for L2 and L1 |
| L2 discovers a cheaper mathematical relationship | Evaluate for L1, L3 and L4 |
| L1 discovers a faster computational operation | Evaluate for L2, L3 and L4 |
| Shared mathematical recurrence improvement | All compatible levels |
| Memory optimization | All compatible levels |
| Mathematical complexity reduction | All compatible levels |
| Improved accuracy or coverage | All applicable levels |

An improvement must not automatically become the default at another level. It must independently satisfy that level's mathematical and performance requirements.

## 5. Primary research optimization dimensions

| Dimension | Measurement |
|---|---|
| Time — काल | Execution, initialization, latency and throughput |
| Space — स्थान | Working memory, persistent storage and peak allocation |
| Complexity — संक्षेप | Mathematical operations, dependencies and asymptotic complexity |
| Accuracy — शुद्धता | Correctness, precision, coverage and mathematical guarantees |

Accuracy is a mandatory constraint. Time, space and complexity are optimization objectives. Where trade-offs exist, preserve multiple profiles rather than forcing a single implementation to serve every workload.

## 6. Generic mathematical strategy framework

| Mathematical principle | Generic application |
|---|---|
| मूल | Fundamental mathematical relationships |
| सम्बन्ध | Dependency relationships |
| दिशा | Directional evaluation |
| उभयदिशा | Bidirectional evaluation |
| प्रतिचक्र | Reverse mathematical determination |
| आवर्त | Rotational and periodic relationships |
| वेध | Mathematical exclusion |
| दृष्टि | Shared mathematical constraints |
| लय | Recurrence and repetitive relationships |
| त्रिकाल | Previous, current and succeeding states |
| अभेद | Identical and invariant mathematical states |
| सममिति | Mathematical symmetry |
| परिवर्तन | Mathematical transformation |
| बहुचक्र | Multiple interacting mathematical charts |
| सूक्ष्म | Minimal mathematical representation |
| संक्षेप | Mathematical contraction |
| गति | Adaptive computation |
| श्रेष्ठपथ | Selection of the optimal mathematical path |
| समन्वय | Synchronization of mathematical operations |
| एकीकृत | Unified mathematical operations |
| पूर्णसंयुक्त | Combination of compatible mathematical strategies |
| तुलना | Independent mathematical and performance comparison |

These are reusable research abstractions. Their application to a new domain must be mathematically justified rather than assumed from terminology alone.

## 7. Research and development lifecycle

1. **Define objective** — Establish the exact mathematical problem, input and expected output.
2. **Investigate** — Study existing relationships, formulas, constraints and evidence.
3. **Derive** — Formulate new mathematical relationships and establish their applicable conditions.
4. **Implement** — Create independent experimental profiles without overwriting existing implementations.
5. **Verify** — Validate mathematical correctness and independently verify outputs.
6. **Benchmark** — Compare time, space, complexity and accuracy against previous versions and independent references.
7. **Propagate** — Evaluate successful improvements across L1–L4.
8. **Decide** — Accept, conditionally accept, reject or defer each strategy.
9. **Document** — Update dossiers, source evidence, validation records and research ledgers.
10. **Review direction** — Determine whether further research advances the fundamental objective or merely optimizes an unnecessary intermediate operation.

Research must not drift away from the original mathematical objective simply because intermediate operations can be optimized.

## 8. Generic worker architecture

| Worker | Responsibility |
|---|---|
| W01 — Fundamental research | Investigate original mathematical relationships |
| W02 — Source evidence | Collect and verify mathematical source material |
| W03 — Mathematical derivation | Establish formulas and sufficient conditions |
| W04 — Relationship analysis | Investigate dependencies and combined strategies |
| W05 — Forward determination | Forward mathematical evaluation |
| W06 — Reverse determination | Inverse and bidirectional relationships |
| W07 — Time optimization | Reduce execution and preparation costs |
| W08 — Space optimization | Reduce working and persistent memory |
| W09 — Complexity optimization | Eliminate unnecessary mathematical operations |
| W10 — Implementation | Implement experimental algorithms |
| W11 — Independent validation | Verify mathematical correctness |
| W12 — Reference comparison | Benchmark existing independent algorithms |
| W13 — Cross-level enhancement | Evaluate improvement propagation |
| W14 — Consolidation | Select compatible successful strategies |
| W15 — Documentation | Maintain dossiers and decision registers |
| W16 — Research audit | Detect regressions, diminishing returns and objective drift |

Workers represent independent responsibilities. They may be implemented as separate agents, executable processes or designated research workstreams. Report actual execution, not merely assignments.

## 9. Generic benchmarking standard

| Category | Required metrics |
|---|---|
| Correctness | Correct outputs, incorrect outputs, unresolved outputs |
| Accuracy | Absolute error, relative error, precision or exactness |
| Coverage | Supported input domain and established mathematical guarantees |
| Execution time | Minimum, median, mean, P95, P99 and maximum |
| Relative performance | Paired speed ratios and geometric mean |
| Throughput | Operations per second |
| Initialization | Cold-start and warm-start costs |
| Working memory | Per-input and peak allocation |
| Persistent memory | Tables, caches and retained mathematical states |
| Process memory | Total measured memory consumption |
| Mathematical complexity | Required operations and dependency states |
| Time complexity | Theoretical and observed scaling |
| Space complexity | Theoretical and observed scaling |
| Previous versions | Matched comparisons |
| Existing algorithms | Matched independent comparisons |
| Cross-level enhancement | Improvements accepted and rejected at each level |

### Mandatory validation rules

- Test arbitrary inputs throughout the supported domain.
- Use at least 20 fresh unique inputs per development cycle by default, increasing the sample size where necessary.
- Maintain a cross-cycle input registry.
- Include boundary, adversarial, structured and random inputs.
- Use identical inputs for matched comparisons.
- Separate training, regression and independent holdout workloads.
- Compare algorithms with equivalent output guarantees.
- Never fabricate measurements for unavailable implementations.
- Do not claim general superiority solely from aggregate execution time.

The minimum sample size can be increased according to the scientific requirements of each investigation.

## 10. Improvement acceptance matrix

Every proposed improvement must be registered and evaluated.

| Field | Required information |
|---|---|
| Improvement ID | Unique identifier |
| Originating level | L1, L2, L3 or L4 |
| Mathematical strategy | Relationships used |
| Mathematical derivation | Formula and proof |
| Applicable conditions | Valid input domain |
| Previous implementation | Baseline |
| Proposed implementation | Experimental profile |
| Accuracy change | Measured |
| Time change | Measured |
| Space change | Measured |
| Complexity change | Established or measured |
| Compatible levels | L1–L4 |
| Independent validation | Result |
| Modern reference comparison | Result |
| Decision | Accepted, conditional, rejected or deferred |
| Decision reason | Mandatory |
| Evidence location | Source, tests and benchmark files |

### Acceptance classifications

| Classification | Meaning |
|---|---|
| Accepted | Correct and demonstrably beneficial |
| Conditionally accepted | Beneficial within specific input or workload conditions |
| Experimental | Mathematically valid but performance advantage not established |
| Rejected | Incorrect, redundant or unsuitable for the intended objective |
| Deferred | Insufficient evidence or unresolved mathematical questions |
| Superseded | Replaced by a stronger validated implementation but preserved historically |

A mathematically correct relationship can be retained even if its current implementation is slower.

## 11. Generic project folder structure

```text
Research-Project/
├── README.md
├── RESEARCH_OBJECTIVE.md
├── ARCHITECTURE.md
├── RESEARCH_RULES.md
├── MASTER_LEDGER.md
├── WORKERS.md
├── core/
│   ├── mathematics/
│   ├── formulas/
│   ├── relationships/
│   ├── transformations/
│   ├── constraints/
│   └── shared_optimizations/
├── L1/
│   ├── src/
│   ├── versions/
│   ├── experiments/
│   ├── tests/
│   ├── benchmarks/
│   └── dossier/
├── L2/
│   └── [Same independent structure as L1]
├── L3/
│   └── [Same independent structure as L1]
├── L4/
│   └── [Same independent structure as L1]
├── research/
│   ├── original_sources/
│   ├── mathematical_derivations/
│   ├── accepted_strategies/
│   ├── rejected_strategies/
│   ├── unresolved_questions/
│   └── research_audits/
├── references/
│   ├── existing_algorithms/
│   ├── published_standards/
│   ├── reference_implementations/
│   └── comparison_harnesses/
├── validation/
│   ├── random_inputs/
│   ├── boundary_inputs/
│   ├── adversarial_inputs/
│   ├── regression_inputs/
│   ├── holdout_inputs/
│   └── input_registry.json
├── improvement_registry/
│   ├── mathematical_improvements.json
│   ├── cross_level_transfers.json
│   └── decision_register.csv
├── benchmarks/
│   ├── previous_versions/
│   ├── independent_references/
│   ├── cross_level_comparisons/
│   └── consolidated_metrics/
├── dossiers/
│   ├── COMPLETE_DOSSIER.md
│   ├── MATHEMATICAL_FORMULAS.md
│   ├── DECISION_REGISTER.md
│   ├── VALIDATION_REPORT.md
│   ├── PERFORMANCE_REPORT.md
│   └── EVIDENCE_MANIFEST.csv
└── releases/
    ├── stable/
    └── experimental/
```

## 12. Generic application API

Illustrative interface (not an implemented shared software framework):

```python
engine = ResearchEngine()

# Rapid determination
result = engine.determine(input_data, level="L1")

# Mathematical determination
result = engine.determine(input_data, level="L2")

# Complete determination
result = engine.determine(input_data, level="L3")

# Formal verification
result = engine.determine(input_data, level="L4")
```

Independent benchmarking:

```python
benchmark.compare(
    inputs=validation_inputs,
    levels=["L1", "L2", "L3", "L4"],
    previous_versions=True,
    independent_references=True,
    metrics=[
        "accuracy",
        "time",
        "space",
        "complexity",
        "coverage"
    ]
)
```

The reference algorithms must not participate in native determination.

## 13. Application across research projects

| Investigation | L1 | L2 | L3 | L4 |
|---|---|---|---|---|
| Prime determination | Screening | Native determination | Complete primality | Certificate |
| Arbitrary Nth prime | Rapid candidate coordinate | Conditional rank determination | Exact Nth prime | Verifiable rank evidence |
| Astronomy | Rapid approximation | Native mathematical positions | Complete requested calculation | Mathematical verification |
| Pañcāṅga | Rapid calendar estimate | Native calendar rules | Complete calendar determination | Boundary and rule verification |
| Sorting | Fast specialized sorting | Broader supported sorting | Complete domain sorting | Correctness verification |
| Searching | Rapid candidate identification | Conditional exact search | Complete exact search | Result and completeness verification |
| Geometry | Rapid estimation | Mathematical construction | Complete construction solution | Geometric proof |
| Optimization | Rapid feasible solution | Mathematically improved solution | Exact optimum where attainable | Optimality certificate |

Not every investigation requires all four levels. Each project's declared mathematical guarantees and output semantics must be explicitly defined.

## 14. Reusable master instructions

The following section can be copied into any new research project's instructions.

### 14.1 Research objective

Define and preserve the fundamental research objective. Every mathematical investigation must contribute directly or demonstrably to this objective. Do not continue optimizing intermediate operations without evaluating their necessity.

### 14.2 Independent levels

Maintain independently selectable research levels:

- L1 — Rapid determination.
- L2 — Native mathematical determination.
- L3 — Complete mathematical determination.
- L4 — Formal verification and certification.

Define the exact output contract and mathematical guarantee of each level for the specific research domain.

### 14.3 Native mathematical framework

All determination levels must use the native research framework. Existing external algorithms and modern implementations shall be used strictly for independent comparison and validation, not as hidden fallbacks.

### 14.4 Progressive enhancement

Whenever an improvement in time, space, mathematical complexity, accuracy or coverage is discovered at any level, evaluate its applicability to every other compatible level.

L4 shall enhance L3 and L2 wherever applicable. L3 shall enhance L2. L2 shall enhance L1. Improvements originating in lower levels shall also enhance compatible higher levels.

Each level must independently validate and accept the transferred improvement.

### 14.5 Mathematical investigation

Investigate fundamental relationships, forward and reverse dependencies, bidirectional determination, recurrence, symmetry, invariant states, mathematical transformation, exclusion, contraction and optimal path selection.

Combine strategies only when the combination provides a mathematically justified benefit.

### 14.6 Optimization

Prioritize accuracy and mathematical correctness as mandatory constraints. Optimize execution time, working memory, persistent memory and mathematical complexity.

Preserve alternative profiles when different input ranges require different mathematical strategies.

### 14.7 Workers

Create clearly defined research, derivation, implementation, optimization, validation, comparison, consolidation and documentation workstreams.

Record actual worker execution and results without claiming unexecuted work.

### 14.8 Validation

Every development cycle must execute independent correctness tests, including at least 20 fresh unique inputs by default, with additional regression, boundary and adversarial cases.

Maintain a cross-cycle input registry.

### 14.9 Benchmarking

Compare every new implementation against previous successful versions and available independent algorithms using identical inputs and equivalent mathematical guarantees.

Report execution time, initialization, throughput, accuracy, coverage, working memory, persistent storage, time complexity, space complexity and mathematical operation counts.

Unavailable references must be reported as unavailable.

### 14.10 Version preservation

Never overwrite previous mathematical implementations or established research evidence.

Promote new implementations only after independent validation. Retain the fastest valid mathematical path for each supported workload.

### 14.11 Documentation

Maintain comprehensive dossiers containing original sources, mathematical formulas, derivations, considered approaches, analysis, accepted strategies, rejected strategies, reasons, experiments, measured results, limitations and unresolved questions.

### 14.12 Periodic research audit

Regularly review all developed mathematical strategies and historical metrics. Identify objective drift, unnecessary computation, duplicated research and diminishing improvements.

Suspend further development when the research direction requires fundamental mathematical reassessment.

### 14.13 User selection

Always allow the user to select the required determination level and applicable mathematical profile.

Never silently change the requested mathematical guarantee or invoke an unauthorized external algorithm.

### 14.14 Completion criteria

A research cycle is complete only when its mathematical derivations, implementation, independent validation, benchmark comparisons, improvement decisions and documentation have been completed within the declared scope.

Unresolved objectives must remain explicitly open.

---

This architecture is independent of Siddhanta Cakra, prime numbers or any particular programming language. It serves as a common research governance and algorithm-development framework for mathematical and computational investigations. The four levels and minimum validation count are reusable defaults; domain-specific guarantees must be defined separately. This is an architectural specification, not yet a shared software framework implementation.
