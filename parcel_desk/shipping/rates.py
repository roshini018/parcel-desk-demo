"""Domestic parcel rates expressed in cents."""

ZONE_FEES = {"local": 350, "regional": 550, "national": 850}


def quote_shipping(weight_grams: int, zone: str, insured: bool) -> int:
    """Return a quote with an optional insurance charge selected by the caller."""
    if weight_grams <= 0:
        raise ValueError("Parcel weight must be positive")
    if zone not in ZONE_FEES:
        raise ValueError(f"Unknown shipping zone: {zone}")
    oversize_fee = 200 if weight_grams > 1000 else 0
    insurance_fee = 175 if insured else 0
    return ZONE_FEES[zone] + oversize_fee + insurance_fee
