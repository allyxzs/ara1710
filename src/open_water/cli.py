import argparse
import json
import sys

from .core import VERSION, chart_svg, demo_course, plan
from .server import serve

TEXT = {
    "en": {"title": "ARA 1710 — Open Water Swim Planner (demo, 2026-12-18)",
           "leg": "heading", "crab": "crab", "drift": "drift if uncorrected",
           "total": "total", "safety": "safety", "sight": "sight every"},
    "pt": {"title": "ARA 1710 — Planejador de Natação em Águas Abertas (demo, 2026-12-18)",
           "leg": "direção", "crab": "correção", "drift": "deriva sem correção",
           "total": "total", "safety": "segurança", "sight": "olhar a cada"},
    "es": {"title": "ARA 1710 — Planificador de Natación en Aguas Abiertas (demo, 2026-12-18)",
           "leg": "dirección", "crab": "corrección", "drift": "deriva sin corrección",
           "total": "total", "safety": "seguridad", "sight": "mirar cada"},
}


def show(result, lang="en"):
    tx = TEXT.get(lang, TEXT["en"])
    print(tx["title"])
    print(result["name"])
    for leg in result["legs"]:
        print(f"- {leg['from']} -> {leg['to']}: {leg['distance_m']:.0f} m · "
              f"{tx['leg']} {leg['heading_deg']:.0f}° ({tx['crab']} {leg['crab_angle_deg']:+.0f}°) · "
              f"{leg['time_min']:.1f} min · {tx['drift']} {leg['drift_if_uncorrected_m']:+.0f} m")
    print(f"{tx['total']} {result['total_distance_km']:.2f} km · "
          f"~{result['estimated_time_min']:.0f} min · {result['energy_kcal']} kcal · "
          f"{tx['safety']} {result['safety_score']}/100 ({result['safety_grade']}) · "
          f"{tx['sight']} {result['sighting_interval_s']} s "
          f"(~{result['sight_every_strokes']} strokes, {result['total_sights']} total)")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print(f"ara1710 {VERSION}")
        return 0
    ap = argparse.ArgumentParser(prog="ara1710")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "plan", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(plan(demo_course()), a.lang)
        return 0
    if a.cmd == "plan":
        if not a.arg:
            print("usage: ara1710 plan exemplo/course.json", file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(plan(data), a.lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg())
        print("wrote", out)
        return 0
    if a.cmd == "serve":
        serve()
        return 0
    return 2
