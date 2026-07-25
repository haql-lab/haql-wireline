"""Water saturation from resistivity logs: Archie, Simandoux, Indonesia, Waxman-Smits."""
import math


def sw_archie(rw: float, rt: float, phi: float,
              a: float = 0.81, m: float = 2.0, n: float = 2.0) -> float:
    """Archie's equation for clean sands.

    Sw^n = (a * Rw) / (phi^m * Rt)

    Args:
        rw: Formation water resistivity (ohm-m)
        rt: True formation resistivity from log (ohm-m)
        phi: Porosity (fractional)
        a: Tortuosity factor (0.62-1.0)
        m: Cementation exponent (1.8-2.2)
        n: Saturation exponent (1.8-2.2)
    """
    if rt <= 0 or phi <= 0:
        return 1.0
    sw = (a * rw / (phi ** m * rt)) ** (1 / n)
    return max(0.0, min(1.0, sw))


def sw_simandoux(rw: float, rt: float, phi: float, vsh: float,
                 a: float = 0.81, m: float = 2.0, n: float = 2.0) -> float:
    """Simandoux (1963) for shaly sands.

    1/Rt = phi^m * Sw^n / (a * Rw) + Vsh * Sw / Rsh
    """
    if rt <= 0 or phi <= 0:
        return 1.0
    rsh = max(rt, 1.0)  # Use Rt as Rsh estimate if none given
    a_val = phi ** m / (a * rw)
    b_val = vsh / rsh
    sw = (-b_val + math.sqrt(b_val ** 2 + 4 * a_val / rt)) / (2 * a_val)
    return max(0.0, min(1.0, sw ** (1 / n)))


def sw_indonesia(rw: float, rt: float, phi: float, vsh: float,
                 a: float = 0.81, m: float = 2.0, n: float = 2.0) -> float:
    """Indonesia (Poupon-Leveaux, 1971) for shaly sands.

    1/sqrt(Rt) = [phi^m/(a*Rw)]^(1/2) * Sw^(n/2) + Vsh^(1-Vsh/2) / sqrt(Rsh)
    """
    if rt <= 0 or phi <= 0:
        return 1.0
    rsh = max(rt * 2, 5.0)
    phi_term = math.sqrt(phi ** m / (a * rw))
    sh_term = vsh ** (1 - vsh / 2) / math.sqrt(rsh)
    rt_term = 1 / math.sqrt(rt)
    sw = ((rt_term - sh_term) / phi_term) ** (2 / n) if phi_term > 0 else 1.0
    return max(0.0, min(1.0, sw))


def sw_waxmansmits(rw: float, rt: float, phi: float, vsh: float,
                   cec: float = 0.3, qv: float = None,
                   b: float = None,
                   a: float = 0.81, m: float = 2.0, n: float = 2.0,
                   temp_f: float = 200.0) -> float:
    """Waxman-Smits (1968) for shaly sands with CEC correction.

    For full implementation, CEC or Qv is needed. Simplified version.
    """
    if qv is None:
        qv = cec * (1 - phi) / phi if phi > 0 else 0

    if b is None:
        # B = (-1.28 + 0.225 * T - 0.0004059 * T^2) / (1 + Rw^1.23 * (0.045 * T - 0.27))
        b = (-1.28 + 0.225 * temp_f - 0.0004059 * temp_f ** 2)
        b /= (1 + rw ** 1.23 * (0.045 * temp_f - 0.27))

    if rt <= 0 or phi <= 0:
        return 1.0

    c = a * rw / (phi ** m)
    sw = math.sqrt(c / (rt + b * qv * c) * (c / rt)) if rt > 0 else 1.0
    return max(0.0, min(1.0, sw ** (1 / n)))