import pytest
import math
from hydrosize.cylinder import area_pistone, area_anulare, forza_rientro, forza_uscita, velocita

D = 0.115   # alesaggio JS180 [m]
d = 0.080   # stelo JS180 [m]

p_fondo_usc = 343e5 
p_stelo_usc = 0
p=343e5

p_fondo_rie = 0
p_stelo_rie = 343e5

Q=150 / 60000

A1=area_pistone(D)
A2=area_anulare(D,d)



def test_area_pistone_js180():
    assert area_pistone(D) == pytest.approx(1.0387e-2, rel=1e-3)

def test_area_anulare_js180():
    assert area_anulare(D,d)==pytest.approx(5.3603e-3, rel=1e-3)

def test_forza_rientro_js180():
    assert forza_rientro(p_fondo_rie, p_stelo_rie, D, d)==pytest.approx(1.8386e5 , rel=1e-3)

def test_forza_uscita_js180():
    assert forza_uscita(p_fondo_usc, p_stelo_usc, D, d)==pytest.approx(3.5627e5, rel=1e-3)

def test_velocita_uscita_js180():
    assert velocita(Q,A1)==pytest.approx(0.24069, rel=1e-3)

def test_velocita_rientro_js180():
    assert velocita(Q,A2)==pytest.approx(0.46639, rel=1e-3)

def test_rapporto_forze_js180():
    assert forza_uscita(p_fondo_usc, p_stelo_usc, D, d)/forza_rientro(p_fondo_rie, p_stelo_rie, D, d)==pytest.approx(A1/A2, rel=1e-3)

def test_pressioni_uguali_usc_js180():
    assert forza_uscita(p_fondo_usc, p_stelo_usc, D, d)==pytest.approx(p_fondo_usc*A1, rel=1e-3)

def test_pressioni_uguali_rie_js180():
    assert forza_rientro(p_fondo_rie, p_stelo_rie, D, d)==pytest.approx(p_stelo_rie*A2, rel=1e-3)

def test_pressioni_js180():
    assert forza_uscita(p,p, D,d)==pytest.approx(p * math.pi * d**2 / 4, rel=1e-3)

def test_stelo_troppo_grande():
    with pytest.raises(ValueError):
        area_anulare(0.08, 0.115)   # stelo più grande dell'alesaggio