"""Core idea: pick the cleanest start time for a flexible job."""


def _avg(vals, start, n):
    return sum(vals[start:start + n]) / n


def plan(slots, job_hours, max_delay_hours):
    """slots: list of (time_iso, g_per_kwh) in 30-minute steps, first slot = now.

    Compares starting now with the best start within max_delay_hours.
    Starting now is always one of the candidates, so the saving is never negative.
    """
    n = int(job_hours * 2)                      # number of 30-minute slots the job covers
    vals = [v for _, v in slots]
    if len(vals) < n:
        raise ValueError("not enough forecast data for this job length")
    last_start = min(int(max_delay_hours * 2), len(vals) - n)
    best_i = min(range(last_start + 1), key=lambda k: (_avg(vals, k, n), k))
    return {
        "best_start": slots[best_i][0],
        "delay_h": best_i / 2,
        "best_avg": _avg(vals, best_i, n),
        "now_avg": _avg(vals, 0, n),
    }
