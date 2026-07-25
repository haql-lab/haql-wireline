"""Net pay and cutoffs for reservoir flagging."""


def net_pay_flag(vsh: float, phi: float, sw: float,
                 vsh_max: float = 0.5, phi_min: float = 0.08,
                 sw_max: float = 0.65) -> bool:
    """Flag a depth point as net pay based on petrophysical cutoffs.

    Args:
        vsh: Volume of shale (fractional)
        phi: Porosity (fractional)
        sw: Water saturation (fractional)
        vsh_max: Maximum Vsh cutoff
        phi_min: Minimum porosity cutoff
        sw_max: Maximum Sw cutoff

    Returns True if all cutoffs are met.
    """
    return (vsh <= vsh_max and phi >= phi_min and sw <= sw_max)


def net_thickness(depths: list[float], flags: list[bool],
                  min_net: float = 2.0) -> float:
    """Compute net reservoir thickness from flagged intervals.

    Args:
        depths: Depth points (ft)
        flags: Net pay flags (bool)
        min_net: Minimum continuous thickness (ft)

    Returns cumulative net thickness.
    """
    total = 0.0
    current_run = 0.0
    for i in range(1, len(depths)):
        dz = abs(depths[i] - depths[i - 1])
        if flags[i] and flags[i - 1]:
            current_run += dz
        else:
            if current_run >= min_net:
                total += current_run
            current_run = 0.0
    if current_run >= min_net:
        total += current_run
    return total