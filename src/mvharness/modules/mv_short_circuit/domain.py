"""Short-circuit currents of a radial network with the equivalent voltage source at the fault. Pure.

The supply impedance is ZQ = c Un / (sqrt(3) I''kQ), split by its R/X; every branch adds its series impedance; at each
bus Ik'' = c Un / (sqrt(3) |Zk|), ip = kappa sqrt(2) Ik'' with kappa = a + b exp(-e R/X) (AEA 90909-1, [67] and [68]),
and the line-to-line current is sqrt(3)/2 of the three-phase one (positive and negative sequence alike).
"""
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Bus:
    id: str
    r_ohm: float
    x_ohm: float


@dataclass(frozen=True)
class Level:
    bus: str
    r_ohm: float
    x_ohm: float
    r_x: float
    ik_max_ka: float
    kappa: float
    ip_ka: float
    ik_min_ka: float
    ik2_min_ka: float


def supply(voltage_kv, c, current_ka, r_x):
    """(R, X) in ohm of the supply that gives ``current_ka`` with the factor ``c``."""
    z = c * voltage_kv / (math.sqrt(3) * current_ka)
    x = z / math.sqrt(1 + r_x * r_x)
    return r_x * x, x


def buses(source, r_x, branches, voltage_kv, c, current_ka):
    """Every bus with its short-circuit impedance; ``branches`` are (from, to, r_ohm, x_ohm) in feeding order."""
    r, x = supply(voltage_kv, c, current_ka, r_x)
    found = {source: Bus(source, r, x)}
    for start, end, br, bx in branches:
        found[end] = Bus(end, found[start].r_ohm + br, found[start].x_ohm + bx)
    return found


def kappa(r_x, coefficients):
    return coefficients["constant"] + coefficients["factor"] * math.exp(-coefficients["exponent"] * r_x)


def current_ka(voltage_kv, c, r_ohm, x_ohm):
    return c * voltage_kv / (math.sqrt(3) * math.hypot(r_ohm, x_ohm))


def level(high, low, voltage_kv, c_max, c_min, coefficients):
    """The level of a bus: ``high`` and ``low`` are the same bus with the largest and the least supply."""
    ik_max, ik_min = current_ka(voltage_kv, c_max, high.r_ohm, high.x_ohm), current_ka(voltage_kv, c_min, low.r_ohm, low.x_ohm)
    r_x = high.r_ohm / high.x_ohm
    k = kappa(r_x, coefficients)
    return Level(high.id, high.r_ohm, high.x_ohm, r_x, ik_max, k, k * math.sqrt(2) * ik_max, ik_min, math.sqrt(3) / 2 * ik_min)
