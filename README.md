# carbon-shift

A small, self-running experiment: **how much CO2 can be avoided by running a flexible computing job
(a backup, a data-processing batch, a model training run) at a cleaner time of day instead of right now?**

Data centres are a growing electricity user. If a job does not have to run this minute, the same work can
be done when the power grid is cleaner. The first rule is always to switch off what is not needed. This project
tests the second rule: shift what cannot be avoided.

## Results (updated automatically)

<!-- STATS:START -->
Runs: **1** (2026-12-01 to 2026-12-01, UTC). Assumed job: 10 kW for 4 h, postponable by up to 12 h.

- Average saving per job: **15.0%** (best single run: 15.0%)
- Average avoided CO2 per job: **0.77 kg**
- Average delay chosen: 12.0 h

![chart](docs/chart.png)
<!-- STATS:END -->

## How it works

1. Every 6 hours a GitHub Actions workflow downloads a 48-hour grid carbon-intensity forecast.
2. `src/scheduler.py` compares two options for a job of `JOB_HOURS` hours:
   start now, or start at the cleanest time within `MAX_DELAY_HOURS`.
3. The result is appended to `data/results.csv`, then `src/report.py` redraws the chart and the numbers above.

Change the assumed job in `config.py` (power, duration, maximum delay).
Unit tests for the scheduling logic are in `tests/` and run before every update.

```
config.py            settings (job size, delay limit, data source)
src/sources.py       data sources (Great Britain today, Uzbekistan stub)
src/scheduler.py     picks the cleanest start window
src/collect.py       one run: fetch, plan, log
src/report.py        chart and statistics
tests/               unit tests
data/results.csv     the log (created by the first run)
.github/workflows/   the automatic schedule
```

## Limitations (please read)

- **The data is for Great Britain, not Uzbekistan.** The Carbon Intensity API (NESO) is open and reliable;
  no equivalent hourly source for Uzbekistan is connected yet. This repository tests the *method*, not Uzbek numbers.
- Savings are computed from the **forecast**, not from measured emissions after the fact.
- The job (10 kW, 4 h) is an assumption. Real savings depend on how flexible real workloads are.
- Only a job that can wait benefits. Interactive services cannot be shifted this way.
- Data localisation rules can prevent moving work to another country, so shifting in *time* is the main lever.

## Next step

Apply the same method to Uzbekistan. The country's grid is still mostly gas-fired, while solar and wind output
is growing quickly and varies through the day, so there may be a larger gap between clean and dirty hours.
This is a hypothesis to test, not a result. The work needed: find or build an hourly carbon-intensity series for
Uzbekistan, write `fetch_uz()` in `src/sources.py`, and switch `SOURCE` to `"uz"` in `config.py`.

## Data source

Carbon Intensity API, National Energy System Operator (NESO), licensed CC BY 4.0: https://carbonintensity.org.uk/
