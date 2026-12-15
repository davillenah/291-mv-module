"""The radial network: supply point, voltage factors and the branches in feeding order. Every value is declared by the
project; kappa comes from the standard the project names."""
from dataclasses import dataclass

from mvharness.core.errors import ParameterError
from mvharness.core.parameters import ParameterReader

TABLE = "peak-factor"
STANDARDS = ("aea-90909-1",)


@dataclass(frozen=True)
class Branch:
    start: str
    end: str
    kind: str
    r_ohm: float
    x_ohm: float
    length_km: float
    parallel: int


@dataclass(frozen=True)
class Parameters:
    standard: str
    voltage_kv: float
    c_max: float
    c_min: float
    c_source: str
    source: str
    current_max_ka: float
    current_min_ka: float
    source_r_x: float
    branches: tuple
    coefficients: dict
    accurate_r_x: float
    pages: tuple


def _branch(r, known):
    start, end = r.text("from"), r.text("to")
    if start not in known:
        raise ParameterError(f"{r._where('from')}: bus {start!r} is not fed yet (list the branches in feeding order)")
    if end in known:
        raise ParameterError(f"{r._where('to')}: bus {end!r} is fed twice; the network must be radial")
    known.add(end)
    length, parallel = r.number("length_km", minimum=0), r.integer("parallel", minimum=1, default=1)
    return Branch(start, end, r.text("kind"), r.number("r_ohm_per_km", minimum=0) * length / parallel,
                  r.number("x_ohm_per_km", minimum=0) * length / parallel, length, parallel)


def parse(raw, standards):
    reader = ParameterReader(raw, "mv-short-circuit")
    standard = reader.text("standard")
    if standard not in STANDARDS:
        raise ParameterError(f"mv-short-circuit.standard: expected one of {list(STANDARDS)}, got {standard!r}")
    table = standards.table(standard, TABLE)
    factors, supply = ParameterReader(reader.raw("voltage_factor"), "mv-short-circuit.voltage_factor"), ParameterReader(reader.raw("supply"), "mv-short-circuit.supply")
    c_max, c_min = factors.number("c_max", minimum=0.8, maximum=1.2), factors.number("c_min", minimum=0.8, maximum=1.2)
    if c_min > c_max:
        raise ParameterError("mv-short-circuit.voltage_factor: c_min is larger than c_max")
    current_max = supply.number("initial_current_max_ka", minimum=0.001)
    current_min = supply.number("initial_current_min_ka", minimum=0.001, maximum=current_max, default=current_max)
    known = {supply.text("bus")}
    items = reader.raw("branches")
    if not isinstance(items, list) or not items:
        raise ParameterError("mv-short-circuit.branches: expected a non-empty list")
    branches = tuple(_branch(ParameterReader(item, f"mv-short-circuit.branches[{i}]"), known) for i, item in enumerate(items))
    return Parameters(standard, reader.number("nominal_voltage_kv", minimum=1, maximum=66), c_max, c_min, factors.text("source"),
                      supply.text("bus"), current_max, current_min, supply.number("r_x", minimum=0), branches,
                      table["kappa_coefficients"], table["accurate_up_to_r_x"], tuple(table["source"]["pages"]))
