"""Siddhanta Ganita v1: source-profiled native astronomical arithmetic.

Public API uses exact rational values except explicitly labelled Decimal
geometry. See the linked Sanskrit dossier for verse evidence and limits.
No external ephemeris or modern trigonometric function is imported here.
"""
from .units import R, STEP, QUADRANT, TURN, degrees_to_kala, kala_to_degrees
from .profiles import SS, AB, TableProfile
from .jya import jya, koti_jya, utkrama_jya, inverse_jya, quadrant_lookup
from .declination import declination_ss
from .prana import prana_to_seconds, sidereal_prana_to_rotation_kala

__version__ = '1.0.0'
