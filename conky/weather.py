#!/usr/bin/env python3
"""Current weather for Conky, read from the XFCE weather plugin's cache.

No network access and no API key: the panel's Weather Update plugin already
downloads the met.no forecast to ~/.cache/xfce4/weather/, so this just picks
the entries for "now" out of that file.

Usage: weather.py [temp|cond|detail]   (default: one line with everything)
"""
import glob
import os
import sys
from datetime import datetime, timezone

CACHE = os.path.expanduser("~/.cache/xfce4/weather/weatherdata_*")
FAHRENHEIT = True  # match the panel plugin's units

CONDITIONS = {
    "SUN": "Clear", "LIGHTCLOUD": "Mostly clear", "PARTLYCLOUD": "Partly cloudy",
    "CLOUD": "Cloudy", "FOG": "Fog",
    "LIGHTRAINSUN": "Light showers", "RAINSUN": "Showers", "LIGHTRAIN": "Light rain",
    "RAIN": "Rain", "HEAVYRAIN": "Heavy rain", "RAINTHUNDER": "Thunderstorms",
    "LIGHTRAINTHUNDER": "Thunderstorms", "RAINTHUNDERSUN": "Thunder showers",
    "SLEET": "Sleet", "SLEETSUN": "Sleet showers", "LIGHTSLEET": "Light sleet",
    "SNOW": "Snow", "SNOWSUN": "Snow showers", "LIGHTSNOW": "Light snow",
    "HEAVYSNOW": "Heavy snow", "SNOWTHUNDER": "Snow and thunder",
}


def parse(path):
    sections, cur = [], None
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line.startswith("[timeslice"):
                cur = {}
                sections.append(cur)
            elif line.startswith("["):
                cur = None
            elif cur is not None and "=" in line:
                k, v = line.split("=", 1)
                cur[k] = v
    return sections


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def main():
    files = sorted(glob.glob(CACHE), key=os.path.getmtime)
    if not files:
        print("no data yet")
        return
    now = datetime.now(timezone.utc)
    slices = parse(files[-1])

    points = [s for s in slices if "temperature_value" in s]
    past = [s for s in points if ts(s["start"]) <= now]
    point = max(past, key=lambda s: s["start"]) if past else (
        min(points, key=lambda s: s["start"]) if points else None)

    spans = [s for s in slices if "symbol" in s
             and ts(s["start"]) <= now < max(ts(s["end"]), ts(s["start"]))]
    if not spans:  # cache a little stale: take the next forecast period
        spans = sorted((s for s in slices if "symbol" in s), key=lambda s: s["start"])[:1]
    span = min(spans, key=lambda s: ts(s["end"]) - ts(s["start"])) if spans else None

    if point is None:
        print("no data yet")
        return
    c = float(point["temperature_value"])
    temp = f"{round(c * 9 / 5 + 32)}°F" if FAHRENHEIT else f"{round(c)}°C"
    sym = span["symbol"] if span else ""
    cond = CONDITIONS.get(sym, sym.title())
    hum = round(float(point.get("humidity_value", 0)))
    mps = float(point.get("wind_speed_mps", 0))
    wind = f"{round(mps * 2.237)} mph" if FAHRENHEIT else f"{round(mps * 3.6)} km/h"
    detail = f"{hum}% humidity · wind {point.get('wind_dir_name', '')} {wind}"

    what = sys.argv[1] if len(sys.argv) > 1 else ""
    print({"temp": temp, "cond": cond, "detail": detail}.get(
        what, f"{temp} {cond} · {detail}"))


if __name__ == "__main__":
    main()
