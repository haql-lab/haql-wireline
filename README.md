# haql-wireline — Petrophysical Evaluation from Well Logs

Compute reservoir properties from standard well log curves. Zero dependencies.

## Quick Start

```python
from haql_wireline import *

# Vsh from GR
vsh = vsh_larionov_new(gr=75, gr_min=15, gr_max=150)

# Porosity from density
phi = phi_density(rhob=2.35, rho_ma=2.65, rho_f=1.0)

# Water saturation (Archie)
sw = sw_archie(rw=0.05, rt=10, phi=phi, a=0.81, m=2.0, n=2.0)

# Permeability
k = perm_coates_sw(phi, sw)

# Net pay flag
is_pay = net_pay_flag(vsh, phi, sw)
```

## Functions

| Category | Function | Description |
|----------|----------|-------------|
| **Vsh** | `vsh_linear` | Linear GR index |
| | `vsh_larionov_old` | Tertiary/older rocks |
| | `vsh_larionov_new` | Younger rocks |
| | `vsh_clavier` | Clavier (1971) |
| | `vsh_steiber` | Steiber (1970) |
| **Porosity** | `phi_density` | Density porosity |
| | `phi_sonic_wyllie` | Wyllie time-average |
| | `phi_sonic_raymur` | Raymer-Hunt-Gardner |
| | `phi_neutron` | Neutron porosity |
| | `phi_average` | Average of multiple porosity tools |
| | `phi_effective` | Vsh-corrected effective porosity |
| **Sw** | `sw_archie` | Clean sand |
| | `sw_simandoux` | Shaly sand (Simandoux) |
| | `sw_indonesia` | Shaly sand (Indonesia) |
| | `sw_waxmansmits` | Shaly sand (Waxman-Smits) |
| **Perm** | `perm_timur` | Timur (1968) |
| | `perm_morris_biggs` | Morris-Biggs (1967) |
| | `perm_coates` | Coates free-fluid model |
| **Cutoffs** | `net_pay_flag` | Vsh/phi/Sw cutoff check |
| | `net_thickness` | Net pay thickness |

## Typical Cutoffs

| Parameter | Sandstone | Carbonate |
|-----------|-----------|-----------|
| Vsh max | 0.4-0.5 | 0.4-0.5 |
| Phi min | 0.06-0.10 | 0.03-0.06 |
| Sw max | 0.50-0.65 | 0.40-0.50 |

## Repository

```
haql-lab/haql-wireline
```

## License

MIT. See [LICENSE](LICENSE).
