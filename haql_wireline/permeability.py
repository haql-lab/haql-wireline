"""Permeability estimation from logs: Timur, Morris-Biggs, Coates."""
import math


def perm_timur(phi: float, swi: float) -> float:
    """Timur (1968). k = 0.136 * phi^4.4 / Swi^2

    phi: Fractional porosity
    swi: Irreducible water saturation (fractional)
    Returns permeability in md.
    """
    if phi <= 0 or swi <= 0:
        return 0.0
    return 0.136 * phi ** 4.4 / (swi ** 2)


def perm_morris_biggs(phi: float, swi: float) -> float:
    """Morris-Biggs (1967), modified for gas. k = C * phi^3 * (1-Swi)^2

    C: 62500 for oil, 42500 for gas
    """
    return 62500 * phi ** 3 * (1 - swi) ** 2


def perm_coates(phi: float, ff: float, c: float = 25000) -> float:
    """Coates free-fluid model. k = (C * phi^4 * FFI^2 / BVI)

    phi: Porosity (fractional)
    ff: Free fluid index (fractional), FFI = phi * (1-Swi)
    c: Constant (25000-40000)
    """
    bvi = phi - ff
    if bvi <= 0:
        return c * phi ** 4 * 10  # if no bound water, use large BVI term
    return c * phi ** 4 * (ff / bvi) ** 2


def perm_coates_sw(phi: float, sw: float, c: float = 25000) -> float:
    """Coates from Sw. k = (C * phi^4 * (1-Sw)^2 / Sw^2)"""
    if sw <= 0 or sw >= 1 or phi <= 0:
        return 0.0
    return c * phi ** 4 * ((1 - sw) / sw) ** 2