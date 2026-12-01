"""Grid carbon-intensity data sources.

Every source returns a list of (start_time_iso, grams_CO2_per_kWh) in 30-minute steps.
To support a new country, write one function that returns this format and add it to SOURCES.
"""
import json
import urllib.request
from datetime import datetime, timezone


def fetch_gb(start=None):
    """Great Britain: official Carbon Intensity API (NESO), 48-hour forecast."""
    start = start or datetime.now(timezone.utc)
    stamp = start.strftime("%Y-%m-%dT%H:%MZ")
    url = f"https://api.carbonintensity.org.uk/intensity/{stamp}/fw48h"
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "carbon-shift"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.load(resp)["data"]
    return [(d["from"], d["intensity"]["forecast"]) for d in data if d["intensity"]["forecast"] is not None]


def fetch_uz(start=None):
    """Uzbekistan: not connected yet, because no hourly grid carbon data source has been found."""
    raise NotImplementedError("No hourly Uzbekistan grid data source is connected yet. See README, 'Next step'.")


SOURCES = {"gb": fetch_gb, "uz": fetch_uz}
