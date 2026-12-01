# carbon-shift

Small experiment: how much CO2 can be avoided by running a flexible
job (e.g. a backup) in the cleanest 4-hour window instead of right now?

- Data: Carbon Intensity API (Great Britain, NESO), 48-hour forecast
- Runs automatically every 6 hours via GitHub Actions
- Output: results.csv (request time, cleanest window start, its average
  g/kWh, average g/kWh if started now). Times are UTC.

## Limitation
The data is for Great Britain, not Uzbekistan. This project tests the
method. The next step is applying it to Uzbek hourly grid data.
