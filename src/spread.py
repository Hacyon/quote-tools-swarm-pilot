"""Calendar spread helpers. Implement per SPEC.md."""

def spread_series(near: list[float], deferred: list[float]) -> list[float]:
    """Element-wise near - deferred. Lists must have equal length."""
    raise NotImplementedError

def spread_change(series: list[float]) -> list[float]:
    """Day-to-day differences; first element is 0.0. Empty in -> empty out."""
    raise NotImplementedError

def carry_per_month(near_price: float, deferred_price: float, months: float) -> float:
    """(deferred - near) / months. months must be > 0."""
    raise NotImplementedError
