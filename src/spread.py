"""Calendar spread helpers. Implement per SPEC.md."""

def spread_series(near: list[float], deferred: list[float]) -> list[float]:
    """Element-wise near - deferred. Lists must have equal length."""
    if len(near) != len(deferred):
        raise ValueError("near and deferred must have equal length")
    return [n - d for n, d in zip(near, deferred)]

def spread_change(series: list[float]) -> list[float]:
    """Day-to-day differences; first element is 0.0. Empty in -> empty out."""
    if not series:
        return []
    return [0.0, *(series[i] - series[i - 1] for i in range(1, len(series)))]

def carry_per_month(near_price: float, deferred_price: float, months: float) -> float:
    """(deferred - near) / months. months must be > 0."""
    if months <= 0:
        raise ValueError("months must be > 0")
    return (deferred_price - near_price) / months
