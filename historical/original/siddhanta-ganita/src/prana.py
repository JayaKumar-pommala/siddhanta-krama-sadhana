"""प्राण–कला rotational reckoning, not an absolute time-scale converter.

SS 1.11–12 defines 6 prāṇa per विनाडी, 60 विनाडी per नाडी and
60 नाडी per sidereal day. AB 1.6 directly relates stellar rotation to कला.
SS 9.5 converts a specified rising-time interval into कालांश by /60.
A time duration and angular increment remain dimensionally distinct.
UTC, UT1, TT, ΔT, time zones and observer-dependent rising times are
outside this module; they belong to an explicit time-mapping boundary.
"""
from .units import rational, Number, PRANA_PER_DAY

NOMINAL_DAY_SECONDS = 86400
ILLUSTRATIVE_SIDEREAL_DAY_SECONDS = '86164.0905'


def sidereal_prana_to_rotation_kala(prana: Number):
    """Uniform sidereal rotation: one prāṇa corresponds to one kala.

    Returns an unwrapped angular increment; does not describe Sun/Moon
    longitude motion or the nonuniform rising of ecliptic signs.
    """
    return rational(prana)


def rotation_kala_to_sidereal_prana(kala: Number):
    """Inverse of the uniform rotation mapping, preserving signed duration."""
    return rational(kala)


def prana_to_time_degrees(prana: Number):
    """SS 9.5: P/60 yields rotational time-degrees (कालांश)."""
    return rational(prana)/60


def prana_to_seconds(prana: Number, day_seconds: Number):
    """P * day_seconds / 21600; caller must specify a positive day model.

    86400 seconds is nominal civil scaling, not a sidereal day. The
    illustrative 86164.0905-second sidereal model is not epoch-specific.
    """
    day = rational(day_seconds)
    if day <= 0:
        raise ValueError('day duration must be positive')
    return rational(prana)*day/PRANA_PER_DAY


def seconds_to_prana(seconds: Number, day_seconds: Number):
    """Inverse duration conversion with the same explicit positive day model."""
    day = rational(day_seconds)
    if day <= 0:
        raise ValueError('day duration must be positive')
    return rational(seconds)*PRANA_PER_DAY/day
