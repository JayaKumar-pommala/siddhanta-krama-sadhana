# कालगणना — Time mathematics

[Research index](RESEARCH_INDEX.md) · [Complete Sanskrit anthology](SANSKRIT_VERSES.md) · [Formula register](../docs/FORMULAS.md)

**Evidence policy.** Original Sanskrit is primary. Pre-1500 Sanskrit commentary is supplementary when actually checked; uncertain and 1500–1600 dating is held, post-1600 is reference only. All derivations below distinguish the textual prescription from derived arithmetic and engineering. Figures are newly authored explanations, not manuscript illustrations. Modern comparisons are outside the native procedure.

**Primary loci:** [SS 1.10](SANSKRIT_VERSES.md#ss-1-10), [SS 1.11](SANSKRIT_VERSES.md#ss-1-11), [SS 1.12](SANSKRIT_VERSES.md#ss-1-12), [SS 1.13](SANSKRIT_VERSES.md#ss-1-13), [SS 1.28](SANSKRIT_VERSES.md#ss-1-28), [AB 1.6](SANSKRIT_VERSES.md#ab-1-6), [SS 1.34](SANSKRIT_VERSES.md#ss-1-34), [SS 1.35](SANSKRIT_VERSES.md#ss-1-35), [SS 1.36](SANSKRIT_VERSES.md#ss-1-36), [SS 1.37](SANSKRIT_VERSES.md#ss-1-37), [SS 1.38](SANSKRIT_VERSES.md#ss-1-38). See each linked मूलश्लोक for the full quotation, translation, lexical notes, working अन्वय or procedural sense and source status.

## Reckoning units

SS 1.10 distinguishes the calculable काल from the time that brings worlds to an end. Its computable subdivisions follow in 1.11–13. The unit hierarchy is exact as a set of ratios:

| Time measure | प्राण | Native relation |
|---|---:|---|
| प्राण | 1 | fundamental listed measurable unit |
| विनाडी | 6 | 6 प्राण |
| नाडी / नाडिका | 360 | 60 विनाडी |
| नाक्षत्र अहोरात्र | 21600 | 60 नाडी |
| 30 stellar cycles | 648000 | नाक्षत्र month measure |

SS 1.28 independently defines the angular scale: 60 विकला=1 कला, 60 कला=1 भाग, 30 भाग=1 राशि, 12 राशि=1 भगण. AB 1.6 explicitly states प्राणेन एति कलां भम्. Thus under uniform stellar rotation, the numerical count of प्राण corresponds to the increment in कला. A duration is not a geometric length, and an angular increment is not intrinsically a time duration. A rising sign does not necessarily traverse the horizon in 1800 प्राण: the local rising rule supplies its own duration.

![Native time and angular cycle](../assets/images/prana-kala.png)

## Month types and cycle counts

SS 1.12–13 distinguish सावन (successive solar risings), नाक्षत्र, ऐन्दव (तिथि-based), सौर (संक्रान्ति-based). SS 1.34–39 supply the following internally connected count system for the received profile:

| Quantity | Count per युग | Arithmetic source relation |
|---|---:|---|
| भोदया | 1582237828 | SS 1.34 |
| सूर्यभगण | 4320000 | SS 1.29 |
| भूमिसावनवासर | 1577917828 | 1582237828−4320000 |
| चन्द्रभगण | 57753336 | SS 1.30 |
| चान्द्रमास | 53433336 | 57753336−4320000 |
| रविमास | 51840000 | 12×4320000 |
| अधिमास | 1593336 | 53433336−51840000 |
| चान्द्र days | 1603000080 | 30×53433336 |
| तिथिक्षय | 25082252 | 1603000080−1577917828 |

The difference rules concern complete counts. They do not assign actual leap months or missing tithi to a civil date. This requires an elapsed-day calculation, phase and ingress procedures, and the applicable calendar convention. Keep model origin explicit. 

## Numerical and implementation example

3 नाडी = 180 विनाडी = 1080 प्राण. Under the explicitly stated stellar rotation relation, this is an unwrapped increment of 1080 कला. For the specified rising-time computation of SS 9.5, 720 प्राण / 60 = 12 कालांश. The latter is a conversion of the relevant computed interval, not a claim that every ecliptic interval of 720 कला rises in 720 प्राण.

[`src/prana.py`](../src/prana.py) implements duration/rotation mappings. [`src/units.py`](../src/units.py) keeps normalization explicit. The cycle counts and calendar derivation above are documented, not a new absolute calendar implementation. Any second or civil-clock conversion is a separate reference boundary with a supplied day duration; the native identities do not depend on it.
