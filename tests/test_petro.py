"""Test petrophysical calculations."""
import sys
sys.path.insert(0, "/home/cakepc/Desktop/haql-wireline")
from haql_wireline import *
import math

passed = 0
total = 0

def check(name, actual, expected, tol=0.01):
    global passed, total
    total += 1
    ok = abs(actual - expected) <= tol
    if ok: passed += 1
    print(f"  {'✓' if ok else '✗'} {name}: {actual:.4f} (expected {expected:.4f})")

# Vsh
print("=== Vsh ===")
gr, gr_min, gr_max = 75, 15, 150
igr = (gr - gr_min) / (gr_max - gr_min)
check("Vsh linear", vsh_linear(gr, gr_min, gr_max), igr)
check("Vsh Larionov old", vsh_larionov_old(gr, gr_min, gr_max), 0.33*(2**(2*igr)-1))

# Porosity
print("\n=== Porosity ===")
check("Density porosity (ss)", phi_density(2.35, 2.65, 1.0), 0.1818)
check("Density porosity (ls)", phi_density(2.50, 2.71, 1.0), 0.1228)
check("Sonic Wyllie", phi_sonic_wyllie(85, 55.6, 189), (85-55.6)/(189-55.6))
check("Raymer-Hunt (13%)", phi_sonic_raymur(75, 55.6), 0.625*(75-55.6)/75)
check("Neutron porosity", phi_neutron(25), 0.25)
check("Effective porosity", phi_effective(0.25, 0.3), 0.175)

# Saturation
print("\n=== Saturation ===")
rw, rt, phi = 0.05, 10, 0.25
sw_a = sw_archie(rw, rt, phi)
check("Archie Sw", sw_a, (0.81*0.05/(phi**2*10))**(1/2))

# Permeability
print("\n=== Permeability ===")
check("Timur (phi=0.25, Swi=0.3)", perm_timur(0.25, 0.3), 0.136*0.25**4.4/0.3**2)

# Cutoffs
print("\n=== Cutoffs ===")
check("Net pay flag (good)", net_pay_flag(0.2, 0.15, 0.4), True)
check("Net pay flag (bad Vsh)", net_pay_flag(0.6, 0.15, 0.4), False)
check("Net pay flag (bad Sw)", net_pay_flag(0.2, 0.15, 0.7), False)

print(f"\n{passed}/{total} passed")