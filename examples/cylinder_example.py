from hydrosize.cylinder import piston_area, annulus_area, extension_force, retraction_force, rod_velocity
from hydrosize.units import lmin_to_m3s, mm_to_m,  bar_to_pa
import math

D=mm_to_m(115)
d=mm_to_m(80)

p_cap_ext = bar_to_pa(343)
p_rod_ext = 0

p_cap_ret = 0
p_rod_ret = bar_to_pa(343)

Q=lmin_to_m3s(150)

A1=piston_area(D)
A2=annulus_area(D,d)

F_ext=extension_force(p_cap_ext,p_rod_ext, D, d)
F_ret=retraction_force(p_cap_ret, p_rod_ret, D, d)

v_ext=rod_velocity(Q,A1)
v_ret=rod_velocity(Q,A2)

print(f"Piston area: {A1*1e4:.2f} cm^2")
print(f"Annular area: {A2*1e4:.2f} cm^2")
print(f"Extension force: {F_ext:.2f} N")
print(f"Retraction force: {F_ret:.2f} N")
print(f"Extension velocity: {v_ext:.2f} m/s")
print(f"Retraction velocity: {v_ret:.2f} m/s")

