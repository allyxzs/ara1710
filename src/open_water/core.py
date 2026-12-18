"""ARA 1710 — Open Water Swim Planner core.

Local-first, standard library only. Plans an open-water swim course defined
by buoys (metres, x = east, y = north): per-leg distance and bearing, the
heading correction ("crab angle") needed to hold the line against a current,
the lateral drift if you simply aim at the next buoy, a sighting cadence, an
energy estimate and a transparent safety score with named flags.

Bearings/headings are compass degrees: 0 = north (+y), 90 = east (+x).
Current direction is where the water flows *toward*, also in compass degrees.
"""
import html
import math

VERSION = "1.0.0"
AGENT = "ara1710"
PORT = 17100
REFERENCE_DATE = "2026-12-18"


def demo_course():
    """Fixed, fictional demo course (deterministic, offline)."""
    return {
        "name": "Green Buoy Loop",
        "buoys": [
            {"name": "Start", "x": 0, "y": 0},
            {"name": "Buoy 1", "x": 400, "y": 130},
            {"name": "Buoy 2", "x": 860, "y": 70},
            {"name": "Buoy 3", "x": 920, "y": -360},
            {"name": "Buoy 4", "x": 430, "y": -520},
            {"name": "Finish", "x": 10, "y": -90},
        ],
        "pace_min_per_100m": 1.9,
        "current_kmh": 0.6,
        "current_direction_deg": 95,
        "wind_kmh": 14,
        "water_temp_c": 19,
        "visibility_m": 800,
        "wetsuit": True,
        "support_boat": True,
        "weight_kg": 70,
        "stroke_rate_spm": 62,
    }


def _norm180(deg):
    return (deg + 180.0) % 360.0 - 180.0


def _bearing(dx, dy):
    return math.degrees(math.atan2(dx, dy)) % 360.0


def sighting_interval_s(visibility_m, cross_current_ms):
    """How often to lift the head and sight the next buoy/landmark."""
    if visibility_m >= 1000:
        base = 45
    elif visibility_m >= 500:
        base = 30
    elif visibility_m >= 250:
        base = 20
    else:
        base = 12
    if abs(cross_current_ms) > 0.35:
        base = max(8, base - 10)
    elif abs(cross_current_ms) > 0.18:
        base = max(10, base - 5)
    return base


def plan(data):
    """Plan a swim. Raises ValueError on invalid input."""
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    buoys = data.get("buoys") or []
    if len(buoys) < 2:
        raise ValueError("at least two buoys are required")
    pts = []
    for i, b in enumerate(buoys):
        try:
            x, y = float(b["x"]), float(b["y"])
        except (KeyError, TypeError, ValueError):
            raise ValueError(f"buoy {i} needs numeric x and y (metres)")
        pts.append({"name": str(b.get("name") or f"Buoy {i}"), "x": x, "y": y})

    pace = float(data.get("pace_min_per_100m", 2.0))
    if pace <= 0:
        raise ValueError("pace_min_per_100m must be positive")
    swim_ms = 100.0 / (pace * 60.0)                      # swimmer speed, m/s
    current_kmh = max(0.0, float(data.get("current_kmh", 0.0)))
    current_ms = current_kmh / 3.6
    cur_dir = math.radians(float(data.get("current_direction_deg", 90)) % 360)
    cur = (current_ms * math.sin(cur_dir), current_ms * math.cos(cur_dir))
    wind_kmh = max(0.0, float(data.get("wind_kmh", 0.0)))
    temp_c = float(data.get("water_temp_c", 20.0))
    visibility_m = max(0.0, float(data.get("visibility_m", 1000.0)))
    wetsuit = bool(data.get("wetsuit", False))
    support = bool(data.get("support_boat", False))
    weight_kg = float(data.get("weight_kg", 70.0)) or 70.0
    stroke_rate = float(data.get("stroke_rate_spm", 60.0)) or 60.0

    legs = []
    total_m = 0.0
    total_s = 0.0
    any_infeasible = False
    max_cross = 0.0
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        dx, dy = b["x"] - a["x"], b["y"] - a["y"]
        dist = math.hypot(dx, dy)
        if dist == 0:
            raise ValueError(f"buoys {i} and {i + 1} are at the same point")
        ux, uy = dx / dist, dy / dist                    # desired ground track
        rx, ry = uy, -ux                                 # right-hand side
        along = cur[0] * ux + cur[1] * uy                # helping (+) / opposing (-)
        cross_signed = cur[0] * rx + cur[1] * ry         # pushes right (+) / left (-)
        max_cross = max(max_cross, abs(cross_signed))
        bearing = _bearing(dx, dy)
        feasible = abs(cross_signed) < swim_ms
        if feasible:
            ground_ms = along + math.sqrt(swim_ms ** 2 - cross_signed ** 2)
            # swim velocity vector that keeps the ground track on the line
            vx = ground_ms * ux - cur[0]
            vy = ground_ms * uy - cur[1]
            heading = _bearing(vx, vy)
            time_s = dist / ground_ms if ground_ms > 0.05 else float("inf")
            if ground_ms <= 0.05:
                feasible = False
        else:
            any_infeasible = True
            ground_ms = max(0.05, swim_ms + along)
            heading = bearing
            time_s = dist / ground_ms
        if not feasible:
            any_infeasible = True
        # Drift if the swimmer just aims at the buoy (heading = bearing):
        uncorrected_s = dist / max(0.05, swim_ms + along)
        drift_m = cross_signed * uncorrected_s
        interval = sighting_interval_s(visibility_m, cross_signed)
        legs.append({
            "from": a["name"], "to": b["name"],
            "distance_m": round(dist, 1),
            "bearing_deg": round(bearing, 1),
            "heading_deg": round(heading % 360, 1),
            "crab_angle_deg": round(_norm180(heading - bearing), 1),
            "current_along_kmh": round(along * 3.6, 2),
            "current_cross_kmh": round(cross_signed * 3.6, 2),
            "ground_speed_kmh": round(ground_ms * 3.6, 2),
            "time_s": round(time_s, 1),
            "time_min": round(time_s / 60.0, 1),
            "drift_if_uncorrected_m": round(drift_m, 1),
            "sighting_interval_s": interval,
            "sights": max(1, math.ceil(time_s / interval)),
            "can_hold_line": bool(feasible),
        })
        total_m += dist
        total_s += time_s

    # --- safety score: transparent deductions, named flags -----------------
    score = 100
    flags = []

    def flag(code, severity, points):
        nonlocal score
        score -= points
        flags.append({"code": code, "severity": severity, "points": points})

    if temp_c < 14:
        flag("very_cold_water", "high", 30)
    elif temp_c < 16:
        flag("cold_water", "high", 25)
    elif temp_c < 18:
        flag("cool_water", "medium", 12)
    elif temp_c > 29:
        flag("very_warm_water", "medium", 10)
    if temp_c < 18 and not wetsuit:
        flag("wetsuit_advised", "high", 15)
    ratio = current_ms / swim_ms if swim_ms else 0.0
    if ratio > 0.5:
        flag("strong_current", "high", 25)
    elif ratio > 0.35:
        flag("moderate_current", "medium", 15)
    elif ratio > 0.2:
        flag("noticeable_current", "low", 7)
    if any_infeasible:
        flag("cannot_hold_line", "high", 30)
    if wind_kmh > 25:
        flag("high_wind", "high", 20)
    elif wind_kmh > 18:
        flag("fresh_wind", "medium", 10)
    elif wind_kmh > 12:
        flag("breeze_chop", "low", 5)
    if visibility_m < 200:
        flag("very_low_visibility", "high", 20)
    elif visibility_m < 400:
        flag("low_visibility", "medium", 10)
    if not support and total_m > 1500:
        flag("no_support_long_course", "medium", 15)
    if total_m > 5000:
        flag("long_course", "medium", 10)
    score = max(0, min(100, score))
    grade = ("good" if score >= 80 else "caution" if score >= 60
             else "risky" if score >= 40 else "no_go")

    met = 6.0 if pace > 2.4 else 8.3 if pace > 2.0 else 10.0 if pace > 1.6 else 11.0
    kcal = met * weight_kg * (total_s / 3600.0)
    interval = sighting_interval_s(visibility_m, max_cross)
    checklist = ["swim_with_buddy", "bright_cap", "tow_float",
                 "tides_weather", "know_exit_points", "tell_someone_plan"]
    if total_s > 2700:
        checklist.append("feed_plan")
    if temp_c < 18:
        checklist.append("warm_up_and_rewarm")

    return {
        "agent": AGENT,
        "reference_date": REFERENCE_DATE,
        "name": str(data.get("name") or "Open water course"),
        "buoys": pts,
        "legs": legs,
        "total_distance_m": round(total_m, 1),
        "total_distance_km": round(total_m / 1000.0, 2),
        "estimated_time_s": round(total_s, 1),
        "estimated_time_min": round(total_s / 60.0, 1),
        "swim_speed_kmh": round(swim_ms * 3.6, 2),
        "current_kmh": round(current_kmh, 2),
        "current_direction_deg": round(float(data.get("current_direction_deg", 90)) % 360, 1),
        "current_to_swim_ratio": round(ratio, 2),
        "sighting_interval_s": interval,
        "sight_every_strokes": max(4, round(interval * stroke_rate / 60.0)),
        "total_sights": sum(leg["sights"] for leg in legs),
        "energy_kcal": round(kcal),
        "safety_score": score,
        "safety_grade": grade,
        "flags": flags,
        "checklist": checklist,
        "conditions": {
            "pace_min_per_100m": pace, "wind_kmh": wind_kmh,
            "water_temp_c": temp_c, "visibility_m": visibility_m,
            "wetsuit": wetsuit, "support_boat": support,
        },
    }


def chart_svg(data=None):
    """Deterministic buoy-course map SVG, generated by this code."""
    result = plan(data or demo_course())
    pts = result["buoys"]
    W, H, pad = 960, 600, 90
    xs = [p["x"] for p in pts]
    ys = [p["y"] for p in pts]
    span_x = max(max(xs) - min(xs), 1.0)
    span_y = max(max(ys) - min(ys), 1.0)
    scale = min((W - 2 * pad) / span_x, (H - 2 * pad - 40) / span_y)

    def px(p):
        x = pad + (p["x"] - min(xs)) * scale
        y = H - pad - (p["y"] - min(ys)) * scale
        return x, y

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img">',
        "<defs><linearGradient id=\"sea\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"1\">"
        "<stop offset=\"0\" stop-color=\"#06202b\"/>"
        "<stop offset=\"1\" stop-color=\"#04141d\"/></linearGradient></defs>",
        f'<rect width="{W}" height="{H}" fill="url(#sea)"/>',
    ]
    for gx in range(0, W + 1, 80):
        out.append(f'<line x1="{gx}" y1="0" x2="{gx}" y2="{H}" stroke="#123544" stroke-width="1"/>')
    for gy in range(0, H + 1, 80):
        out.append(f'<line x1="0" y1="{gy}" x2="{W}" y2="{gy}" stroke="#123544" stroke-width="1"/>')
    out.append(f'<text x="36" y="48" font-family="sans-serif" font-size="26" '
               f'font-weight="bold" fill="#e8fff2">ARA 1710 — {html.escape(result["name"])}</text>')
    out.append(f'<text x="36" y="76" font-family="sans-serif" font-size="15" fill="#8fd8ae">'
               f'{result["total_distance_km"]:.2f} km · ~{result["estimated_time_min"]:.0f} min · '
               f'safety {result["safety_score"]}/100 · sight every {result["sighting_interval_s"]} s</text>')
    # current arrow (top right)
    ang = math.radians(result["current_direction_deg"])
    cx, cy = W - 120, 92
    ex, ey = cx + 52 * math.sin(ang), cy - 52 * math.cos(ang)
    out.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" '
               f'stroke="#38bdf8" stroke-width="4" stroke-linecap="round"/>')
    out.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="6" fill="#38bdf8"/>')
    out.append(f'<text x="{cx - 34}" y="{cy + 34}" font-family="sans-serif" font-size="13" '
               f'fill="#7dd3fc">current {result["current_kmh"]:.1f} km/h</text>')
    out.append(f'<text x="{W - 52}" y="40" font-family="sans-serif" font-size="16" '
               f'font-weight="bold" fill="#e8fff2">N ↑</text>')
    # course line + leg labels
    coords = [px(p) for p in pts]
    points_attr = " ".join(f"{x:.1f},{y:.1f}" for x, y in coords)
    out.append(f'<polyline points="{points_attr}" fill="none" stroke="#4ade80" '
               f'stroke-width="4" stroke-linejoin="round" stroke-dasharray="1 0" opacity="0.95"/>')
    for leg, (x1, y1), (x2, y2) in zip(result["legs"], coords, coords[1:]):
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        out.append(f'<rect x="{mx - 44:.1f}" y="{my - 13:.1f}" width="88" height="24" rx="12" '
                   f'fill="#052e22" opacity="0.88"/>')
        out.append(f'<text x="{mx:.1f}" y="{my + 4:.1f}" text-anchor="middle" '
                   f'font-family="sans-serif" font-size="13" fill="#bbf7d0">'
                   f'{leg["distance_m"]:.0f} m · {leg["heading_deg"]:.0f}°</text>')
    for i, (p, (x, y)) in enumerate(zip(pts, coords)):
        fill = "#4ade80" if i in (0, len(pts) - 1) else "#fb923c"
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="17" fill="{fill}" '
                   f'stroke="#04141d" stroke-width="4"/>')
        out.append(f'<text x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle" '
                   f'font-family="sans-serif" font-size="14" font-weight="bold" '
                   f'fill="#04141d">{i}</text>')
        label_y = y + 36 if i == len(pts) - 1 else y - 26
        out.append(f'<text x="{x:.1f}" y="{label_y:.1f}" text-anchor="middle" '
                   f'font-family="sans-serif" font-size="14" fill="#e8fff2">'
                   f'{html.escape(p["name"])}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
