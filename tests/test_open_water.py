import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
ROOT = os.path.join(os.path.dirname(__file__), "..")

from open_water.core import chart_svg, demo_course, plan, sighting_interval_s
from open_water.server import make_server
from open_water.web import I18N, PAGE


def straight(**kw):
    data = {"name": "Test", "buoys": [{"name": "A", "x": 0, "y": 0},
                                      {"name": "B", "x": 0, "y": 1000}],
            "pace_min_per_100m": 2.0, "current_kmh": 0.0,
            "current_direction_deg": 90, "wind_kmh": 0, "water_temp_c": 22,
            "visibility_m": 2000, "wetsuit": True, "support_boat": True}
    data.update(kw)
    return data


class CoreTests(unittest.TestCase):
    def test_demo_totals(self):
        r = plan(demo_course())
        self.assertEqual(len(r["legs"]), 5)
        self.assertAlmostEqual(r["total_distance_km"], 2.44, places=2)
        self.assertEqual(r["safety_score"], 95)
        self.assertEqual(r["safety_grade"], "good")
        self.assertEqual(r["sighting_interval_s"], 30)

    def test_demo_deterministic(self):
        self.assertEqual(plan(demo_course()), plan(demo_course()))
        self.assertEqual(chart_svg(), chart_svg())

    def test_still_water_heading_equals_bearing(self):
        leg = plan(straight())["legs"][0]
        self.assertEqual(leg["bearing_deg"], 0.0)      # due north
        self.assertEqual(leg["heading_deg"], 0.0)
        self.assertEqual(leg["crab_angle_deg"], 0.0)
        self.assertEqual(leg["drift_if_uncorrected_m"], 0.0)
        self.assertAlmostEqual(leg["time_min"], 20.0, places=1)  # 1 km @ 2:00/100m

    def test_cross_current_crab_and_drift(self):
        # Swimming north, current pushing east (toward 90°): aim west of north,
        # drift to the right (east, +) if uncorrected.
        leg = plan(straight(current_kmh=0.9))["legs"][0]
        self.assertLess(leg["crab_angle_deg"], 0)
        self.assertGreater(leg["drift_if_uncorrected_m"], 50)
        self.assertTrue(leg["can_hold_line"])

    def test_favourable_current_is_faster(self):
        slow = plan(straight())["estimated_time_min"]
        fast = plan(straight(current_kmh=1.0, current_direction_deg=0))["estimated_time_min"]
        self.assertLess(fast, slow)

    def test_cannot_hold_line(self):
        # Cross-current (3.6 km/h = 1 m/s) beats swim speed (0.83 m/s).
        r = plan(straight(current_kmh=3.6))
        self.assertFalse(r["legs"][0]["can_hold_line"])
        self.assertIn("cannot_hold_line", [f["code"] for f in r["flags"]])

    def test_safety_flags_cold_no_wetsuit_no_support(self):
        r = plan(straight(water_temp_c=15, wetsuit=False, support_boat=False,
                          wind_kmh=30, visibility_m=100))
        codes = [f["code"] for f in r["flags"]]
        for code in ("cold_water", "wetsuit_advised", "high_wind",
                     "very_low_visibility"):
            self.assertIn(code, codes)
        self.assertLess(r["safety_score"], 40)
        self.assertEqual(r["safety_grade"], "no_go")

    def test_sighting_interval_tiers(self):
        self.assertEqual(sighting_interval_s(2000, 0.0), 45)
        self.assertEqual(sighting_interval_s(800, 0.0), 30)
        self.assertEqual(sighting_interval_s(300, 0.0), 20)
        self.assertEqual(sighting_interval_s(100, 0.0), 12)
        self.assertLess(sighting_interval_s(800, 0.5), 30)

    def test_validation_errors(self):
        with self.assertRaises(ValueError):
            plan({"buoys": [{"name": "A", "x": 0, "y": 0}]})
        with self.assertRaises(ValueError):
            plan(straight(pace_min_per_100m=0))
        with self.assertRaises(ValueError):
            plan({"buoys": [{"x": 0, "y": 0}, {"x": 0, "y": 0}]})

    def test_chart_svg_content(self):
        svg = chart_svg()
        self.assertIn("<svg", svg)
        self.assertIn("Green Buoy Loop", svg)
        self.assertIn("#4ade80", svg)
        for name in ("Start", "Buoy 3", "Finish"):
            self.assertIn(name, svg)

    def test_example_file_matches_demo(self):
        with open(os.path.join(ROOT, "exemplo", "course.json"), encoding="utf-8") as f:
            r = plan(json.load(f))
        self.assertEqual(r["total_distance_km"], plan(demo_course())["total_distance_km"])


class TrilingualTests(unittest.TestCase):
    def test_i18n_key_parity(self):
        en, pt, es = set(I18N["en"]), set(I18N["pt"]), set(I18N["es"])
        self.assertEqual(en, pt)
        self.assertEqual(en, es)
        self.assertGreater(len(en), 50)

    def test_all_flag_and_checklist_codes_translated(self):
        r = plan(demo_course())
        for lang in ("en", "pt", "es"):
            for code in r["checklist"]:
                self.assertIn("check_" + code, I18N[lang])

    def test_page_has_selector_localstorage_and_dictionaries(self):
        for token in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                      "ara1710-lang", "localStorage",
                      "Open Water Swim Planner",
                      "Planejador de Natação em Águas Abertas",
                      "Planificador de Natación en Aguas Abiertas"):
            self.assertIn(token, PAGE)

    def test_readmes_exist_and_cross_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            path = os.path.join(ROOT, name)
            self.assertTrue(os.path.exists(path), name)
            with open(path, encoding="utf-8") as f:
                text = f.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text, f"{name} should link {other}")


class ServerTests(unittest.TestCase):
    def test_health_demo_and_plan_endpoints(self):
        server = make_server(0)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as resp:
                health = json.load(resp)
            self.assertEqual(health, {"ok": True, "agente": "ara1710", "porta": 17100})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as resp:
                self.assertEqual(json.load(resp)["total_distance_km"], 2.44)
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/plan",
                data=json.dumps(straight(current_kmh=0.9)).encode(),
                headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req) as resp:
                self.assertLess(json.load(resp)["legs"][0]["crab_angle_deg"], 0)
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/") as resp:
                self.assertIn("ARA 1710", resp.read().decode())
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
