# लीलावती — Research and completion ledger

**Project:** siddhanta-ganita v1 · **Baseline:** 2026-11-26

272 consecutive reference slots based on the shared Āpaṭe/Śarma numbering (some slots are half-verses or grouped text); not a verified count of independently transcribed verses. Unnumbered prose, problems, subproblems and figures must be separately enumerated as found.

Original Sanskrit primary; commentaries composed before 1500 eligible supplementary only; 1500–1600 and uncertain hold; after 1600 reference only. Modern mathematics comparison/reference/independent validation only. No completion without evidence.

The machine-readable [ledger.json](ledger.json) is the source of truth. Edit it, add evidence and run `python tools/update_lilavati_ledger.py` from the repo. Markdown and CSV are generated views. Do not manually promote an entire subject or milestone merely because a kernel works.

## Progress

| Inventory | Count |
| --- | --- |
| Numbered reference slots | 272 |
| Existing local passage groups | 38 |
| Subject workstreams | 19 |
| Detailed remaining subject tasks | 58 |
| Known example groups/subcases (inventory leads) | 136 |
| Milestones | 12 |
| Commentary candidates | 5 |
| Fully complete numbered slots | 0 |
| Partial numbered slots | 90 |
| Pending numbered slots | 182 |
| Blocked numbered slots | 0 |
| Completed individual example records | 55 |
| Completed individual research gates | 48 |

## Status and completion policy

- `PENDING`: no item-level completion evidence. `PARTIAL`: existing material is incomplete or not yet audited. `IN_PROGRESS`: active research in a current pass. `BLOCKED`: named access or evidence blocker. `COMPLETE`: all applicable gates and descendants closed with evidence. `N/A`: gate only; requires an explicit reason.
- For each numbered slot, preserve the exact Sanskrit, witness locator, text layers and variants. Register every original example, subproblem, unnumbered passage, figure and table as a child item before closing its parent. No inferred source reading is counted as verified.
- A completed computational procedure is not a completed manuscript collation. Date uncertain commentary remains on hold, not authority. A blocked source cannot be marked N/A.
- In each completion update record the evidence path/URL, exact verse/page/folio, findings and test result where appropriate; append a dated change-log entry. Reopen an item when new evidence challenges its reading or computation.

## Milestones L01–L12

| ID | Milestone | Acceptance | Status |
| --- | --- | --- | --- |
| L01 | Complete original Sanskrit text inventory | All numbered loci and additional unnumbered material identified; edition concordance and explicit scope | PARTIAL |
| L02 | Every verse and mathematical example extracted | Every root locus plus every distinct problem, subproblem, prose solution and figure entered and transcribed | PARTIAL |
| L03 | पदच्छेद, पदार्थ and अन्वय | Word separation, gloss and appropriate prose/procedural reading per locus; reviewed | PARTIAL |
| L04 | Translation and detailed भावार्थ | Independent complete translations and detailed meanings with native definitions | PARTIAL |
| L05 | Complete mathematical formula register | All source rules, constants, conditions, variants and references indexed | PARTIAL |
| L06 | उपपत्ति — mathematical reasoning | Proof/derivation or source rationale for every applicable rule; distinguish derived | PARTIAL |
| L07 | Reproduce every original numerical example | Each original problem/subproblem and expected result checked; errors/variants separate | PARTIAL |
| L08 | Geometrical constructions and illustrations | Every applicable construction illustrated and linked; inspect source diagrams | PARTIAL |
| L09 | Native Python implementation of applicable procedures | Native source-led procedures documented and tested with domains and boundary cases | PARTIAL |
| L10 | Pre-1500 Sanskrit commentary collation | Eligible commentary witnesses acquired, passages checked; uncertainty recorded; no later authority | PARTIAL |
| L11 | Direct manuscript collation | Readable folios with exact locations, diplomatic readings, comparison and variants | PARTIAL |
| L12 | Cross-text mathematical comparison | Independent source profiles compared without silent harmonization; modern comparison isolated | PARTIAL |

## Subject survey and specific backlog

| ID | Subject | Existing coverage | Status |
| --- | --- | --- | --- |
| S01 | परिभाषा and संख्या | Decimal place values in AB; LIL unit/number headings located | PARTIAL |
| S02 | परिकर्म | Square offset, prior arithmetic and native roots | PARTIAL |
| S03 | भिन्नपरिकर्म | Self-share addition/subtraction and prior fraction operations | PARTIAL |
| S04 | शून्यपरिकर्म | Root-text section located; prior BSS profile separate | PARTIAL |
| S05 | व्यस्तविधि, इष्टकर्म, शेषजाति | Inversion and proportional trial | PARTIAL |
| S06 | संक्रमण, वर्गकर्म, मूलगुणक | Difference reconstruction, root equation | PARTIAL |
| S07 | त्रैराशिक, पञ्चराशिकादि | Direct/inverse and compound proportionality | PARTIAL |
| S08 | मिश्रव्यवहार | Allocation, filling and two-grade mixing | PARTIAL |
| S09 | छन्दश्चिति | Prior choice/counting kernels from other sources | PARTIAL |
| S10 | श्रेढी | Progressions and successive accumulations | PARTIAL |
| S11 | क्षेत्रव्यवहार | Triangle construction, measurement and quadrilateral warning | PARTIAL |
| S12 | वृत्तव्यवहार | Prior circumference, sphere and chords; direct rough chord | PARTIAL |
| S13 | खात | Linearly varying rectangular excavation | PARTIAL |
| S14 | चिति | Prior volume/brick count | PARTIAL |
| S15 | क्रकच | Section located | PARTIAL |
| S16 | राशि | Section located | PARTIAL |
| S17 | छाया | Lamp and shadow | PARTIAL |
| S18 | कुट्टक | Prior five-locus quotient method | PARTIAL |
| S19 | अङ्कपाश | Prior arrangements, repeated digits, digit sums | PARTIAL |

| Task | Parent | Remaining work | Status |
| --- | --- | --- | --- |
| S01-01 | S01 | LIL unit definitions | PARTIAL |
| S01-02 | S01 | Alternate unit lists | PARTIAL |
| S01-03 | S01 | Interpolated/later unit passages and dating | PARTIAL |
| S02-01 | S02 | All multiplication layouts | PARTIAL |
| S02-02 | S02 | All division layouts | PARTIAL |
| S02-03 | S02 | Root extraction variants | PARTIAL |
| S02-04 | S02 | Square/cube variants | PARTIAL |
| S03-01 | S03 | Mixed fractions | PARTIAL |
| S03-02 | S03 | Nested fractions | PARTIAL |
| S03-03 | S03 | Fractional powers and roots | PARTIAL |
| S04-01 | S04 | All zero rules | PARTIAL |
| S04-02 | S04 | Native symbolic treatment and exceptional cases | PARTIAL |
| S05-01 | S05 | All inverse-operation examples | PARTIAL |
| S05-02 | S05 | All trial examples | PARTIAL |
| S05-03 | S05 | Nonproportional cases | PARTIAL |
| S05-04 | S05 | Remaining-portion problems | PARTIAL |
| S06-01 | S06 | Special square constructions | PENDING |
| S06-02 | S06 | Mixed-root equations | PENDING |
| S06-03 | S06 | All paired-quantity examples | PENDING |
| S07-01 | S07 | Exchange calculations | PENDING |
| S07-02 | S07 | All higher-order historical layouts | PENDING |
| S08-01 | S08 | Interest | PENDING |
| S08-02 | S08 | Equal-profit capital | PENDING |
| S08-03 | S08 | Exchange | PENDING |
| S08-04 | S08 | Gem mixtures | PENDING |
| S08-05 | S08 | Other alloy rules | PENDING |
| S08-06 | S08 | Allocation and filling examples | PENDING |
| S09-01 | S09 | Independent LIL 47–49 local collation | PENDING |
| S09-02 | S09 | All original counting examples | PENDING |
| S10-01 | S10 | Inverse count | PENDING |
| S10-02 | S10 | Special series examples | PENDING |
| S10-03 | S10 | Arithmetic and geometric progression variants | PENDING |
| S11-01 | S11 | All field configurations | PENDING |
| S11-02 | S11 | Polygon constants | PENDING |
| S11-03 | S11 | Diagonals | PENDING |
| S11-04 | S11 | सूचीक्षेत्र | PENDING |
| S11-05 | S11 | All geometric examples | PENDING |
| S12-01 | S12 | Inverse arc | PENDING |
| S12-02 | S12 | Alternative circle formulas | PENDING |
| S12-03 | S12 | Full example collation | PENDING |
| S13-01 | S13 | Irregular mean-measure rule | PENDING |
| S13-02 | S13 | All excavation examples | PENDING |
| S14-01 | S14 | Courses | PENDING |
| S14-02 | S14 | Varied brick/stone constructions | PENDING |
| S15-01 | S15 | Sawing rules | PENDING |
| S15-02 | S15 | Historical measurement units | PENDING |
| S15-03 | S15 | All sawing examples | PENDING |
| S16-01 | S16 | Heap measures | PENDING |
| S16-02 | S16 | Material-specific profiles | PENDING |
| S16-03 | S16 | Wall/corner heaps | PENDING |
| S17-01 | S17 | Two-position measurement | PENDING |
| S17-02 | S17 | Other shadow rules | PENDING |
| S17-03 | S17 | All source examples | PENDING |
| S18-01 | S18 | Alternative LIL procedures | PENDING |
| S18-02 | S18 | All original कुट्टक examples | PENDING |
| S19-01 | S19 | Additional arrangements and examples | PENDING |
| S19-02 | S19 | Independent witnesses | PENDING |
| S19-03 | S19 | Applicability and counting boundaries | PENDING |

## Numbered passage ledger — every slot from 1 to 272

The ranges below are a planning crosswalk, not a claim that every line has been read. The source uses numbered half-verses and grouped material in addition to complete ślokas. Existing-group references are candidate correspondences, not proof of full textual coverage. Source examples not yet classified remain open for audit.

| ID | Edition locator | Subject | Role | Existing groups | Status |
| --- | --- | --- | --- | --- | --- |
| LIL-001 | Lil_1 | परिभाषा | definition / invocation | — | PARTIAL |
| LIL-002 | Lil_2 | परिभाषा | definition / invocation | — | PARTIAL |
| LIL-003 | Lil_3 | परिभाषा | definition / invocation | — | PARTIAL |
| LIL-004 | Lil_4 | परिभाषा | definition / invocation | — | PARTIAL |
| LIL-005 | Lil_5 | परिभाषा | definition / invocation | — | PARTIAL |
| LIL-006 | Lil_6 | परिभाषा | definition / invocation | — | PARTIAL |
| LIL-007 | Lil_7 | परिभाषा | definition / invocation | — | PARTIAL |
| LIL-008 | Lil_8 | परिभाषा | definition / invocation | — | PARTIAL |
| LIL-009 | Lil_9 | संख्या | definition / invocation | — | PARTIAL |
| LIL-010 | Lil_10 | संख्या | definition / invocation | — | PARTIAL |
| LIL-011 | Lil_11 | संख्या | definition / invocation | — | PARTIAL |
| LIL-012 | Lil_12 | परिकर्म | mathematical rule | — | PARTIAL |
| LIL-013 | Lil_13 | परिकर्म | example / associated solution | — | PARTIAL |
| LIL-014 | Lil_14 | परिकर्म | mathematical rule | — | PARTIAL |
| LIL-015 | Lil_15 | परिकर्म | mathematical rule | — | PARTIAL |
| LIL-016 | Lil_16 | परिकर्म | mathematical rule | — | PARTIAL |
| LIL-017 | Lil_17 | परिकर्म | example / associated solution | — | PARTIAL |
| LIL-018 | Lil_18 | परिकर्म | mathematical rule | — | PARTIAL |
| LIL-019 | Lil_19 | परिकर्म | mathematical rule | — | PARTIAL |
| LIL-020 | Lil_20 | परिकर्म | mathematical rule | G001 | PARTIAL |
| LIL-021 | Lil_21 | परिकर्म | example / associated solution | — | PARTIAL |
| LIL-022 | Lil_22 | परिकर्म | mathematical rule | — | PARTIAL |
| LIL-023 | Lil_23 | परिकर्म | example / associated solution | — | PARTIAL |
| LIL-024 | Lil_24 | परिकर्म | mathematical rule | — | PARTIAL |
| LIL-025 | Lil_25 | परिकर्म | mathematical rule | — | PARTIAL |
| LIL-026 | Lil_26 | परिकर्म | mathematical rule | — | PARTIAL |
| LIL-027 | Lil_27 | परिकर्म | example / associated solution | — | PARTIAL |
| LIL-028 | Lil_28 | परिकर्म | mathematical rule | — | PARTIAL |
| LIL-029 | Lil_29 | परिकर्म | example / associated solution | — | PARTIAL |
| LIL-030 | Lil_30 | भिन्नपरिकर्म | mathematical rule | — | PARTIAL |
| LIL-031 | Lil_31 | भिन्नपरिकर्म | example / associated solution | — | PARTIAL |
| LIL-032 | Lil_32 | भिन्नपरिकर्म | mathematical rule | — | PARTIAL |
| LIL-033 | Lil_33 | भिन्नपरिकर्म | example / associated solution | — | PARTIAL |
| LIL-034 | Lil_34 | भिन्नपरिकर्म | mathematical rule | G002 | PARTIAL |
| LIL-035 | Lil_35 | भिन्नपरिकर्म | example / associated solution | — | PARTIAL |
| LIL-036 | Lil_36 | भिन्नपरिकर्म | example / associated solution | — | PARTIAL |
| LIL-037 | Lil_37 | भिन्नपरिकर्म | mathematical rule | — | PARTIAL |
| LIL-038 | Lil_38 | भिन्नपरिकर्म | example / associated solution | — | PARTIAL |
| LIL-039 | Lil_39 | भिन्नपरिकर्म | mathematical rule | — | PARTIAL |
| LIL-040 | Lil_40 | भिन्नपरिकर्म | example / associated solution | — | PARTIAL |
| LIL-041 | Lil_41 | भिन्नपरिकर्म | mathematical rule | — | PARTIAL |
| LIL-042 | Lil_42 | भिन्नपरिकर्म | example / associated solution | — | PARTIAL |
| LIL-043 | Lil_43 | भिन्नपरिकर्म | mathematical rule | — | PARTIAL |
| LIL-044 | Lil_44 | भिन्नपरिकर्म | example / associated solution | — | PARTIAL |
| LIL-045 | Lil_45 | शून्यपरिकर्म | mathematical rule | — | PARTIAL |
| LIL-046 | Lil_46 | शून्यपरिकर्म | mathematical rule | — | PARTIAL |
| LIL-047 | Lil_47 | शून्यपरिकर्म | example / associated solution | — | PARTIAL |
| LIL-048 | Lil_48 | व्यस्तविधि / इष्टकर्म | mathematical rule | G003 | PARTIAL |
| LIL-049 | Lil_49 | व्यस्तविधि / इष्टकर्म | mathematical rule | G003 | PARTIAL |
| LIL-050 | Lil_50 | व्यस्तविधि / इष्टकर्म | example / associated solution | — | PARTIAL |
| LIL-051 | Lil_51 | व्यस्तविधि / इष्टकर्म | mathematical rule | G004 | PARTIAL |
| LIL-052 | Lil_52 | व्यस्तविधि / इष्टकर्म | example / associated solution | — | PARTIAL |
| LIL-053 | Lil_53 | व्यस्तविधि / इष्टकर्म | example / associated solution | — | PARTIAL |
| LIL-054 | Lil_54 | व्यस्तविधि / इष्टकर्म | example / associated solution | — | PARTIAL |
| LIL-055 | Lil_55 | व्यस्तविधि / इष्टकर्म | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-056 | Lil_56 | संक्रमण / वर्गकर्म | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-057 | Lil_57 | संक्रमण / वर्गकर्म | example/problem observed; audit subparts | — | PENDING |
| LIL-058 | Lil_58 | संक्रमण / वर्गकर्म | classify rule/example/definition/closing in source audit | G005 | PARTIAL |
| LIL-059 | Lil_59 | संक्रमण / वर्गकर्म | example/problem observed; audit subparts | — | PENDING |
| LIL-060 | Lil_60 | संक्रमण / वर्गकर्म | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-061 | Lil_61 | संक्रमण / वर्गकर्म | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-062 | Lil_62 | संक्रमण / वर्गकर्म | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-063 | Lil_63 | संक्रमण / वर्गकर्म | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-064 | Lil_64 | संक्रमण / वर्गकर्म | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-065 | Lil_65 | मूलगुणक | classify rule/example/definition/closing in source audit | G006 | PARTIAL |
| LIL-066 | Lil_66 | मूलगुणक | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-067 | Lil_67 | मूलगुणक | example/problem observed; audit subparts | — | PENDING |
| LIL-068 | Lil_68 | मूलगुणक | example/problem observed; audit subparts | — | PENDING |
| LIL-069 | Lil_69 | मूलगुणक | example/problem observed; audit subparts | — | PENDING |
| LIL-070 | Lil_70 | मूलगुणक | example/problem observed; audit subparts | — | PENDING |
| LIL-071 | Lil_71 | मूलगुणक | example/problem observed; audit subparts | — | PENDING |
| LIL-072 | Lil_72 | मूलगुणक | example/problem observed; audit subparts | — | PENDING |
| LIL-073 | Lil_73 | त्रैराशिक / पञ्चराशिकादि | classify rule/example/definition/closing in source audit | G007 | PARTIAL |
| LIL-074 | Lil_74 | त्रैराशिक / पञ्चराशिकादि | example/problem observed; audit subparts | — | PENDING |
| LIL-075 | Lil_75 | त्रैराशिक / पञ्चराशिकादि | example/problem observed; audit subparts | — | PENDING |
| LIL-076 | Lil_76 | त्रैराशिक / पञ्चराशिकादि | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-077 | Lil_77 | त्रैराशिक / पञ्चराशिकादि | classify rule/example/definition/closing in source audit | G008 | PARTIAL |
| LIL-078 | Lil_78 | त्रैराशिक / पञ्चराशिकादि | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-079 | Lil_79 | त्रैराशिक / पञ्चराशिकादि | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-080 | Lil_80 | त्रैराशिक / पञ्चराशिकादि | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-081 | Lil_81 | त्रैराशिक / पञ्चराशिकादि | example/problem observed; audit subparts | — | PENDING |
| LIL-082 | Lil_82 | त्रैराशिक / पञ्चराशिकादि | classify rule/example/definition/closing in source audit | G009 | PARTIAL |
| LIL-083 | Lil_83 | त्रैराशिक / पञ्चराशिकादि | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-084 | Lil_84 | त्रैराशिक / पञ्चराशिकादि | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-085 | Lil_85 | त्रैराशिक / पञ्चराशिकादि | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-086 | Lil_86 | त्रैराशिक / पञ्चराशिकादि | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-087 | Lil_87 | त्रैराशिक / पञ्चराशिकादि | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-088 | Lil_88 | त्रैराशिक / पञ्चराशिकादि | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-089 | Lil_89 | त्रैराशिक / पञ्चराशिकादि | example/problem observed; audit subparts | — | PENDING |
| LIL-090 | Lil_90 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-091 | Lil_91 | मिश्रव्यवहार | example/problem observed; audit subparts | — | PENDING |
| LIL-092 | Lil_92 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-093 | Lil_93 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-094 | Lil_94 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | G010 | PARTIAL |
| LIL-095 | Lil_95 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-096 | Lil_96 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | G011 | PARTIAL |
| LIL-097 | Lil_97 | मिश्रव्यवहार | example/problem observed; audit subparts | — | PENDING |
| LIL-098 | Lil_98 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-099 | Lil_99 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-100 | Lil_100 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-101 | Lil_101 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-102 | Lil_102 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-103 | Lil_103 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-104 | Lil_104 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-105 | Lil_105 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-106 | Lil_106 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-107 | Lil_107 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-108 | Lil_108 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-109 | Lil_109 | मिश्रव्यवहार | example/problem observed; audit subparts | — | PENDING |
| LIL-110 | Lil_110 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | G012 | PARTIAL |
| LIL-111 | Lil_111 | मिश्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-112 | Lil_112 | छन्दश्चिति | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-113 | Lil_113 | छन्दश्चिति | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-114 | Lil_114 | छन्दश्चिति | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-115 | Lil_115 | छन्दश्चिति | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-116 | Lil_116 | छन्दश्चिति | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-117 | Lil_117 | श्रेढी | classify rule/example/definition/closing in source audit | G013 | PARTIAL |
| LIL-118 | Lil_118 | श्रेढी | example/problem observed; audit subparts | — | PENDING |
| LIL-119 | Lil_119 | श्रेढी | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-120 | Lil_120 | श्रेढी | example/problem observed; audit subparts | — | PENDING |
| LIL-121 | Lil_121 | श्रेढी | classify rule/example/definition/closing in source audit | G031 | PARTIAL |
| LIL-122 | Lil_122 | श्रेढी | example/problem observed; audit subparts | — | PENDING |
| LIL-123 | Lil_123 | श्रेढी | example/problem observed; audit subparts | — | PENDING |
| LIL-124 | Lil_124 | श्रेढी | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-125 | Lil_125 | श्रेढी | example/problem observed; audit subparts | — | PENDING |
| LIL-126 | Lil_126 | श्रेढी | classify rule/example/definition/closing in source audit | G032 | PARTIAL |
| LIL-127 | Lil_127 | श्रेढी | example/problem observed; audit subparts | — | PENDING |
| LIL-128 | Lil_128 | श्रेढी | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-129 | Lil_129 | श्रेढी | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-130 | Lil_130 | श्रेढी | classify rule/example/definition/closing in source audit | G033 | PARTIAL |
| LIL-131 | Lil_131 | श्रेढी | example/problem observed; audit subparts | — | PENDING |
| LIL-132 | Lil_132 | श्रेढी | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-133 | Lil_133 | श्रेढी | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-134 | Lil_134 | श्रेढी | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-135 | Lil_135 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-136 | Lil_136 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-137 | Lil_137 | क्षेत्रव्यवहार | example/problem observed; audit subparts | — | PENDING |
| LIL-138 | Lil_138 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-139 | Lil_139 | क्षेत्रव्यवहार | example/problem observed; audit subparts | — | PENDING |
| LIL-140 | Lil_140 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-141 | Lil_141 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-142 | Lil_142 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-143 | Lil_143 | क्षेत्रव्यवहार | example/problem observed; audit subparts | — | PENDING |
| LIL-144 | Lil_144 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-145 | Lil_145 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-146 | Lil_146 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-147 | Lil_147 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | G014 | PARTIAL |
| LIL-148 | Lil_148 | क्षेत्रव्यवहार | example/problem observed; audit subparts | — | PENDING |
| LIL-149 | Lil_149 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-150 | Lil_150 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-151 | Lil_151 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-152 | Lil_152 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-153 | Lil_153 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-154 | Lil_154 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-155 | Lil_155 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-156 | Lil_156 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-157 | Lil_157 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-158 | Lil_158 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-159 | Lil_159 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-160 | Lil_160 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-161 | Lil_161 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-162 | Lil_162 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-163 | Lil_163 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-164 | Lil_164 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-165 | Lil_165 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | G015 | PARTIAL |
| LIL-166 | Lil_166 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | G015 | PARTIAL |
| LIL-167 | Lil_167 | क्षेत्रव्यवहार | example/problem observed; audit subparts | — | PENDING |
| LIL-168 | Lil_168 | क्षेत्रव्यवहार | example/problem observed; audit subparts | — | PENDING |
| LIL-169 | Lil_169 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | G016 | PARTIAL |
| LIL-170 | Lil_170 | क्षेत्रव्यवहार | example/problem observed; audit subparts | — | PENDING |
| LIL-171 | Lil_171 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | G016 | PARTIAL |
| LIL-172 | Lil_172 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-173 | Lil_173 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-174 | Lil_174 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-175 | Lil_175 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PARTIAL |
| LIL-176 | Lil_176 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-177 | Lil_177 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-178 | Lil_178 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-179 | Lil_179 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-180 | Lil_180 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-181 | Lil_181 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-182 | Lil_182 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-183 | Lil_183 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-184 | Lil_184 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-185 | Lil_185 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-186 | Lil_186 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-187 | Lil_187 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-188 | Lil_188 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-189 | Lil_189 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-190 | Lil_190 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-191 | Lil_191 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-192 | Lil_192 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-193 | Lil_193 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-194 | Lil_194 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-195 | Lil_195 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-196 | Lil_196 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-197 | Lil_197 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-198 | Lil_198 | क्षेत्रव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-199 | Lil_199 | वृत्तव्यवहार | classify rule/example/definition/closing in source audit | G034 | PARTIAL |
| LIL-200 | Lil_200 | वृत्तव्यवहार | example/problem observed; audit subparts | — | PENDING |
| LIL-201 | Lil_201 | वृत्तव्यवहार | classify rule/example/definition/closing in source audit | G035 | PARTIAL |
| LIL-202 | Lil_202 | वृत्तव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-203 | Lil_203 | वृत्तव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-204 | Lil_204 | वृत्तव्यवहार | classify rule/example/definition/closing in source audit | G036, G037 | PARTIAL |
| LIL-205 | Lil_205 | वृत्तव्यवहार | example/problem observed; audit subparts | — | PENDING |
| LIL-206 | Lil_206 | वृत्तव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-207 | Lil_207 | वृत्तव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-208 | Lil_208 | वृत्तव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-209 | Lil_209 | वृत्तव्यवहार | example/problem observed; audit subparts | — | PENDING |
| LIL-210 | Lil_210 | वृत्तव्यवहार | classify rule/example/definition/closing in source audit | G017 | PARTIAL |
| LIL-211 | Lil_211 | वृत्तव्यवहार | example/problem observed; audit subparts | — | PENDING |
| LIL-212 | Lil_212 | वृत्तव्यवहार | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-213 | Lil_213 | वृत्तव्यवहार | example/problem observed; audit subparts | — | PENDING |
| LIL-214 | Lil_214 | खात | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-215 | Lil_215 | खात | example/problem observed; audit subparts | — | PENDING |
| LIL-216 | Lil_216 | खात | example/problem observed; audit subparts | — | PENDING |
| LIL-217 | Lil_217 | खात | classify rule/example/definition/closing in source audit | G018 | PARTIAL |
| LIL-218 | Lil_218 | खात | example/problem observed; audit subparts | — | PENDING |
| LIL-219 | Lil_219 | खात | example/problem observed; audit subparts | — | PENDING |
| LIL-220 | Lil_220 | चिति | classify rule/example/definition/closing in source audit | G038 | PARTIAL |
| LIL-221 | Lil_221 | चिति | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-222 | Lil_222 | चिति | example/problem observed; audit subparts | — | PENDING |
| LIL-223 | Lil_223 | क्रकच | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-224 | Lil_224 | क्रकच | example/problem observed; audit subparts | — | PENDING |
| LIL-225 | Lil_225 | क्रकच | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-226 | Lil_226 | क्रकच | example/problem observed; audit subparts | — | PENDING |
| LIL-227 | Lil_227 | राशि | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-228 | Lil_228 | राशि | example/problem observed; audit subparts | — | PENDING |
| LIL-229 | Lil_229 | राशि | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-230 | Lil_230 | राशि | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-231 | Lil_231 | राशि | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-232 | Lil_232 | छाया | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-233 | Lil_233 | छाया | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-234 | Lil_234 | छाया | classify rule/example/definition/closing in source audit | G019 | PARTIAL |
| LIL-235 | Lil_235 | छाया | example/problem observed; audit subparts | — | PENDING |
| LIL-236 | Lil_236 | छाया | classify rule/example/definition/closing in source audit | G020 | PARTIAL |
| LIL-237 | Lil_237 | छाया | example/problem observed; audit subparts | — | PENDING |
| LIL-238 | Lil_238 | छाया | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-239 | Lil_239 | छाया | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-240 | Lil_240 | छाया | example/problem observed; audit subparts | — | PENDING |
| LIL-241 | Lil_241 | छाया | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-242 | Lil_242 | कुट्टक | classify rule/example/definition/closing in source audit | G021 | PARTIAL |
| LIL-243 | Lil_243 | कुट्टक | classify rule/example/definition/closing in source audit | G022 | PARTIAL |
| LIL-244 | Lil_244 | कुट्टक | classify rule/example/definition/closing in source audit | G023 | PARTIAL |
| LIL-245 | Lil_245 | कुट्टक | classify rule/example/definition/closing in source audit | G024 | PARTIAL |
| LIL-246 | Lil_246 | कुट्टक | classify rule/example/definition/closing in source audit | G025 | PARTIAL |
| LIL-247 | Lil_247 | कुट्टक | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-248 | Lil_248 | कुट्टक | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-249 | Lil_249 | कुट्टक | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-250 | Lil_250 | कुट्टक | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-251 | Lil_251 | कुट्टक | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-252 | Lil_252 | कुट्टक | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-253 | Lil_253 | कुट्टक | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-254 | Lil_254 | कुट्टक | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-255 | Lil_255 | कुट्टक | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-256 | Lil_256 | कुट्टक | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-257 | Lil_257 | कुट्टक | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-258 | Lil_258 | कुट्टक | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-259 | Lil_259 | कुट्टक | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-260 | Lil_260 | कुट्टक | example/problem observed; audit subparts | — | PENDING |
| LIL-261 | Lil_261 | अङ्कपाश | classify rule/example/definition/closing in source audit | G026 | PARTIAL |
| LIL-262 | Lil_262 | अङ्कपाश | example/problem observed; audit subparts | — | PENDING |
| LIL-263 | Lil_263 | अङ्कपाश | example/problem observed; audit subparts | — | PENDING |
| LIL-264 | Lil_264 | अङ्कपाश | classify rule/example/definition/closing in source audit | G027 | PARTIAL |
| LIL-265 | Lil_265 | अङ्कपाश | example/problem observed; audit subparts | — | PENDING |
| LIL-266 | Lil_266 | अङ्कपाश | classify rule/example/definition/closing in source audit | G028 | PARTIAL |
| LIL-267 | Lil_267 | अङ्कपाश | example/problem observed; audit subparts | — | PENDING |
| LIL-268 | Lil_268 | अङ्कपाश | classify rule/example/definition/closing in source audit | G029 | PARTIAL |
| LIL-269 | Lil_269 | अङ्कपाश | classify rule/example/definition/closing in source audit | G030 | PARTIAL |
| LIL-270 | Lil_270 | अङ्कपाश | example/problem observed; audit subparts | — | PENDING |
| LIL-271 | Lil_271 | अङ्कपाश | classify rule/example/definition/closing in source audit | — | PENDING |
| LIL-272 | Lil_272 | ग्रन्थसमाप्ति | classify rule/example/definition/closing in source audit | — | PENDING |

## All 38 earlier passage groups

These entries preserve the original witness-local references and links; their candidate concordances require exact clause checking.

| ID | Local reference | Existing document | Numbered candidates | Status |
| --- | --- | --- | --- | --- |
| G001 | parikarma 9 | [वर्ग — square by chosen offset](../LILAVATI_STUDY.md#lil-study-parikarma-9) | 20 | PARTIAL |
| G002 | fractions 17–18 | [भागानुबन्ध / भागापवाह](../LILAVATI_STUDY.md#lil-study-fractions-17-18) | 34 | PARTIAL |
| G003 | reverse 23–24 | [व्यस्तविधि — inverse operations](../LILAVATI_STUDY.md#lil-study-reverse-23-24) | 48, 49 | PARTIAL |
| G004 | ishta 25 | [इष्टकर्म — chosen trial](../LILAVATI_STUDY.md#lil-study-ishta-25) | 51 | PARTIAL |
| G005 | sankramana 26 | [वर्गसंक्रमण — recover from differences](../LILAVATI_STUDY.md#lil-study-sankramana-26) | 58 | PARTIAL |
| G006 | mulagunaka 31 | [मूलगुणक — quantity and its root](../LILAVATI_STUDY.md#lil-study-mulagunaka-31) | 65 | PARTIAL |
| G007 | proportion 33 | [त्रैराशिक — three quantities](../LILAVATI_STUDY.md#lil-study-proportion-33) | 73 | PARTIAL |
| G008 | proportion 34 | [व्यस्तत्रैराशिक — inverse proportion](../LILAVATI_STUDY.md#lil-study-proportion-34) | 77 | PARTIAL |
| G009 | proportion 35 | [पञ्चराशिकादि — compound proportion](../LILAVATI_STUDY.md#lil-study-proportion-35) | 82 | PARTIAL |
| G010 | mishra unnumbered-after-36 | [प्रक्षेपक — proportional allocation](../LILAVATI_STUDY.md#lil-study-mishra-unnumbered-after-36) | 94 | PARTIAL |
| G011 | mishra 40 | [वापीपरिपूर्ति — simultaneous filling](../LILAVATI_STUDY.md#lil-study-mishra-40) | 96 | PARTIAL |
| G012 | suvarna 46 | [सुवर्ण — mixing two grades](../LILAVATI_STUDY.md#lil-study-suvarna-46) | 110 | PARTIAL |
| G013 | shredhi 50 | [सङ्कलितैक्य — sum of successive sums](../LILAVATI_STUDY.md#lil-study-shredhi-50) | 117 | PARTIAL |
| G014 | kshetra 7 | [जात्यत्रिभुज — construction of three sides](../LILAVATI_STUDY.md#lil-study-kshetra-7) | 147 | PARTIAL |
| G015 | kshetra 16–17 | [आबाधा / लम्ब — triangle measurement](../LILAVATI_STUDY.md#lil-study-kshetra-16-17) | 165, 166 | PARTIAL |
| G016 | kshetra 18–19 | [चतुर्भुज — limit of side-only area rules](../LILAVATI_STUDY.md#lil-study-kshetra-18-19) | 169, 171 | PARTIAL |
| G017 | kshetra 47 (arc rule) | [स्थूलजीवा — direct approximate chord](../LILAVATI_STUDY.md#lil-study-kshetra-47-arc-rule) | 210 | PARTIAL |
| G018 | khata 50–51 | [खात — excavation and pointed volume](../LILAVATI_STUDY.md#lil-study-khata-50-51) | 217 | PARTIAL |
| G019 | chaya unnumbered-before-59 | [छाया — lamp shadow](../LILAVATI_STUDY.md#lil-study-chaya-unnumbered-before-59) | 234 | PARTIAL |
| G020 | chaya 59 | [दीपौच्च — recover lamp height](../LILAVATI_STUDY.md#lil-study-chaya-59) | 236 | PARTIAL |
| G021 | kuttaka 63 | [KUTTAKA](../ADVANCED_MATHEMATICS.md#advanced-lil-kuttaka-63) | 242 | PARTIAL |
| G022 | kuttaka 64 | [KUTTAKA](../ADVANCED_MATHEMATICS.md#advanced-lil-kuttaka-64) | 243 | PARTIAL |
| G023 | kuttaka 65 | [KUTTAKA](../ADVANCED_MATHEMATICS.md#advanced-lil-kuttaka-65) | 244 | PARTIAL |
| G024 | kuttaka 66 | [KUTTAKA](../ADVANCED_MATHEMATICS.md#advanced-lil-kuttaka-66) | 245 | PARTIAL |
| G025 | kuttaka 67 | [KUTTAKA](../ADVANCED_MATHEMATICS.md#advanced-lil-kuttaka-67) | 246 | PARTIAL |
| G026 | ankapasha 76 | [COMBINATORICS](../ADVANCED_MATHEMATICS.md#advanced-lil-ankapasha-76) | 261 | PARTIAL |
| G027 | ankapasha 77 | [COMBINATORICS](../ADVANCED_MATHEMATICS.md#advanced-lil-ankapasha-77) | 264 | PARTIAL |
| G028 | ankapasha unnumbered-before-78 | [COMBINATORICS](../ADVANCED_MATHEMATICS.md#advanced-lil-ankapasha-unnumbered-before-78) | 266 | PARTIAL |
| G029 | ankapasha 78 | [COMBINATORICS](../ADVANCED_MATHEMATICS.md#advanced-lil-ankapasha-78) | 268 | PARTIAL |
| G030 | ankapasha 79 | [COMBINATORICS](../ADVANCED_MATHEMATICS.md#advanced-lil-ankapasha-79) | 269 | PARTIAL |
| G031 | shredhi 52 | [LILAVATI_ADDITIONAL_MATH](../ADVANCED_MATHEMATICS.md#advanced-lil-shredhi-52) | 121 | PARTIAL |
| G032 | shredhi 53 | [LILAVATI_ADDITIONAL_MATH](../ADVANCED_MATHEMATICS.md#advanced-lil-shredhi-53) | 126 | PARTIAL |
| G033 | shredhi 55 | [LILAVATI_ADDITIONAL_MATH](../ADVANCED_MATHEMATICS.md#advanced-lil-shredhi-55) | 130 | PARTIAL |
| G034 | kshetra 39 | [LILAVATI_ADDITIONAL_MATH](../ADVANCED_MATHEMATICS.md#advanced-lil-kshetra-39) | 199 | PARTIAL |
| G035 | kshetra 40 | [LILAVATI_ADDITIONAL_MATH](../ADVANCED_MATHEMATICS.md#advanced-lil-kshetra-40) | 201 | PARTIAL |
| G036 | kshetra 42 | [LILAVATI_ADDITIONAL_MATH](../ADVANCED_MATHEMATICS.md#advanced-lil-kshetra-42) | 204 | PARTIAL |
| G037 | kshetra 43 | [LILAVATI_ADDITIONAL_MATH](../ADVANCED_MATHEMATICS.md#advanced-lil-kshetra-43) | 204 | PARTIAL |
| G038 | chiti 52 | [LILAVATI_ADDITIONAL_MATH](../ADVANCED_MATHEMATICS.md#advanced-lil-chiti-52) | 220 | PARTIAL |

## Original numerical example inventory (initial, not exhaustive)

Each example group and known subcase is independently tracked. Add missing examples during the locus-by-locus audit.

| ID | Parent | Example or subcase | Status |
| --- | --- | --- | --- |
| E-013-01 | LIL-013 | Addition and subtraction of listed quantities | PENDING |
| E-031-01 | LIL-031 | Common denominators: addition and subtraction | PENDING |
| E-033-01 | LIL-033 | Nested fractional gift | COMPLETE |
| E-035-01 | LIL-035 | Mixed unit with added or subtracted fraction | PENDING |
| E-050-01 | LIL-050 | Reverse operation problem | PENDING |
| E-057-01 | LIL-057 | Pair from sum 101 and difference 25 | PENDING |
| E-059-01 | LIL-059 | Pair from difference 8 and squared difference 400 | PENDING |
| E-067-01 | LIL-067 | Swan group, root-decrease problem | PENDING |
| E-068-01 | LIL-068 | Quantity plus nine roots equals 1240 | PENDING |
| E-069-01 | LIL-069 | Swan group with root and fractional remainder | PENDING |
| E-070-01 | LIL-070 | Arrow-count arithmetic problem | PENDING |
| E-071-01 | LIL-071 | Bee-group fractional/root problem | PENDING |
| E-072-01 | LIL-072 | Quantity with root and fractional increase | PENDING |
| E-074-01 | LIL-074 | Saffron proportional purchase | PENDING |
| E-075-01 | LIL-075 | Camphor proportional purchase | PENDING |
| E-081-01 | LIL-081 | Grain measure with altered vessel | PENDING |
| E-089-01 | LIL-089 | Exchange of mangoes and pomegranates | PENDING |
| E-091-01 | LIL-091 | Capital and interest from total | PENDING |
| E-097-01 | LIL-097 | Four streams filling a reservoir | PENDING |
| E-109-01 | LIL-109 | Gold alloy grade example | PENDING |
| E-118-01 | LIL-118 | Successive sums 1 through 9 | PENDING |
| E-120-01 | LIL-120 | Sums of squares and cubes 1 through 9 | PENDING |
| E-122-01 | LIL-122 | Fifteen-day gifts with increasing amount | PENDING |
| E-123-01 | LIL-123 | Progression: initial 7, increment 5, count 8 | PENDING |
| E-125-01 | LIL-125 | Recover first term of progression | PENDING |
| E-127-01 | LIL-127 | Recover common increment from journey | PENDING |
| E-131-01 | LIL-131 | Geometric doubling gift | PENDING |
| E-137-01 | LIL-137 | Triangle sides 3, 4, 5; recover each unknown | PENDING |
| E-139-01 | LIL-139 | Approximate root for equal legs 13/4 | PENDING |
| E-143-01 | LIL-143 | Multiple right triangles with base 12 | PENDING |
| E-148-01 | LIL-148 | Construct all three sides of a right triangle | PENDING |
| E-167-01 | LIL-167 | Triangle sides 13, 14, 15 | PENDING |
| E-168-01 | LIL-168 | Triangle with external perpendicular | PENDING |
| E-170-01 | LIL-170 | Quadrilateral comparison of area methods | PENDING |
| E-200-01 | LIL-200 | Diameter 7 and circumference 22; reverse calculation | PENDING |
| E-205-01 | LIL-205 | Diameter 10 and chord 6; find sagitta and inverse quantities | PENDING |
| E-209-01 | LIL-209 | Inscribed polygon sides with diameter 2000 | PENDING |
| E-211-01 | LIL-211 | Direct chord table using nine arcs | PENDING |
| E-213-01 | LIL-213 | Inverse arc examples | PENDING |
| E-215-01 | LIL-215 | Irregular excavation dimensions (continues at 216) | PENDING |
| E-218-01 | LIL-218 | Excavation top 10×12, bottom 5×6, depth 7 | PENDING |
| E-219-01 | LIL-219 | Pointed square and circular excavation | PENDING |
| E-222-01 | LIL-222 | Brick-count and courses example | PENDING |
| E-224-01 | LIL-224 | Lengthwise sawing | PENDING |
| E-226-01 | LIL-226 | Crosswise sawing | PENDING |
| E-228-01 | LIL-228 | Material-dependent grain heaps | PENDING |
| E-235-01 | LIL-235 | Lamp and gnomon shadow | PENDING |
| E-237-01 | LIL-237 | Recover lamp height | PENDING |
| E-240-01 | LIL-240 | Two-position shadow measurement | PENDING |
| E-260-01 | LIL-260 | Combined remainder procedure | PENDING |
| E-262-01 | LIL-262 | Distinct digits: three arrangements problems | PENDING |
| E-263-01 | LIL-263 | Arrangements of attributes | PENDING |
| E-265-01 | LIL-265 | Repeated digits: two problems | PENDING |
| E-267-01 | LIL-267 | Six distinct nonzero digits | PENDING |
| E-270-01 | LIL-270 | Five positive digits summing to 13 | PENDING |
| E-031-01-01 | E-031-01 | Addition of 3, 1/5, 1/3 | PENDING |
| E-031-01-02 | E-031-01 | Subtract 1/63 from 1/14 | PENDING |
| E-035-01-01 | E-035-01 | 2 increased by 1/4 | PENDING |
| E-035-01-02 | E-035-01 | 3 diminished by 1/4 | PENDING |
| E-137-01-01 | E-137-01 | Hypotenuse from two legs | PENDING |
| E-137-01-02 | E-137-01 | Perpendicular from base and hypotenuse | PENDING |
| E-137-01-03 | E-137-01 | Base from perpendicular and hypotenuse | PENDING |
| E-200-01-01 | E-200-01 | Circumference from diameter | PENDING |
| E-200-01-02 | E-200-01 | Diameter from circumference | PENDING |
| E-205-01-01 | E-205-01 | Sagitta from diameter and chord | PENDING |
| E-205-01-02 | E-205-01 | Chord from diameter and sagitta | PENDING |
| E-205-01-03 | E-205-01 | Diameter from chord and sagitta | PENDING |
| E-219-01-01 | E-219-01 | Square excavation | PENDING |
| E-219-01-02 | E-219-01 | Circular excavation | PENDING |
| E-228-01-01 | E-228-01 | Coarse grain | PENDING |
| E-228-01-02 | E-228-01 | Fine grain | PENDING |
| E-228-01-03 | E-228-01 | Bearded grain | PENDING |
| E-262-01-01 | E-262-01 | Digits 2 and 8 | PENDING |
| E-262-01-02 | E-262-01 | Digits 3, 9 and 8 | PENDING |
| E-262-01-03 | E-262-01 | Digits 2 through 9 | PENDING |
| E-263-01-01 | E-263-01 | Ten attributes | PENDING |
| E-263-01-02 | E-263-01 | Four attributes | PENDING |
| E-265-01-01 | E-265-01 | Digits 2,2,1,1 | PENDING |
| E-265-01-02 | E-265-01 | Digits 4,8,5,5,5 | PENDING |
| P2-013-01 | LIL-013 | Sum of the seven quantities | COMPLETE |
| P2-013-02 | LIL-013 | Subtract total from 10000 | COMPLETE |
| P2-017-01 | LIL-017 | Product | COMPLETE |
| P2-017-02 | LIL-017 | Additive split 4+8 | COMPLETE |
| P2-017-03 | LIL-017 | Factor split 4×3 | COMPLETE |
| P2-017-04 | LIL-017 | Place split 10+2 | COMPLETE |
| P2-017-05 | LIL-017 | Decreased multiplier 10+2 | COMPLETE |
| P2-017-06 | LIL-017 | Increased multiplier 20−8 | COMPLETE |
| P2-018-01 | LIL-018 | 1620/12 | COMPLETE |
| P2-018-02 | LIL-018 | 540/4 | COMPLETE |
| P2-018-03 | LIL-018 | 405/3 | COMPLETE |
| P2-021-01 | LIL-021 | Square of 9 | COMPLETE |
| P2-021-02 | LIL-021 | Square of 14 | COMPLETE |
| P2-021-03 | LIL-021 | Square of 297 | COMPLETE |
| P2-021-04 | LIL-021 | Square of 10005 | COMPLETE |
| P2-023-01 | LIL-023 | Root of 4 | COMPLETE |
| P2-023-02 | LIL-023 | Root of 9 | COMPLETE |
| P2-023-03 | LIL-023 | Root of 81 | COMPLETE |
| P2-023-04 | LIL-023 | Root of 196 | COMPLETE |
| P2-023-05 | LIL-023 | Root of 88209 | COMPLETE |
| P2-023-06 | LIL-023 | Root of 100100025 | COMPLETE |
| P2-027-01 | LIL-027 | Cube of 9 | COMPLETE |
| P2-027-02 | LIL-027 | Cube of 27 | COMPLETE |
| P2-027-03 | LIL-027 | Cube of 125 | COMPLETE |
| P2-029-01 | LIL-029 | Cube root of 729 | COMPLETE |
| P2-029-02 | LIL-029 | Cube root of 19683 | COMPLETE |
| P2-029-03 | LIL-029 | Cube root of 1953125 | COMPLETE |
| P2-031-01 | LIL-031 | Addition of 3, 1/5, 1/3 | COMPLETE |
| P2-031-02 | LIL-031 | Subtract 1/63 from 1/14 | COMPLETE |
| P2-035-01 | LIL-035 | 2 increased by 1/4 | COMPLETE |
| P2-035-02 | LIL-035 | 3 diminished by 1/4 | COMPLETE |
| P2-036-01 | LIL-036 | Quarter increased by third and half | COMPLETE |
| P2-036-02 | LIL-036 | Two thirds decreased by eighth and three sevenths | COMPLETE |
| P2-036-03 | LIL-036 | Half decreased by eighth and increased by nine sevenths | COMPLETE |
| P2-038-01 | LIL-038 | Combine the five shares | COMPLETE |
| P2-038-02 | LIL-038 | Subtract from three | COMPLETE |
| P2-040-01 | LIL-040 | Mixed fraction product | COMPLETE |
| P2-040-02 | LIL-040 | Half times third | COMPLETE |
| P2-042-01 | LIL-042 | Five divided by 7/3 | COMPLETE |
| P2-042-02 | LIL-042 | Sixth divided by third | COMPLETE |
| P2-044-01 | LIL-044 | Square of 7/2 | COMPLETE |
| P2-044-02 | LIL-044 | Square root | COMPLETE |
| P2-044-03 | LIL-044 | Cube of 7/2 | COMPLETE |
| P2-044-04 | LIL-044 | Cube root | COMPLETE |
| P2-047-01 | LIL-047 | Zero plus five | COMPLETE |
| P2-047-02 | LIL-047 | Square of zero | COMPLETE |
| P2-047-03 | LIL-047 | Square root of zero | COMPLETE |
| P2-047-04 | LIL-047 | Cube of zero | COMPLETE |
| P2-047-05 | LIL-047 | Cube root of zero | COMPLETE |
| P2-047-06 | LIL-047 | Five times zero | COMPLETE |
| P2-050-01 | LIL-050 | Inverse problem | COMPLETE |
| P2-052-01 | LIL-052 | Trial scale | COMPLETE |
| P2-053-01 | LIL-053 | Lotus allocation | COMPLETE |
| P2-054-01 | LIL-054 | Pilgrimage remainder | COMPLETE |
| Z47-1 | LIL-047 | Ten divided by zero: source symbol 10/0, not ordinary arithmetic | PARTIAL |
| Z47-2 | LIL-047 | Special zero-multiplier sequence: recorded result 14; full symbolic scope pending | PARTIAL |
| F-175-MS229-24 | LIL-175 | Leaf 24 trapezium and three constituent figures | PARTIAL |

## Additional inventory and manuscript gates

| ID | Task | Status |
| --- | --- | --- |
| X01 | Audit front matter and local-number-only units in W3 (including 9–10), distinguish source additions from root text | PARTIAL |
| X02 | Audit every associated prose block and unnumbered example/solution; split into unique child records by witness and locator | PARTIAL |
| X03 | Inventory every original figure, numerical layout and table; link image and source page/folio | PARTIAL |
| X04 | Full Sanskrit manuscript witness discovery and folio register; request readable images and record access outcomes | PARTIAL |
| X05 | Complete edition crosswalk W3, UoH, Āpaṭe 1937, Śarma 1975; record alternate half-verse and unnumbered numbering without harmonizing | PARTIAL |

| ID | Commentary | Author | Date / eligibility | Status |
| --- | --- | --- | --- | --- |
| C01 | कर्मप्रदीपिका | नारायण | composition date not verified; hold pending dating | PARTIAL |
| C02 | गणितामृतसागरी | गङ्गाधर | Śaka 1342 (~1420 CE), reported in Sanskrit bibliography; colophon not inspected; provisionally pre-1500; not authority until passage verified | PARTIAL |
| C03 | बुद्धिविलासिनी | गणेशदैवज्ञ | 1545 CE, colophon reported; hold 1500–1600 | PENDING |
| C04 | लीलावतीविवरण | unconfirmed identity in typed witness | not independently verified; hold | PENDING |
| C05 | क्रियाक्रमकरी | शङ्कर (and continuation attribution to verify) | Śaka 1482 (~1560 CE), reported joint commentary; precise layer dates not verified; 1500–1600 hold; no rule adopted | PARTIAL |

## Per-locus gates

- `root_transcription`
- `independent_witness_check`
- `padaccheda`
- `padartha`
- `anvaya_or_procedure`
- `translation`
- `detailed_meaning`
- `technical_terms`
- `formula_and_conditions`
- `proof_or_reasoning`
- `original_examples`
- `diagram_if_applicable`
- `native_algorithm`
- `documented_implementation`
- `tests_and_independent_validation`
- `early_commentary`
- `direct_manuscript`
- `variants`
- `associated_prose_audit`
- `independent_sanskrit_proofread`

The detailed gate matrix, evidence fields and candidate mappings are in [ledger.json](ledger.json) and [verse_ledger.csv](verse_ledger.csv).

## Source registry

- [LIL-W3](https://sa.wikisource.org/wiki/लीलावती_३): root Sanskrit electronic witness; local numbering restarts. 
- [LIL-UOH](https://sanskrit.uohyd.ac.in/Corpus/Typed-Texts/typed-books/lilavti2-5-09/lilavati.html): Sanskrit typed edition; second-half continuous numbering; later commentary excluded as authority. 
- [LIL-INDEX](https://tylergneill.github.io/gretil-mirror/gretil/corpustei/transformations/html/sa_bhAskara-lIlAvatI.htm): Sanskrit digital transcription of Āpaṭe 1937 and Śarma 1975 for locator numbering and provisional concordance only, not modern interpretation. T. Hayashi input; GRETIL 2020-07-31; CC BY-NC-SA 4.0; no full e-text redistributed
- [LIL-MS229-L24](https://wellcomecollection.org/works/y4bqrd3j): Directly viewed geometry leaf 24; matching diagram identified, text not fully transcribed. Wellcome Collection, CC BY 4.0, image L0031247.

## Update history

- 2026-11-26: Initialized ledger; carried forward 38 existing passage groups without marking any full textual research complete. No new direct folio or eligible commentary verification.
- 2026-11-26: Audited opening 54 reference slots; reproduced individual examples with exact arithmetic; added partial direct geometry manuscript evidence at LIL-175. No whole locus or milestone promoted to COMPLETE. Root capture gates and numerical subcase gates updated separately.
