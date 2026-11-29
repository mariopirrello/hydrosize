"""Positive-displacement pump: flow, torque, power and efficiencies"""

import math

def _check_efficiency(eta,name):
    """Raise ValueError if an efficiency is outside (0, 1]."""
    if not 0<eta<=1:
        raise ValueError(f"{name} not valid, must be in (0,1], got {eta}")

    
def _check_displacement(disp):
    """Raise ValueError if displacement is <0."""
    if disp<0:
        raise ValueError(f"Negative displacement not valid, must be >=0, got {disp}")


def _check_velocity(omega):
    """Raise ValueError if a velocity is <0."""   
    if omega<0:
        raise ValueError(f"Negative angular velocity not valid, must be >=0, got {omega}")

    
def _check_deltap(dp):
     """Raise ValueError if delta P is <0."""   
     if dp<0:
        raise ValueError(f"Delta P must be >=0, got {dp}")


def theoretical_flow(disp, omega):
    """Calculate the theoretical flow in m^3/s, omega in rad/s"""
    _check_displacement(disp)
    _check_velocity(omega)
    return disp*omega/(2*math.pi)


def actual_flow(disp, omega, eta_v=1.0):
    """Calculate the actual flow after volumetric efficiency in m^3/s, omega in rad/s"""
    _check_efficiency(eta_v, "eta_v")
    return theoretical_flow(disp, omega)*eta_v


def theoretical_torque(disp, dp):
     """Calculate the theoretical torque in N*m, displacement in m^3/rev, dp in Pa"""
     _check_displacement(disp)
     _check_deltap(dp)
     return disp*dp/(2*math.pi)


def actual_torque(disp, dp, eta_hm=1.0):
     """Calculate the actual torque in N*m with the hydromechanic efficiency, values with the same unit as the theoretical torque"""
     _check_efficiency(eta_hm, "eta_hm")
     return theoretical_torque(disp,dp)/eta_hm


def hydraulic_power(dp, flow):
     """Calculate the hydraulic power in W, Delta P in Pa, flow in m^3/s"""
     _check_deltap(dp)
     return dp*flow


def shaft_power(torque, omega):
     """Calculate the power at the shaft in W, omega in rad/s"""
     _check_velocity(omega)
     return torque*omega


     