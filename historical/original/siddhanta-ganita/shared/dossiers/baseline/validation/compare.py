"""Independent modern numerical validation; run python -m validation.compare.

The reference uses modern math.sin at radius 3438. It is a comparison,
not a production implementation. Integer kala sampling is not a proof
of continuous worst-case error. Geometric Decimal reconstruction is
separately compared to the reference and is not used to fit SS values.
No external ephemeris or observed astronomical positions are tested.
"""
import math
import json
from src import R, STEP, QUADRANT, jya
from src.profiles import SS_JYA
from src.geometry import geometric_table
from src.recurrence import recurrence_exact


def report():
    """Return reproducible error statistics in scaled ordinate units."""
    def reference(a):
        return R*math.sin(math.radians(a/60))
    node = max((abs(y-reference(n*STEP)),n) for n,y in enumerate(SS_JYA))
    sample = max((abs(float(jya(a))-reference(a)),a) for a in range(QUADRANT+1))
    geom = max(abs(float(y)-reference(n*STEP)) for n,y in enumerate(geometric_table()))
    endpoint = float(recurrence_exact()[-1])
    return {'radius':R,'node_count':25,'sample_count':5401,'node_max_error':node[0], 'node_max_index':node[1], 'sample_max_error':sample[0], 'sample_max_kala':sample[1], 'recurrence_endpoint':endpoint,'recurrence_shortfall':R-endpoint,'geometric_max_float_reference_error':geom}


if __name__ == '__main__':
    result = report()
    assert abs(result['node_max_error']-0.702167)<0.000001
    assert abs(result['sample_max_error']-1.689376)<0.000001
    assert result['node_max_index']==18 and result['sample_max_kala']==4614
    print(json.dumps(result,indent=2))
