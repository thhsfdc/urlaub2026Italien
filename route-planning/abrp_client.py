#!/usr/bin/env python3
"""
ABRP Route Planner — Amalfi Roadtrip 2026
Uses A Better Route Planner API (api.iternio.com/1/plan) to compute
EV-optimized routes with charging stops for BMW i4.

Usage:
    python abrp_client.py                        # run full trip segments
    python abrp_client.py --segment 0            # single segment by index
    python abrp_client.py --list                 # list all segments
    python abrp_client.py --from "Ottobrunn" --to "Kirchberg"  # ad-hoc

Requires ABRP_TOKEN in environment or .env file.
"""

import os
import sys
import json
import time
import argparse
import requests
from datetime import datetime
from pathlib import Path

# ── Config ────────────────────────────────────────────────────────────────────

API_BASE = "https://api.iternio.com/1"

# BMW i4 eDrive40 — ABRP typecode
# Check https://api.iternio.com/1/tlm/get_carmodels for full list
BMW_I4_TYPECODE = "bmw:i4_edrive40:21:83:other"

# Default start SoC for each segment (can be overridden per segment)
DEFAULT_START_SOC = 90  # percent

# CCS DC charging (BMW i4 supports CCS)
CHARGER_TYPES = ["ccs"]

# Reference coordinates (lon, lat) — matches CLAUDE.md
LOCATIONS: dict[str, tuple[float, float]] = {
    "Ottobrunn":          (11.6603, 48.0767),
    "Kirchberg in Tirol": (12.3034, 47.4497),
    "San Zeno di Montagna": (10.8697, 45.6167),
    "Bolsena":            (11.9895, 42.6440),
    "Salerno":            (14.7681, 40.6824),
    "Neapel":             (14.2681, 40.8518),
    "Positano":           (14.4849, 40.6282),
    "Amalfi":             (14.6027, 40.6340),
    "Bozen":              (11.3376, 46.4983),
    "Innsbruck":          (11.3933, 47.2673),
}

# Trip segments in order (name, start, end, start_soc_pct)
TRIP_SEGMENTS = [
    # Hinfahrt
    ("Tag 1:  Ottobrunn → Kirchberg",       "Ottobrunn",          "Kirchberg in Tirol",   90),
    ("Tag 2:  Kirchberg → San Zeno",         "Kirchberg in Tirol", "San Zeno di Montagna", 90),
    ("Tag 3:  San Zeno → Bolsena",           "San Zeno di Montagna", "Bolsena",            90),
    ("Tag 4:  Bolsena → Salerno",            "Bolsena",            "Salerno",              90),
    # Rückfahrt
    ("Tag 14: Salerno → Bolsena",            "Salerno",            "Bolsena",              90),
    ("Tag 15: Bolsena → Kirchberg/Innsbruck","Bolsena",            "Kirchberg in Tirol",   90),
    ("Tag 16: Kirchberg → Ottobrunn",        "Kirchberg in Tirol", "Ottobrunn",            90),
]

# ── Helpers ────────────────────────────────────────────────────────────────────

def get_token() -> str:
    token = os.environ.get("ABRP_TOKEN", "").strip()
    if not token:
        env_file = Path(__file__).parent / ".env"
        if env_file.exists():
            for line in env_file.read_text().splitlines():
                if line.startswith("ABRP_TOKEN="):
                    token = line.split("=", 1)[1].strip().strip('"').strip("'")
                    break
    if not token:
        print("ERROR: ABRP_TOKEN not set.")
        print("  Set it via:  export ABRP_TOKEN=your_token_here")
        print("  Or create route-planning/.env with:  ABRP_TOKEN=your_token_here")
        sys.exit(1)
    return token


def coord_to_waypoint(name: str) -> dict:
    if name not in LOCATIONS:
        raise ValueError(f"Unknown location: '{name}'. Add it to LOCATIONS dict.")
    lon, lat = LOCATIONS[name]
    return {"lat": lat, "lon": lon, "name": name}


def fmt_duration(seconds: float) -> str:
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    return f"{h}h {m:02d}m"


def fmt_distance(meters: float) -> str:
    return f"{meters / 1000:.0f} km"


# ── API calls ─────────────────────────────────────────────────────────────────

def plan_route(
    token: str,
    waypoints: list[dict],
    start_soc_pct: int = DEFAULT_START_SOC,
    charger_types: list[str] = CHARGER_TYPES,
    car_model: str = BMW_I4_TYPECODE,
) -> dict:
    """Call ABRP Planning API v1 and return the full JSON response."""
    url = f"{API_BASE}/plan"
    payload = {
        "car_model": car_model,
        "destinations": waypoints,
        "initial_soc_perc": start_soc_pct,
        "charger_types": charger_types,
    }
    resp = requests.post(
        url,
        params={"token": token},
        json=payload,
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()


def get_car_models(token: str, query: str = "bmw i4") -> list[dict]:
    """Search available car models."""
    url = f"{API_BASE}/tlm/get_carmodels"
    resp = requests.get(
        url,
        params={"token": token, "name": query},
        timeout=15,
    )
    resp.raise_for_status()
    return resp.json()


# ── Output formatting ─────────────────────────────────────────────────────────

def print_segment_result(label: str, result: dict) -> None:
    print(f"\n{'═' * 60}")
    print(f"  {label}")
    print(f"{'═' * 60}")

    if result.get("status") != "ok":
        print(f"  ⚠️  API error: {result}")
        return

    plan = result.get("result", {})

    # Summary
    total_dist = plan.get("total_dist", 0)
    total_time = plan.get("total_time", 0)
    charge_time = plan.get("total_charge_time", 0)
    drive_time  = total_time - charge_time

    print(f"  Strecke:       {fmt_distance(total_dist * 1000)}")
    print(f"  Fahrzeit:      {fmt_duration(drive_time * 60)}")
    print(f"  Ladezeit:      {fmt_duration(charge_time * 60)}")
    print(f"  Gesamt:        {fmt_duration(total_time * 60)}")

    # Steps
    steps = plan.get("steps", [])
    if steps:
        print(f"\n  {'Ort':<30} {'Aktion':<15} {'SoC an':<8} {'SoC ab':<8} {'Dauer'}")
        print(f"  {'-'*30} {'-'*15} {'-'*8} {'-'*8} {'-'*10}")
        for step in steps:
            name     = step.get("name", step.get("poi_name", "—"))[:30]
            action   = step.get("type", "—")
            soc_arr  = step.get("soc_perc_arr")
            soc_dep  = step.get("soc_perc_dep")
            duration = step.get("charge_time", step.get("drive_time", 0))
            soc_arr_s = f"{soc_arr:.0f}%" if soc_arr is not None else "—"
            soc_dep_s = f"{soc_dep:.0f}%" if soc_dep is not None else "—"
            dur_s     = fmt_duration(duration * 60) if duration else "—"
            print(f"  {name:<30} {action:<15} {soc_arr_s:<8} {soc_dep_s:<8} {dur_s}")

    print()


def save_result(label: str, result: dict, out_dir: Path) -> None:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    slug = label[:40].replace(" ", "_").replace("/", "-").replace(":", "")
    filename = out_dir / f"{timestamp}_{slug}.json"
    filename.write_text(json.dumps(result, indent=2, ensure_ascii=False))
    print(f"  💾 Gespeichert: {filename.name}")


# ── Main ───────────────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(description="ABRP Route Planner für Amalfi 2026")
    parser.add_argument("--list",    action="store_true", help="Zeige alle Segmente")
    parser.add_argument("--segment", type=int, metavar="N", help="Nur Segment N ausführen")
    parser.add_argument("--from",    dest="frm", metavar="ORT", help="Startort (ad-hoc)")
    parser.add_argument("--to",      dest="to",  metavar="ORT", help="Zielort (ad-hoc)")
    parser.add_argument("--soc",     type=int,   default=DEFAULT_START_SOC, help="Start-SoC %%")
    parser.add_argument("--models",  metavar="Q", help="Fahrzeugmodelle suchen")
    parser.add_argument("--save",    action="store_true", help="JSON-Ergebnisse speichern")
    args = parser.parse_args()

    if args.list:
        print("\nVerfügbare Segmente:")
        for i, (label, start, end, soc) in enumerate(TRIP_SEGMENTS):
            print(f"  [{i}] {label}  ({start} → {end}, SoC: {soc}%)")
        print()
        return

    token = get_token()
    out_dir = Path(__file__).parent / "results"

    if args.models:
        models = get_car_models(token, args.models)
        print(json.dumps(models, indent=2, ensure_ascii=False))
        return

    if args.save:
        out_dir.mkdir(exist_ok=True)

    # Ad-hoc single route
    if args.frm or args.to:
        if not (args.frm and args.to):
            print("ERROR: Bitte --from und --to zusammen angeben.")
            sys.exit(1)
        label = f"{args.frm} → {args.to}"
        waypoints = [coord_to_waypoint(args.frm), coord_to_waypoint(args.to)]
        result = plan_route(token, waypoints, start_soc_pct=args.soc)
        print_segment_result(label, result)
        if args.save:
            save_result(label, result, out_dir)
        return

    # Run predefined segments
    segments = TRIP_SEGMENTS
    if args.segment is not None:
        if args.segment >= len(TRIP_SEGMENTS):
            print(f"ERROR: Segment {args.segment} existiert nicht (max {len(TRIP_SEGMENTS)-1})")
            sys.exit(1)
        segments = [TRIP_SEGMENTS[args.segment]]

    print(f"\nABRP Route Planner — Amalfi Roadtrip 2026")
    print(f"Fahrzeug: BMW i4 ({BMW_I4_TYPECODE})")
    print(f"Ladertyp: {', '.join(CHARGER_TYPES).upper()}")
    print(f"Abgerufen: {datetime.now().strftime('%d.%m.%Y %H:%M')}")

    for label, start, end, soc in segments:
        waypoints = [coord_to_waypoint(start), coord_to_waypoint(end)]
        try:
            result = plan_route(token, waypoints, start_soc_pct=soc)
            print_segment_result(label, result)
            if args.save:
                save_result(label, result, out_dir)
        except requests.HTTPError as e:
            print(f"\n⚠️  HTTP-Fehler für '{label}': {e}")
        except Exception as e:
            print(f"\n⚠️  Fehler für '{label}': {e}")
        time.sleep(0.5)  # be polite to the API


if __name__ == "__main__":
    main()
