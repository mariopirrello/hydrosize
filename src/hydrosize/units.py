"""Conversions from technical units to SI units.

Project rule: calculations use SI units only.
These functions are only needed for data input and for printing results.
"""

import math

# --- Conversion constants (value of 1 technical unit in SI) ---
BAR = 1e5               # bar to Pa
MM=1e-3                  # mm to m
L_MIN = 1e-3 / 60       # L/min to m^3/s
CM3= 1e-6                # cm^3 to m^3


# --- Pressure ---
def bar_to_pa(p_bar):
    """Convert a pressure from bar to Pa."""
    return p_bar * BAR


def pa_to_bar(p_pa):
    """Convert a pressure from Pa to bar."""
    return p_pa / BAR

def mm_to_m(L_mm):
    """Convert a length from mm to m"""
    return L_mm * MM

def m_to_mm(L_m):
    """Convert a length from m to mm"""
    return L_m / MM

def lmin_to_m3s(Q_L):
    """Convert a flow rate from L/min to m^3/s"""
    return Q_L * L_MIN

def m3s_to_lmin(Q_m3_s):
    """Convert a flow rate from m^3/s to L/min"""
    return Q_m3_s / L_MIN

def cm3_to_m3(disp_cm3):
    """Convert a displacement from cm^3 to m^3"""
    return disp_cm3 * CM3

def m3_to_cm3(disp_m3):
    """Convert a displacement from m^3 to cm^3"""
    return disp_m3 / CM3

def rpm_to_rads(v_rpm):
    """Convert a rotational speed from rpm to rad/s"""
    return v_rpm * 2*math.pi/60

def rads_to_rpm(v_rads):
    """Convert a rotational speed from rad/s to rpm"""
    return v_rads * 60/(2*math.pi)
