# गणनाविधिः — Native algorithm register

[Research index](RESEARCH_INDEX.md) · [Sanskrit anthology](SANSKRIT_VERSES.md) · [Formula register](../docs/FORMULAS.md) · [API](../docs/API.md)

## Data contracts and evidence

Use native कला for arcs, scaled circle lengths for J/K/V, प्राण or नाडी for durations, and the specified day or revolution counts for planetary motion. `Fraction` preserves rational calculations; `Decimal` square roots have declared precision. A numeric argument does not identify its unit. Select an immutable textual table profile before calculating; the AB profile uses the explicitly stated interpolation policy from SS. Never silently substitute a modern procedure or overwrite a witness. Inputs such as a selected latitude, apparent diameter, epoch or anomaly reference must be supplied by the caller or by a separately established native procedure.

## A01 — Tabular forward and inverse

**Loci:** [SS 2.29–33](SANSKRIT_VERSES.md#ss-2-29). [`src/jya.py`](../src/jya.py).

```text
forward(A):
  normalize A into one turn when full-circle output is requested
  determine quadrant, folded arc q, and sign
  if q == 5400: return sign * table[24]
  n, r := quotient and remainder of q / 225
  return sign * (table[n] + r * (table[n+1]-table[n])/225)

inverse(y):
  require abs(y) <= 3438
  choose principal sign and magnitude
  if magnitude == 3438: return sign * 5400
  choose n such that table[n] <= magnitude < table[n+1]
  return sign * (225*n + 225*(magnitude-table[n])/(table[n+1]-table[n]))
```

Signs are an explicit engine representation; the source's anomaly correction directions remain separate. The lower-level one-quadrant API rejects out-of-domain arcs. The versed table can be independently interpolated; K and V full-circle extensions use the complement relationships. Example forward(1440)=1397; inverse(1397)=1440. See [trigonometry](TRIGONOMETRY.md) for full tables and figures.

## A02 — Decode and reconstruct

**Loci:** [AB 1.2 and 1.12](SANSKRIT_VERSES.md#ab-1-2), [SS 2.15–22](SANSKRIT_VERSES.md#ss-2-15). [`src/numerals.py`](../src/numerals.py), [`src/profiles.py`](../src/profiles.py), [`src/recurrence.py`](../src/recurrence.py).

1. Parse one supported consonant cluster at a time; sum constituent consonant values. Multiply by the attached supported vowel factor (inherent अ or इ). Sum the resulting syllable groups to obtain an encoded difference.
2. Accumulate the 24 differences from J[0]=0. Verify integer, strictly increasing nodes and endpoint R=3438; retain the source identifier.
3. The separate recurrence initializes d=225 and J=225, repeatedly subtracts J/225 from d and adds the new d to J. Its result is research only and cannot construct a validated canonical table when the endpoint differs.
4. The SS word-numeral decodings are a curated register, not a universal implemented parser. Verify witness word forms separately; the 710 lexical compound remains an open reading.

## A03 — Exact-circle geometric reconstruction

**Loci:** [AB 2.9–11](SANSKRIT_VERSES.md#ab-2-9), [AB 2.17](SANSKRIT_VERSES.md#ab-2-17). [`src/geometry.py`](../src/geometry.py).

- Given sagitta V in [0,2R], form V(2R−V) and take its nonnegative square root. Given J in [−R,R], choose minor or major branch before computing the sagitta.
- For the derived half-arc construction, compute the positive square root of R(R−K)/2. The geometric table begins with J(1800)=R/2, halves three times to the 225-कला step and applies derived component composition. Use stated Decimal precision; do not round to the integer witness.
- Inputs outside geometric domain are rejected. See [circular geometry](CIRCULAR_GEOMETRY.md) for proofs and the two-sagitta illustration.

## A04 — Time-angle conversion

**Loci:** [SS 1.11–13](SANSKRIT_VERSES.md#ss-1-11), [SS 1.28](SANSKRIT_VERSES.md#ss-1-28), [AB 1.6](SANSKRIT_VERSES.md#ab-1-6), [SS 9.5](SANSKRIT_VERSES.md#ss-9-5). [`src/prana.py`](../src/prana.py), [`src/units.py`](../src/units.py).

Multiply विनाडी by 6, नाडी by 360, and cycles by 21600 to represent durations in प्राण. For the specified uniform rotation correspondence return the same numeric count in कला; do not normalize an elapsed increment unless explicitly requested. Divide a prescribed lagna interval in प्राण by 60 for कालांश. Any conversion to another time scale takes an explicit day duration and belongs to a separate reference boundary. Cycle month counts are documented in [time mathematics](TIME_MATHEMATICS.md), but per-date calendar assignment is not implemented.

## A05 — क्रान्ति and day-circle duration

**Loci:** [SS 2.28](SANSKRIT_VERSES.md#ss-2-28), [SS 2.60–63](SANSKRIT_VERSES.md#ss-2-60). [`src/declination.py`](../src/declination.py), [`src/astronomy_math.py`](../src/astronomy_math.py).

```text
Q := 1397*J(lambda)/3438
return inverse(Q)                        # prescribed zero-viksepa path

H := R - V(delta)
Q := R*J(phi)*J(delta)/(K(phi)*H)         # composed shadow relationship
C := inverse(Q)                         # ordinary in-domain case
return (A/2 + 2*C, A/2 - 2*C)
```

The signed direction and polar saturation are labelled engineering boundary rules. If the denominator vanishes and numerator also vanishes, the horizon condition is indeterminate. With an explicit A, reject inconsistent half-duration. SS 2.59's moving-body calculation is recorded but not implemented. See [spherical mathematics](SPHERICAL_MATHEMATICS.md).

## A06 — Shadow triangle and अक्ष

**Loci:** [SS 3.8](SANSKRIT_VERSES.md#ss-3-8), [SS 3.12–14](SANSKRIT_VERSES.md#ss-3-12), [SS 3.20–22](SANSKRIT_VERSES.md#ss-3-20). [`src/astronomy_math.py`](../src/astronomy_math.py).

1. Require positive gnomon and valid common length scale. H=√(g²+s²), with direction separate from magnitude.
2. For equinoctial noon, return (inverse(Rs/H), Rs/H, Rg/H) with signed shadow. For a supplied noon latitude and declination, construct z=φ−δ in the declared sign convention and return (gJ(z)/K(z),gR/K(z)) only for illuminated finite geometry.
3. The correction before SS 3.12 and the iterative solar correction in 3.20 are not implemented. Do not feed arbitrary off-noon measurements into the equinoctial solver.

## A07 — Rising periods and लग्न

**Loci:** [SS 3.43–48](SANSKRIT_VERSES.md#ss-3-43), [SS 9.5–9](SANSKRIT_VERSES.md#ss-9-5). [`src/astronomy_math.py`](../src/astronomy_math.py).

Given three signed चर increments c_i and reference e_i=(1670,1795,1935), build first=(e_i−c_i) and plus=(e_i+c_i). Join first, reverse(plus), plus, reverse(first). Require twelve positive durations summing to 21600. Local increments can be formed by composing the native declination and day/night procedures at the one-, two- and three-sign reference arcs. This is an explicitly derived composition.

For lagna traversal, map starting arc to elapsed cumulative time within the appropriate sign using its own rising period. Add signed elapsed प्राण, wrap by 21600, subtract full intervals until the residual belongs to the next sign, then scale the residual by 1800/period. Return the cyclic arc. A date and sunrise reference are not supplied by the API. For visibility, use the specified branch and a supplied lagna interval; compare with the threshold, preserving an equality state rather than claiming atmospheric visibility.

## A08 — Fixed eclipse and अवनति magnitudes

**Loci:** [SS 4.10–13](SANSKRIT_VERSES.md#ss-4-10), [SS 5.10–12](SANSKRIT_VERSES.md#ss-5-10). [`src/astronomy_math.py`](../src/astronomy_math.py).

```text
S := (a+b)/2; D := abs(a-b)/2; x := abs(viksepa)
require a,b,v > 0
if x > S: return no eclipse
outer := sqrt(S*S - x*x)*60/v
inner := sqrt(D*D - x*x)*60/v if x <= D else absent
grasp := min(a, S-x)
classify external tangency / partial / total / contained smaller
```

The classification and clipping are explicit geometric extensions; outputs are half-duration नाडी and linear grasp, not area. Return alternative अवनति magnitudes as (Xv/(15R), X/70, 49X/R) with no averaging. Dated conjunction, sign, लम्बन, apparent sizes and iterative contacts remain open. See [eclipse mathematics](ECLIPSE_MATHEMATICS.md).

## A09 — Mean ग्रह and मान्द magnitude

**Loci:** [SS 1.29–39](SANSKRIT_VERSES.md#ss-1-29), [SS 1.53–54](SANSKRIT_VERSES.md#ss-1-53), [SS 2.38–39](SANSKRIT_VERSES.md#ss-2-38).

From the selected profile, compute D=भोदया−सूर्यभगण. For body's count N, return (origin+21600 N d/D) modulo 21600; the reverse node uses negative N. Do not conflate mean बुध/शुक्र with their शीघ्र references. For a supplied anomaly A and periphery endpoints e,o, take j=abs(J(A)), p=e+(o−e)j/R, and return inverse(jp/360). No sign or correction order is selected. This is not a completed ग्रह engine. See [planetary mathematics](PLANETARY_MATHEMATICS.md).

## A10 — Instrument timing and geometrical projection

**Loci:** [SS 13.23](SANSKRIT_VERSES.md#ss-13-23), [SS 6.2–3](SANSKRIT_VERSES.md#ss-6-2), [SS 6.14–16](SANSKRIT_VERSES.md#ss-6-14).

The calibrated count of sinkings is returned as नाडी; physical water flow is not modeled. For projection, return fixed reference radius 49 अङ्गुल, scale×(a+b)/2, scale×a/2. The scale applies to the angular diameters, not to the already defined reference radius. To draw through three supplied points, solve the two equal-distance equations from the [मत्स्य proof](MATHEMATICAL_PROOFS.md#13-three-point-circle-construction). Reject duplicate or collinear points. No dated contact path or complete directional diagram is inferred.

## Cross-domain and publication gates

The code modules above have bounded unit contracts. Root-text coverage, direct handwritten witness verification, early commentary corroboration, algorithmic verification and a complete-domain milestone are independent acceptance gates. The [milestone ledger](../data/milestone_status.csv) retains partial/full-domain status; the expanded documentation is not a claim that all outstanding astronomical procedures are implemented. See [the checked numerical examples](NUMERICAL_EXAMPLES.md) and [`tests/`](../tests/).
