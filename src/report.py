"""Read data/results.csv, draw docs/chart.png and refresh the stats block in README.md."""
import csv
import os
from datetime import datetime
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import config

CSV_PATH = os.path.join("data", "results.csv")
CHART_PATH = os.path.join("docs", "chart.png")
START, END = "<!-- STATS:START -->", "<!-- STATS:END -->"


def load():
    with open(CSV_PATH, newline="") as f:
        rows = list(csv.DictReader(f))
    return [
        {
            "t": datetime.strptime(r["run_utc"], "%Y-%m-%dT%H:%MZ"),
            "delay": float(r["delay_h"]),
            "best": float(r["best_avg_g_kwh"]),
            "now": float(r["now_avg_g_kwh"]),
        }
        for r in rows
    ]


def stats(rows):
    saving_pct = [(r["now"] - r["best"]) / r["now"] * 100 for r in rows if r["now"] > 0]
    kg = [config.JOB_POWER_KW * config.JOB_HOURS * (r["now"] - r["best"]) / 1000 for r in rows]
    return {
        "runs": len(rows),
        "first": rows[0]["t"].strftime("%Y-%m-%d"),
        "last": rows[-1]["t"].strftime("%Y-%m-%d"),
        "mean_pct": mean(saving_pct),
        "max_pct": max(saving_pct),
        "mean_kg": mean(kg),
        "mean_delay": mean(r["delay"] for r in rows),
    }


def draw(rows):
    os.makedirs("docs", exist_ok=True)
    x = list(range(len(rows)))
    now = [r["now"] for r in rows]
    best = [r["best"] for r in rows]
    fig, ax = plt.subplots(figsize=(9, 4.2))
    ax.plot(x, now, label="start now", color="#B45309", marker="o", ms=3)
    ax.plot(x, best, label=f"start in best window (max {config.MAX_DELAY_HOURS} h delay)",
            color="#0E7C86", marker="o", ms=3)
    ax.fill_between(x, best, now, color="#0E7C86", alpha=0.12)
    step = max(1, len(rows) // 6)
    ticks = x[::step]
    ax.set_xticks(ticks)
    ax.set_xticklabels([rows[i]["t"].strftime("%m-%d %H:%M") for i in ticks], rotation=30, ha="right")
    ax.set_xlim(-0.5, max(len(rows) - 0.5, 0.5))
    ax.set_xlabel("run time (UTC)")
    ax.set_ylabel("grid carbon intensity, g CO2 / kWh")
    ax.set_title(f"Average intensity over a {config.JOB_HOURS}-hour job: now vs shifted (Great Britain)")
    ax.legend()
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(CHART_PATH, dpi=130)
    plt.close(fig)


def update_readme(s):
    block = (
        f"{START}\n"
        f"Runs: **{s['runs']}** ({s['first']} to {s['last']}, UTC). "
        f"Assumed job: {config.JOB_POWER_KW} kW for {config.JOB_HOURS} h, "
        f"postponable by up to {config.MAX_DELAY_HOURS} h.\n\n"
        f"- Average saving per job: **{s['mean_pct']:.1f}%** (best single run: {s['max_pct']:.1f}%)\n"
        f"- Average avoided CO2 per job: **{s['mean_kg']:.2f} kg**\n"
        f"- Average delay chosen: {s['mean_delay']:.1f} h\n\n"
        f"![chart](docs/chart.png)\n"
        f"{END}"
    )
    with open("README.md", encoding="utf-8") as f:
        text = f.read()
    a, b = text.find(START), text.find(END)
    if a == -1 or b == -1:
        return
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(text[:a] + block + text[b + len(END):])


def main():
    rows = load()
    if not rows:
        print("No data yet.")
        return
    draw(rows)
    update_readme(stats(rows))
    print("Report updated from", len(rows), "runs.")


if __name__ == "__main__":
    main()
