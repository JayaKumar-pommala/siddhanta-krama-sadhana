# यन्त्राणि — Astronomical instrument mathematics

[Research index](RESEARCH_INDEX.md) · [Complete Sanskrit anthology](SANSKRIT_VERSES.md) · [Formula register](../docs/FORMULAS.md)

**Evidence policy.** Original Sanskrit is primary. Pre-1500 Sanskrit commentary is supplementary when actually checked; uncertain and 1500–1600 dating is held, post-1600 is reference only. All derivations below distinguish the textual prescription from derived arithmetic and engineering. Figures are newly authored explanations, not manuscript illustrations. Modern comparisons are outside the native procedure.

**Primary loci:** [SS 13.3](SANSKRIT_VERSES.md#ss-13-3), [SS 13.4](SANSKRIT_VERSES.md#ss-13-4), [SS 13.5](SANSKRIT_VERSES.md#ss-13-5), [SS 13.6](SANSKRIT_VERSES.md#ss-13-6), [SS 13.7](SANSKRIT_VERSES.md#ss-13-7), [SS 13.8](SANSKRIT_VERSES.md#ss-13-8), [SS 13.9](SANSKRIT_VERSES.md#ss-13-9), [SS 13.10](SANSKRIT_VERSES.md#ss-13-10), [SS 13.11](SANSKRIT_VERSES.md#ss-13-11), [SS 13.12](SANSKRIT_VERSES.md#ss-13-12), [SS 13.13](SANSKRIT_VERSES.md#ss-13-13), [SS 13.14](SANSKRIT_VERSES.md#ss-13-14), [SS 13.15](SANSKRIT_VERSES.md#ss-13-15), [SS 13.23](SANSKRIT_VERSES.md#ss-13-23). See each linked मूलश्लोक for the full quotation, translation, lexical notes, working अन्वय or procedural sense and source status.

## गोलयन्त्र construction inventory

SS 13.3–15 prescribes a staged physical arrangement of a terrestrial and stellar sphere. The source distinguishes the initially chosen wooden globe, the axis, supporting circles, equinoctial ring, sign-related rings, named star-related rings, inclined solar circle, displaced paths and local horizon. These are component requirements, not a finished modern CAD drawing. Preserve मूल terminology and the chosen scale. The verse about half of the degrees of the turn (13.5) requires the full construction and commentary before freezing a physical radius/diameter interpretation.

![Schematic sphere and reference ring system](../assets/images/sphere-rings.svg)

| Text loci | Construction task | Acceptance requirement |
|---|---|---|
| 13.3–4 | पृथिवीगोल, axial दण्ड, आधारकक्षा and वैषुवती कक्षा | chosen scale and centered axis |
| 13.5–7 | measures, क्रान्ति/विक्षेप offsets and sign-ring groupings | verify dimension semantics and order |
| 13.8–9 | named stellar ring references | source-defined positions, not inferred modern identifications |
| 13.10–11 | विषुव, अयन and oblique constructions | check marks and the actual geometry of तिर्यग्ज्या |
| 13.12–13 | क्रान्तिकक्षा and अपमण्डल, horizon crossings | independent path and node/latitude model |
| 13.14–15 | named मध्य, अन्त्या, चरदल and local horizon | derive lengths from the preceding source context |

The figure gives the relationship of a few reference planes, not exact placement or number of all rings. SVG ellipse orientation is illustration notation only; no angle or scale is adopted from the drawing as a production parameter. A physical build needs a text-derived dimension ledger, tolerances, assembly and observation tests. None is asserted complete.

## कपालक timing device

SS 13.23 describes a copper vessel with a hole beneath it placed in clean water, with sixty sinkings in one अहोरात्र. Under that calibration, one sinking corresponds to one नाडी. Five complete sinkings give five नाडी or 1800 प्राण within the unit scheme. The text does not specify hole diameter, fluid flow, vessel volume or dependence on water conditions; those are unresolved physical design quantities, not arbitrary inputs to a source-based formula.

![Water vessel timing schematic](../assets/images/water-clock.svg)

[`src/astronomy_math.py`](../src/astronomy_math.py) implements `water_clock_nadi`, which returns a calibrated count-to-duration relation only. Instrument construction and physical testing remain open. The [early manuscript registry](collation/MANUSCRIPT_COLLATION.md) lists historical witnesses that may provide further geometric explanations, without invented folio transcriptions.
