"""Run once: fetch the forecast, plan the job, append one row to data/results.csv."""
import csv
import os
from datetime import datetime, timezone

import config
from src import scheduler, sources

CSV_PATH = os.path.join("data", "results.csv")
FIELDS = ["run_utc", "source", "best_start_utc", "delay_h", "best_avg_g_kwh", "now_avg_g_kwh"]


def main():
    slots = sources.SOURCES[config.SOURCE]()
    r = scheduler.plan(slots, config.JOB_HOURS, config.MAX_DELAY_HOURS)
    row = [
        datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), config.SOURCE,
        r["best_start"], r["delay_h"], round(r["best_avg"], 1), round(r["now_avg"], 1),
    ]
    new_file = not os.path.exists(CSV_PATH)
    os.makedirs("data", exist_ok=True)
    with open(CSV_PATH, "a", newline="") as f:
        w = csv.writer(f)
        if new_file:
            w.writerow(FIELDS)
        w.writerow(row)
    print("Best start:", r["best_start"], f"(in {r['delay_h']} h)")
    print(f"Average intensity: {r['best_avg']:.0f} g/kWh if shifted vs {r['now_avg']:.0f} g/kWh if started now")


if __name__ == "__main__":
    main()
