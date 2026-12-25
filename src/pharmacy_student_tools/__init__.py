"""Small educational Python calculation helpers for pharmacy students."""

from .calculations import (
    concentration_mg_per_ml,
    percentage,
    volume_for_dose_ml,
    weight_based_dose_mg,
)

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "concentration_mg_per_ml",
    "percentage",
    "volume_for_dose_ml",
    "weight_based_dose_mg",
]
