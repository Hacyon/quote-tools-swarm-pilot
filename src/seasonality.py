"""Monthly seasonal index. Implement per SPEC.md."""
from datetime import date

def seasonal_index(dates: list[date], values: list[float]) -> dict[int, float]:
    """For each calendar month 1-12 present in the data:
    index = (mean of values in that month) / (mean of all values) * 100.
    Return {month: index}. Empty input -> {}."""
    raise NotImplementedError

def peak_month(dates: list[date], values: list[float]) -> int:
    """Month (1-12) with the highest seasonal index."""
    raise NotImplementedError

def trough_month(dates: list[date], values: list[float]) -> int:
    """Month (1-12) with the lowest seasonal index."""
    raise NotImplementedError
