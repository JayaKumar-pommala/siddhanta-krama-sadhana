# छेद्यक — Geometrical constructions and projection

[Research index](RESEARCH_INDEX.md) · [Complete Sanskrit anthology](SANSKRIT_VERSES.md) · [Formula register](../docs/FORMULAS.md)

**Evidence policy.** Original Sanskrit is primary. Pre-1500 Sanskrit commentary is supplementary when actually checked; uncertain and 1500–1600 dating is held, post-1600 is reference only. All derivations below distinguish the textual prescription from derived arithmetic and engineering. Figures are newly authored explanations, not manuscript illustrations. Modern comparisons are outside the native procedure.

**Primary loci:** [SS 6.1](SANSKRIT_VERSES.md#ss-6-1), [SS 6.2](SANSKRIT_VERSES.md#ss-6-2), [SS 6.3](SANSKRIT_VERSES.md#ss-6-3), [SS 6.14](SANSKRIT_VERSES.md#ss-6-14), [SS 6.15](SANSKRIT_VERSES.md#ss-6-15), [SS 6.16](SANSKRIT_VERSES.md#ss-6-16). See each linked मूलश्लोक for the full quotation, translation, lexical notes, working अन्वय or procedural sense and source status.

## Why a drawing is required

SS 6.1 presents छेद्यक as the means of clearly distinguishing eclipse configurations. A scalar duration cannot replace a diagram: position, extent, direction and path need a common construction. The selected implementation supports two explicit components of that work: reference circle radii and a circle through three supplied positions. The direction and contact construction as a whole remains incomplete.

## Three reference circles

SS 6.2–3 starts from a central बिन्दु on a prepared surface. The adopted radius reading for the first reference circle is सप्तवर्ग=49 अङ्गुल. The second circle, समास, uses half the sum of the two diameters, and the third uses half the obscured diameter. For a=30 and b=50, the three radii are 49,40,15 in the chosen drawing scale. At angular-to-drawing scale 2, the implemented radii are 49,80,30: the reference radius remains fixed. All circles share a center. Their interpretation is construction-related, not three physical astronomical bodies.

![Three reference circles](../assets/images/projection-circles.svg)

## मत्स्य construction through three points

SS 6.14 marks initial, middle and release-related positions. Verse 6.15 constructs two मत्स्य figures and extends the lines joining their मुख and पुच्छ. The intersection gives the center for the arc drawn in 6.16. In the geometric realization, equal-radius compass arcs about the two endpoints of each segment meet at two points. Because each intersection is equidistant from the segment endpoints, the line between the intersections is the perpendicular bisector. Two nonparallel bisectors meet at a unique center. Draw the circle through the supplied three points.

![Three points and two matsya constructions](../assets/images/matsya-construction.svg)

For P1=(0,1), P2=(1,0), P3=(0,−1), subtract the squared-distance equalities to obtain two linear equations; their intersection is (0,0) and radius squared=1. The code uses this equal-distance linear system as a derived arithmetic representation of the compass construction, not as an additional Sanskrit algorithm. Collinear or duplicate points are rejected. The three points must have been determined by the preceding native contact/वलन procedures; this solver does not locate them from a date.

**API:** [`src/astronomy_math.py`](../src/astronomy_math.py) `projection_circles`, `three_point_circle`. Full directional वलन, construction of contact positions and an actual eclipse drawing remain milestones.
