import pytest
import math
from hydrosize.cylinder import piston_area, annulus_area, retraction_force, extension_force, rod_velocity
from hydrosize.units import lmin_to_m3s, mm_to_m, bar_to_pa

D = mm_to_m(115)  # JS180 bore [m]
d = mm_to_m(80)   # JS180 rod [m]

p_cap_ext = bar_to_pa(343)
p_rod_ext = 0
p=bar_to_pa(343)

p_cap_ret = 0
p_rod_ret = bar_to_pa(343)

Q=lmin_to_m3s(150)

A1=piston_area(D)
A2=annulus_area(D,d)



def test_piston_area_js180():
    assert piston_area(D) == pytest.approx(1.0387e-2, rel=1e-3)

def test_annulus_area_js180():
    assert annulus_area(D,d)==pytest.approx(5.3603e-3, rel=1e-3)

def test_retraction_force_js180():
    assert retraction_force(p_cap_ret, p_rod_ret, D, d)==pytest.approx(1.8386e5 , rel=1e-3)

def test_extension_force_js180():
    assert extension_force(p_cap_ext, p_rod_ext, D, d)==pytest.approx(3.5627e5, rel=1e-3)

def test_extension_velocity_js180():
    assert rod_velocity(Q,A1)==pytest.approx(0.24069, rel=1e-3)

def test_retraction_velocity_js180():
    assert rod_velocity(Q,A2)==pytest.approx(0.46639, rel=1e-3)

def test_force_ratio_js180():
    assert extension_force(p_cap_ext, p_rod_ext, D, d)/retraction_force(p_cap_ret, p_rod_ret, D, d)==pytest.approx(A1/A2, rel=1e-3)


def test_equal_pressures_js180():
    assert extension_force(p,p, D,d)==pytest.approx(p * math.pi * d**2 / 4, rel=1e-3)


@pytest.mark.parametrize("D, d", [(0.08, 0.115), (0.1, 0.1)])
def test_rod_too_large(D,d):
    with pytest.raises(ValueError):
        annulus_area(D,d)   # rod larger than bore


@pytest.mark.parametrize("D", [-1e-9, -1e-6, -1e-3, -100, 0])
def test_piston_diameter_non_positive(D):
    with pytest.raises(ValueError):
        piston_area(D)


@pytest.mark.parametrize("d", [-1e-9, -1e-6, -1e-3, -100, 0])
def test_rod_diameter_non_positive(d):
    with pytest.raises(ValueError):
        annulus_area(D,d)