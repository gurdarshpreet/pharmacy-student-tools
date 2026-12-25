"""Educational pharmacy calculation helpers."""


def percentage(part: float, whole: float) -> float:
    """Return part as a percentage of whole."""
    if whole == 0:
        raise ValueError("whole must not be zero")
    return part / whole * 100


def weight_based_dose_mg(dose_mg_per_kg: float, weight_kg: float) -> float:
    """Return a weight-based dose in milligrams."""
    if dose_mg_per_kg < 0:
        raise ValueError("dose_mg_per_kg must not be negative")
    if weight_kg <= 0:
        raise ValueError("weight_kg must be greater than zero")
    return dose_mg_per_kg * weight_kg


def concentration_mg_per_ml(amount_mg: float, volume_ml: float) -> float:
    """Return concentration in milligrams per millilitre."""
    if amount_mg < 0:
        raise ValueError("amount_mg must not be negative")
    if volume_ml <= 0:
        raise ValueError("volume_ml must be greater than zero")
    return amount_mg / volume_ml


def volume_for_dose_ml(dose_mg: float, concentration_mg_per_ml: float) -> float:
    """Return the volume in millilitres needed for a dose."""
    if dose_mg < 0:
        raise ValueError("dose_mg must not be negative")
    if concentration_mg_per_ml <= 0:
        raise ValueError("concentration_mg_per_ml must be greater than zero")
    return dose_mg / concentration_mg_per_ml
