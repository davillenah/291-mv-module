"""Plugin facade of the short-circuit currents of the MV network."""
from dataclasses import dataclass
from pathlib import Path

from mvharness.contracts.envelope import Output
from mvharness.core import language
from mvharness.core.formatting import compact
from mvharness.core.module import Module
from mvharness.core.storage import read_json
from mvharness.knowledge.standards import Standards
from mvharness.modules.mv_short_circuit import domain, parameters

HERE = Path(__file__).parent


def words():
    return read_json(HERE / f"words.{language.current()}.json")


def _r(value, digits=2):
    return compact(round(value, digits))


@dataclass(frozen=True)
class Results:
    levels: tuple


class MvShortCircuitModule(Module):
    def parse(self, raw):
        return parameters.parse(raw, Standards())

    def compute(self, p, requirements):
        rows = [(b.start, b.end, b.r_ohm, b.x_ohm) for b in p.branches]
        high = domain.buses(p.source, p.source_r_x, rows, p.voltage_kv, p.c_max, p.current_max_ka)
        low = domain.buses(p.source, p.source_r_x, rows, p.voltage_kv, p.c_min, p.current_min_ka)
        return Results(tuple(domain.level(high[bus], low[bus], p.voltage_kv, p.c_max, p.c_min, p.coefficients) for bus in high))

    def outputs(self, p, r):
        rows = [dict(bus=v.bus, r_ohm=round(v.r_ohm, 4), x_ohm=round(v.x_ohm, 4), ik_max_ka=round(v.ik_max_ka, 3), kappa=round(v.kappa, 3),
                     ip_ka=round(v.ip_ka, 3), ik_min_ka=round(v.ik_min_ka, 3), ik2_min_ka=round(v.ik2_min_ka, 3)) for v in r.levels]
        return [Output("mv.fault_levels", rows, "-")]

    def markers(self, p, r):
        w = words()
        branches = [w["branches_header"], "|---|---|---|---|---|---|---|"]
        branches += [f"| {b.start} | {b.end} | {b.kind} | {_r(b.length_km, 3)} | {b.parallel} | {_r(b.r_ohm, 4)} | {_r(b.x_ohm, 4)} |" for b in p.branches]
        levels = [w["levels_header"], "|---|---|---|---|---|---|---|---|---|"]
        levels += [f"| {v.bus} | {_r(v.r_ohm, 4)} | {_r(v.x_ohm, 4)} | {_r(v.r_x, 3)} | {_r(v.ik_max_ka)} | {_r(v.kappa, 3)} | {_r(v.ip_ka)} | "
                   f"{_r(v.ik_min_ka)} | {_r(v.ik2_min_ka)} |" for v in r.levels]
        top = max(r.levels, key=lambda v: v.ik_max_ka)
        return {"VOLTAGE": _r(p.voltage_kv), "C_MAX": _r(p.c_max, 3), "C_MIN": _r(p.c_min, 3), "C_SOURCE": p.c_source, "SUPPLY": p.source,
                "IKQ_MAX": _r(p.current_max_ka), "IKQ_MIN": _r(p.current_min_ka), "R_X_Q": _r(p.source_r_x, 3),
                "PAGES": ", ".join(str(n) for n in p.pages), "TABLE_BRANCHES": "\n".join(branches), "TABLE_LEVELS": "\n".join(levels),
                "TOP_BUS": top.bus, "TOP_IK": _r(top.ik_max_ka), "TOP_IP": _r(top.ip_ka),
                "OPEN_MATTERS": "\n".join(f"- {m}" for m in self._matters(p, r, w))}

    @staticmethod
    def _matters(p, r, w):
        found = [w["matters"]["pending"]]
        found += [w["matters"]["r_x"].format(bus=v.bus, r_x=_r(v.r_x, 2), limit=_r(p.accurate_r_x, 1)) for v in r.levels if v.r_x > p.accurate_r_x]
        return found + [w["matters"]["minimum"]]

    def serialize(self, p, r):
        return dict(levels=[dict(bus=v.bus, ik_max_ka=round(v.ik_max_ka, 4), ip_ka=round(v.ip_ka, 4), ik_min_ka=round(v.ik_min_ka, 4)) for v in r.levels])
