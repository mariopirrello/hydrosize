"""Double-acting single-rod cylinder: areas, forces, velocities."""

import math

def piston_area(D):
    """Cylinder cap-side (full-bore) area [m^2].

    D: bore diameter [m]
    """
    return math.pi * D**2 / 4

def annulus_area(D,d):
    """Rod-side (annular) area [m^2].

    D: bore diameter [m]
    d: rod diameter [m]
    """
    if d >= D:
        raise ValueError("The rod diameter must be smaller than the bore diameter")
    return piston_area(D)-(math.pi*d**2/4)

def extension_force(p_cap, p_rod, D, d):
    """Force during rod extension [N]"""
    return p_cap*piston_area(D)-p_rod*annulus_area(D,d)

def retraction_force(p_cap, p_rod, D,d):
    """Force during rod retraction [N]"""

    return p_rod*annulus_area(D,d)-p_cap*piston_area(D)

def rod_velocity(Q,A):
    """Compute rod velocity [m/s]"""

    return Q/A
