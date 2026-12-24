"""Unit conversions for grain/oilseed quotes. Implement per SPEC.md."""

BUSHEL_KG = {"soy": 27.2155, "corn": 25.4012, "wheat": 27.2155}

def bushels_to_tonnes(bushels: float, crop: str) -> float:
    """Convert bushels of `crop` to metric tonnes."""
    raise NotImplementedError

def tonnes_to_bushels(tonnes: float, crop: str) -> float:
    """Convert metric tonnes of `crop` to bushels."""
    raise NotImplementedError

def cents_per_bushel_to_usd_per_tonne(cents: float, crop: str) -> float:
    """Convert a price in cents/bushel to USD per metric tonne."""
    raise NotImplementedError
