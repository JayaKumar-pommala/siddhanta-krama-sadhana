"""Dependency-free CLI for reproducible native calculations.

Run `python -m src --help` from the repository root. Values
are passed as exact decimal/rational strings. Results include exact
fractions and a display decimal; the display is not a rounding policy.
The SS declination operation always uses SS, regardless of other profiles.
"""
import argparse
from decimal import Decimal, localcontext
from . import SS, AB, jya, koti_jya, utkrama_jya, inverse_jya, declination_ss
from .prana import prana_to_seconds, prana_to_time_degrees
from .units import degrees_to_kala


def main():
    """Parse a single operation, select a textual profile, print value/units."""
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('operation',choices=['jya','koti','versed','inverse','declination','seconds','time-degrees'])
    p.add_argument('value',help='exact integer, decimal or fraction')
    p.add_argument('--profile',choices=['SS','AB'],default='SS')
    p.add_argument('--degrees',action='store_true',help='angular input in degrees instead of kala')
    p.add_argument('--day-seconds',help='explicit day model for seconds operation')
    a = p.parse_args()
    angular = a.operation in {'jya','koti','versed','declination'}
    if a.degrees and not angular:
        p.error('--degrees is only valid for angular inputs')
    if a.day_seconds is not None and a.operation != 'seconds':
        p.error('--day-seconds is only valid for seconds')
    if a.profile == 'AB' and a.operation not in {'jya','koti','versed','inverse'}:
        p.error('AB profile applies only to table operations')
    profile = SS if a.profile == 'SS' else AB
    try:
        value = degrees_to_kala(a.value) if a.degrees else a.value
        if a.operation in {'jya','koti','versed','inverse'}:
            result = {'jya':jya,'koti':koti_jya,'versed':utkrama_jya,'inverse':inverse_jya}[a.operation](value,profile)
            unit = 'kala' if a.operation == 'inverse' else 'scaled_ordinate'
            provenance = profile.identifier
        elif a.operation == 'declination':
            result,unit,provenance = declination_ss(value),'kala','SS.2.28 / '+SS.identifier
        elif a.operation == 'seconds':
            if a.day_seconds is None:
                p.error('seconds requires --day-seconds')
            result,unit,provenance = prana_to_seconds(value,a.day_seconds),'seconds','explicit day model: '+a.day_seconds
        else:
            result,unit,provenance = prana_to_time_degrees(value),'rotational degrees','SS.9.5'
        with localcontext() as ctx:
            ctx.prec=18
            decimal = Decimal(result.numerator)/Decimal(result.denominator)
        print(f'{result} {unit} (decimal: {decimal}); {provenance}')
    except (ValueError,TypeError) as exc:
        p.error(str(exc))


if __name__ == '__main__':
    main()
