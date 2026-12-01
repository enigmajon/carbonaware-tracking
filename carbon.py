import csv, json, urllib.request
from datetime import datetime, timezone

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
url = f"https://api.carbonintensity.org.uk/intensity/{now}/fw48h"
data = json.load(urllib.request.urlopen(url))["data"]

vals = [d["intensity"]["forecast"] for d in data]
n = 8
avg, i = min((sum(vals[k:k+n]) / n, k) for k in range(len(vals) - n + 1))
now_avg = sum(vals[:n]) / n
print("Cleanest 4h window:", data[i]["from"], round(avg), "g/kWh")
print("Starting now:", round(now_avg), "g/kWh")

with open("results.csv", "a", newline="") as f:
    csv.writer(f).writerow([now, data[i]["from"], round(avg), round(now_avg)])
