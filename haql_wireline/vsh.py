"""Volume of shale (Vsh) from gamma ray and other clay indicators."""
import math


def vsh_linear(gr: float, gr_min: float, gr_max: float) -> float:
    """Linear Vsh from GR index. IGR = (GR - GR_min) / (GR_max - GR_min)"""
    igr = (gr - gr_min) / (gr_max - gr_min) if gr_max > gr_min else 0
    return max(0.0, min(1.0, igr))


def vsh_larionov_old(gr: float, gr_min: float, gr_max: float) -> float:
    """Larionov (1969) for Tertiary/older rocks. Vsh = 0.33 * (2^(2*IGR) - 1)"""
    igr = vsh_linear(gr, gr_min, gr_max)
    return max(0.0, min(1.0, 0.33 * (2 ** (2 * igr) - 1)))


def vsh_larionov_new(gr: float, gr_min: float, gr_max: float) -> float:
    """Larionov for younger rocks. Vsh = 0.083 * (2^(3.7*IGR) - 1)"""
    igr = vsh_linear(gr, gr_min, gr_max)
    return max(0.0, min(1.0, 0.083 * (2 ** (3.7 * igr) - 1)))


def vsh_clavier(gr: float, gr_min: float, gr_max: float) -> float:
    """Clavier (1971). Vsh = 1.7 - sqrt(3.38 - (IGR + 0.7)^2)"""
    igr = vsh_linear(gr, gr_min, gr_max)
    arg = 3.38 - (igr + 0.7) ** 2
    if arg < 0:
        return 1.0
    return max(0.0, min(1.0, 1.7 - math.sqrt(arg)))


def vsh_steiber(gr: float, gr_min: float, gr_max: float) -> float:
    """Steiber (1970). Vsh = IGR / (3 - 2*IGR)"""
    igr = vsh_linear(gr, gr_min, gr_max)
    return max(0.0, min(1.0, igr / (3 - 2 * igr)))