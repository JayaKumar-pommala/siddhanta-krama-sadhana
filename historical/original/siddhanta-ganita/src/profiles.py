"""Immutable textual profiles and separately attributed numerical witnesses.

SS 2.17–22 gives direct क्रमज्या values; SS 2.23–27 gives उत्क्रमज्या.
AB Gītikāpāda 12 (AB1/AB2C numbering) gives 24 first differences. The
zero entry is a mathematical boundary, not an additional quoted numeral.
The canonical integers are never regenerated from modern trig or from
the drifting SS recurrence. See research/SANSKRIT_TRIGONOMETRY.md.
"""
from dataclasses import dataclass
from .units import R
from .numerals import AB_WORDS, decode_ab_word

SS_JYA = (0,225,449,671,890,1105,1315,1520,1719,1910,2093,2267,2431,2585,2728,2859,2978,3084,3177,3256,3321,3372,3409,3431,3438)
AB_DIFF = (225,224,222,219,215,210,205,199,191,183,174,164,154,143,131,119,106,93,79,65,51,37,22,7)
SS_VERSED = (0,7,29,66,117,182,261,354,460,579,710,853,1007,1171,1345,1528,1719,1918,2123,2333,2548,2767,2989,3213,3438)


def accumulate_differences(differences):
    """Return J[0]=0 and successive cumulative sums of integer increments."""
    values = [0]
    for delta in differences:
        if type(delta) is not int:
            raise TypeError('integer differences required')
        values.append(values[-1] + delta)
    return tuple(values)


AB_JYA = accumulate_differences(AB_DIFF)


@dataclass(frozen=True)
class TableProfile:
    """A validated, immutable 3438-radius, 225-kala-step profile.

    The inverse assumes strictly increasing nodes. Radius and grid are
    fixed in v1; arbitrary-radius tables require a different API. A custom
    profile is permitted only with explicit identifiers and provenance.
    Validation does not certify that a custom table is a textual witness.
    """
    identifier: str
    source: str
    values: tuple

    def __post_init__(self):
        if not isinstance(self.identifier, str) or not self.identifier.strip() or not isinstance(self.source, str) or not self.source.strip():
            raise ValueError('profile identifier and source required')
        if not isinstance(self.values, tuple) or len(self.values) != 25 or any(type(x) is not int for x in self.values):
            raise ValueError('expected 25 immutable integer nodes')
        if self.values[0] != 0 or self.values[-1] != R or any(a >= b for a,b in zip(self.values,self.values[1:])):
            raise ValueError('require strictly increasing nodes from 0 to 3438')

    @property
    def versed(self):
        """SS 2.22: V[n]=R−J[24−n], including mathematical zero."""
        return tuple(R-x for x in reversed(self.values))


SS = TableProfile('SS_TABLE_3438_V1', 'SS 2.17–22; interpolation 2.31–33', SS_JYA)
AB = TableProfile('AB_DIFF_3438_V1', 'AB Gītikāpāda 12 (AB1/AB2C); SS interpolation used as explicit engine policy', AB_JYA)
