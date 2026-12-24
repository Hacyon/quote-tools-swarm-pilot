"""Unit conversions for grain/oilseed quotes. Implement per SPEC.md."""

BUSHEL_KG = {"soy": 27.2155, "corn": 25.4012, "wheat": 27.2155}


def _bushel_kg(crop: str) -> float:
    if crop not in BUSHEL_KG:
        raise ValueError(f"Unknown crop: {crop!r}")
    return BUSHEL_KG[crop]


def bushels_to_tonnes(bushels: float, crop: str) -> float:
    """Convert bushels of `crop` to metric tonnes."""
    return bushels * _bushel_kg(crop) / 1000.0


def tonnes_to_bushels(tonnes: float, crop: str) -> float:
    """Convert metric tonnes of `crop` to bushels."""
    return tonnes * 1000.0 / _bushel_kg(crop)


def cents_per_bushel_to_usd_per_tonne(cents: float, crop: str) -> float:
    """Convert a price in cents/bushel to USD per metric tonne."""
    usd_per_bushel = cents / 100.0
    return usd_per_bushel * tonnes_to_bushels(1.0, crop)
