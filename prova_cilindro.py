from hydrosize.cylinder import area_pistone, area_anulare, forza_uscita, forza_rientro, velocita
import math

D=0.115
d=0.08

p_fondo_usc = 343e5
p_stelo_usc = 0

p_fondo_rie = 0
p_stelo_rie = 343e5

Q=150 / 60000

A1=area_pistone(D)
A2=area_anulare(D,d)

Fu=forza_uscita(p_fondo_usc,p_stelo_usc, D, d)
Fr=forza_rientro(p_fondo_rie, p_stelo_rie, D, d)

vu=velocita(Q,A1)
vr=velocita(Q,A2)

print(f"L'area del pistone è {A1*10**4:.2f} cm^2")
print(f"L'area anulare è {A2*10**4:.2f} cm^2")
print(f"la forza in uscita è {Fu:.2f} N")
print(f"la forza in rientro è {Fr:.2f} N")
print(f"la velocità in uscita è {vu:.2f} m/s")
print(f"la velocità in rientro è {vr:.2f} m/s")

assert math.isclose(A1, 1.0387e-2, rel_tol=1e-3)
assert math.isclose(A2, 5.3603e-3, rel_tol=1e-3)
assert math.isclose(Fr, 1.8386e5, rel_tol=1e-3)
assert math.isclose(Fu, 3.5627e5, rel_tol=1e-3)
assert math.isclose(vu, 0.24069, rel_tol=1e-3)
assert math.isclose(vr, 0.46639, rel_tol=1e-3)

