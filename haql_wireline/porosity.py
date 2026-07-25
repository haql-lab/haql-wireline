"""Porosity from density, neutron, and sonic logs."""
import math


def phi_density(rhob: float, rho_ma: float, rho_f: float) -> float:
    """Density porosity (fractional). PHI_D = (rho_ma - rhob) / (rho_ma - rho_f)

    Args:
        rhob: Bulk density from log (g/cc)
        rho_ma: Matrix density (2.65 sandstone, 2.71 limestone, 2.87 dolomite)
        rho_f: Fluid density (1.0 fresh mud, 1.1 salt mud, 0.7 gas)
    """
    denom = rho_ma - rho_f
    if denom == 0:
        return 0.0
    return max(0.0, min(1.0, (rho_ma - rhob) / denom))


def phi_sonic_wyllie(dt: float, dt_ma: float, dt_f: float = 189.0) -> float:
    """Wyllie time-average porosity (fraction). PHI_S = (dt - dt_ma) / (dt_f - dt_ma)

    dt_f = 189 µs/ft for fresh water, 185 for salt water.

    Args:
        dt: Sonic transit time (µs/ft)
        dt_ma: Matrix transit time (55.6 ss, 47.6 ls, 43.5 dol)
        dt_f: Fluid transit time
    """
    denom = dt_f - dt_ma
    if denom == 0:
        return 0.0
    return max(0.0, min(1.0, (dt - dt_ma) / denom))


def phi_sonic_raymur(dt: float, dt_ma: float) -> float:
    """Raymer-Hunt-Gardner sonic porosity (fraction).
    PHI = 0.5 * (dt - dt_ma) / dt  for dt <= 1.7*dt_ma
    """
    if dt <= 1.7 * dt_ma:
        return max(0.0, 0.625 * (dt - dt_ma) / dt if dt > 0 else 0.0)
    # Compaction correction
    return max(0.0, min(0.5, 0.5 * (1 - dt_ma / dt)))


def phi_neutron(nphi: float) -> float:
    """Neutron porosity (fractional). Usually already in porosity units."""
    return max(-0.05, min(0.5, nphi / 100.0 if nphi > 1 else nphi))


def phi_average(phi_d: float, phi_n: float, phi_s: float = None) -> float:
    """Average porosity from multiple measurements."""
    vals = [v for v in [phi_d, phi_n, phi_s] if v is not None and v > 0]
    return sum(vals) / len(vals) if vals else 0.0


def phi_effective(phi_total: float, vsh: float) -> float:
    """Effective porosity: PHI_E = PHI_T * (1 - Vsh)"""
    return max(0.0, phi_total * (1 - vsh))