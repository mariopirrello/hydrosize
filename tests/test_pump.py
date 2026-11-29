"""test to validate the physical validity of the functions"""

import pytest
import math
from hydrosize.pump import  theoretical_flow, actual_flow, theoretical_torque, actual_torque, hydraulic_power, shaft_power
from hydrosize.units import cm3_to_m3, rpm_to_rads, bar_to_pa, lmin_to_m3s

DISP = cm3_to_m3(224)        # thesis pump
OMEGA = rpm_to_rads(1116)    # thesis rpm
DP = bar_to_pa(130)          # working pressure from the thesis
ETA_V = 0.95                 # assumed
ETA_HM = 0.92                # assumed
OMEGA2=rpm_to_rads(2000)
FLOW = actual_flow(DISP, OMEGA, eta_v=ETA_V)          # ≈ 3,958·10⁻³ m³/s
TORQUE = actual_torque(DISP, DP, eta_hm=ETA_HM)       # ≈ 503,8 N·m

def test_theoretical_flow():
    assert theoretical_flow(DISP, OMEGA)==pytest.approx(4.1664e-3, rel=1e-3)


def test_actual_flow():
    assert actual_flow(DISP, OMEGA, ETA_V)==pytest.approx(3.9581e-3, rel=1e-3)


def test_theoretical_torque():
    assert theoretical_torque(DISP, DP)==pytest.approx(463.46, rel=1e-3)


def test_actual_torque():
    assert actual_torque(DISP, DP, ETA_HM)==pytest.approx(503.76, rel=1e-3)


def test_energy_conservation():
    p_hyd=hydraulic_power(DP, actual_flow(DISP,OMEGA))
    p_sha=shaft_power(actual_torque(DISP, DP), OMEGA)
    assert p_hyd==pytest.approx(p_sha, rel=1e-3)


def test_total_efficiency():
    p_ratio=hydraulic_power(DP, actual_flow(DISP, OMEGA, ETA_V))/shaft_power(actual_torque(DISP, DP, ETA_HM),OMEGA)
    eta_t=ETA_HM*ETA_V
    assert p_ratio==pytest.approx(eta_t, rel=1e-3)


@pytest.mark.parametrize("eta", [0, -0.5, 1.2])
def test_actual_flow_rejects_invalid_eta(eta):
    with pytest.raises(ValueError):
        actual_flow(DISP, OMEGA, eta_v=eta)


@pytest.mark.parametrize("eta",[0, 1.2, -0.5])
def test_actual_torque_rejects_invalid_eta(eta):
    with pytest.raises(ValueError):
        actual_torque(DISP, DP, eta_hm=eta)


@pytest.mark.parametrize("omega", [-1e-9, -1e-6, -1e-3, -100])
def test_theoretical_flow_invalid_velocity(omega):
    with pytest.raises(ValueError):
        theoretical_flow(DISP, omega)


@pytest.mark.parametrize("disp", [-1e-9, -1e-6, -1e-3, -100])
def test_theoretical_flow_invalid_displacement(disp):
    with pytest.raises(ValueError):
        theoretical_flow(disp, OMEGA)


@pytest.mark.parametrize("dp", [-1e-9, -1e-6, -1e-3, -100])
def test_theoretical_torque_invalid_deltap(dp):
    with pytest.raises(ValueError):
        theoretical_torque(DISP, dp)


@pytest.mark.parametrize("eta", [1.0, 0.95])
def test_actual_flow_accepts_valid_eta(eta):
    q = actual_flow(DISP, OMEGA, eta_v=eta)
    assert q == pytest.approx(eta * theoretical_flow(DISP, OMEGA))


@pytest.mark.parametrize("eta", [1.0, 0.95])
def test_actual_torque_accepts_valid_eta(eta):
    torque = actual_torque(DISP, DP, eta_hm=eta)
    assert torque == pytest.approx(theoretical_torque(DISP, DP)/eta)


def test_theoretical_flow_zero_displacement():
    assert theoretical_flow(0, OMEGA) == 0


def test_theoretical_flow_zero_velocity():
    assert theoretical_flow(DISP, 0) == 0


def test_theoretical_torque_zero_deltap():
    assert theoretical_torque(DISP, 0) == 0


@pytest.mark.parametrize("omega",[rpm_to_rads(1116), rpm_to_rads(2000)])
def test_no_dependence_velocity(omega):
    pw=hydraulic_power(DP, theoretical_flow(DISP, omega))/omega
    tt=theoretical_torque(DISP, DP)
    assert pw==pytest.approx(tt, rel=1e-3)

@pytest.mark.parametrize("dp", [-1e-9, -1e-6, -1e-3, -100])
def test_hydraulic_power_rejects_negative_deltap(dp):
    with pytest.raises(ValueError):
        hydraulic_power(dp, FLOW )


@pytest.mark.parametrize("omega", [-1e-9, -1e-6, -1e-3, -100])
def test_shaft_power_rejects_negative_velocity(omega):
    with pytest.raises(ValueError):
        shaft_power(TORQUE, omega)




