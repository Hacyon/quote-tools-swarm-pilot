"""Monthly seasonal index. Implement per SPEC.md."""
from datetime import date

def seasonal_index(dates: list[date], values: list[float]) -> dict[int, float]:
    """For each calendar month 1-12 present in the data:
    index = (mean of values in that month) / (mean of all values) * 100.
    Return {month: index}. Empty input -> {}."""
    if len(dates) != len(values):
        raise ValueError("dates and values must have the same length")
    if not dates:
        return {}

    overall_mean = sum(values) / len(values)
    if overall_mean == 0:
        raise ValueError("overall mean must be non-zero")

    by_month: dict[int, list[float]] = {}
    for d, v in zip(dates, values):
        by_month.setdefault(d.month, []).append(v)

    return {
        month: (sum(vals) / len(vals)) / overall_mean * 100.0
        for month, vals in sorted(by_month.items())
    }


def peak_month(dates: list[date], values: list[float]) -> int:
    """Month (1-12) with the highest seasonal index."""
    idx = seasonal_index(dates, values)
    if not idx:
        raise ValueError("cannot compute peak month of empty series")
    return max(idx, key=idx.__getitem__)


def trough_month(dates: list[date], values: list[float]) -> int:
    """Month (1-12) with the lowest seasonal index."""
    idx = seasonal_index(dates, values)
    if not idx:
        raise ValueError("cannot compute trough month of empty series")
    return min(idx, key=idx.__getitem__)

