"""MV-MC-01: short-circuit currents of a radial MV network."""
import copy
import math
import unittest

from mvharness.core import language
from mvharness.core.errors import ParameterError
from mvharness.modules.mv_short_circuit import domain
from mvharness.modules.mv_short_circuit.module import MvShortCircuitModule

RAW = {"standard": "aea-90909-1", "nominal_voltage_kv": 13.2,
       "voltage_factor": {"c_max": 1.1, "c_min": 1.0, "source": "declared"},
       "supply": {"bus": "A", "initial_current_max_ka": 10, "initial_current_min_ka": 6, "r_x": 0.1},
       "branches": [{"from": "A", "to": "B", "kind": "cable", "length_km": 1.5, "r_ohm_per_km": 0.206, "x_ohm_per_km": 0.12},
                    {"from": "B", "to": "C", "kind": "cable", "length_km": 2, "parallel": 2, "r_ohm_per_km": 0.2, "x_ohm_per_km": 0.1}]}


def changed(change):
    raw = copy.deepcopy(RAW)
    change(raw)
    return raw


class ShortCircuitTest(unittest.TestCase):
    def setUp(self):
        self.module = MvShortCircuitModule()

    def levels(self, raw=RAW):
        return {v.bus: v for v in self.module.compute(self.module.parse(raw), {}).levels}

    def test_the_supply_bus_sees_the_declared_currents(self):
        a = self.levels()["A"]
        self.assertAlmostEqual(a.ik_max_ka, 10)
        self.assertAlmostEqual(a.ik_min_ka, 6)
        self.assertAlmostEqual(a.ik2_min_ka, 6 * math.sqrt(3) / 2)

    def test_a_branch_adds_its_impedance_and_parallel_circuits_divide_it(self):
        found = self.levels()
        self.assertAlmostEqual(found["B"].r_ohm - found["A"].r_ohm, 0.309)
        self.assertAlmostEqual(found["C"].x_ohm - found["B"].x_ohm, 0.1)
        self.assertAlmostEqual(found["B"].ik_max_ka, 1.1 * 13.2 / (math.sqrt(3) * math.hypot(found["B"].r_ohm, found["B"].x_ohm)))

    def test_kappa_follows_equation_68_of_the_standard(self):
        a = self.levels()["A"]
        self.assertAlmostEqual(a.kappa, 1.02 + 0.98 * math.exp(-0.3))
        self.assertAlmostEqual(a.ip_ka, a.kappa * math.sqrt(2) * 10)
        self.assertAlmostEqual(domain.kappa(0, {"constant": 1.02, "factor": 0.98, "exponent": 3}), 2.0)

    def test_the_network_must_be_radial_and_in_feeding_order(self):
        twice = changed(lambda r: r["branches"].append({"from": "A", "to": "C", "kind": "cable", "length_km": 1, "r_ohm_per_km": 0.2, "x_ohm_per_km": 0.1}))
        unfed = changed(lambda r: r["branches"].reverse())
        upside = changed(lambda r: r["voltage_factor"].update(c_min=1.2))
        for raw in (twice, unfed, upside):
            with self.subTest(raw=raw), self.assertRaises(ParameterError):
                self.module.parse(raw)

    def test_a_large_r_x_is_an_open_matter_in_both_languages(self):
        raw = changed(lambda r: r["branches"][0].update(r_ohm_per_km=2.0))
        p = self.module.parse(raw)
        for code in ("es", "en"):
            with self.subTest(language=code), language.use(code):
                text = self.module.markers(p, self.module.compute(p, {}))["OPEN_MATTERS"]
                self.assertIn("1.2" if code == "en" else "1,2", text)


if __name__ == "__main__":
    unittest.main()
