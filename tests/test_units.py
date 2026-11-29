import pytest
import math
from hydrosize.units import lmin_to_m3s, m3_to_cm3, pa_to_bar, bar_to_pa, mm_to_m, m_to_mm, m3s_to_lmin, cm3_to_m3, rads_to_rpm, rpm_to_rads

D=115 #mm
Q=250 #L/min
disp=224 #cm3/rev
P=330 #bar
n=1116 #rev/min



def test_lmin_to_m3s():
    assert lmin_to_m3s(Q)==pytest.approx(0.00416667, rel=1e-3)

def test_mm_to_m():
    assert mm_to_m(D)==pytest.approx(0.115, rel=1e-3)

def test_cm3_to_m3():
    assert cm3_to_m3(disp)==pytest.approx(0.000224, rel=1e-3)

def test_bar_to_pa():
    assert bar_to_pa(P)==pytest.approx(3.3e7, rel=1e-3)

def test_rpm_to_rads():
    assert rpm_to_rads(n)==pytest.approx(116.87, rel=1e-3)



def test_return_rpm_to_rads():
    assert rads_to_rpm(rpm_to_rads(n))==pytest.approx(1116, rel=1e-3)

def test_return_pa_bar():
    assert pa_to_bar(bar_to_pa(P))==pytest.approx(330, rel=1e-3)

def test_return_cm3_m3():
    assert m3_to_cm3(cm3_to_m3(disp))==pytest.approx(224, rel=1e-3)

def test_return_mm_m():
    assert m_to_mm(mm_to_m(D))==pytest.approx(115, rel=1e-3)

def test_return_lmin_m3s():
    assert m3s_to_lmin(lmin_to_m3s(Q))==pytest.approx(250, rel=1e-3)

def test_one_rev_per_second():
    assert rpm_to_rads(60) == pytest.approx(2 * math.pi)

