# Pharmacy Student Tools

Small educational Python calculation helpers for pharmacy students.

## Helpers

- `percentage(part, whole)` — express a part as a percentage of a whole.
- `weight_based_dose_mg(dose_mg_per_kg, weight_kg)` — calculate a weight-based dose in milligrams.
- `concentration_mg_per_ml(amount_mg, volume_ml)` — calculate concentration in mg/mL.
- `volume_for_dose_ml(dose_mg, concentration_mg_per_ml)` — calculate the volume needed for a dose.

> **Safety note:** For education only. Always verify calculations independently and follow local clinical guidance; do not use this package as the sole basis for patient care.

## Installation

```bash
pip install -e .
```

## Examples

```python
from pharmacy_student_tools import percentage, weight_based_dose_mg

percentage(45, 60)  # 75.0
weight_based_dose_mg(10, 20)  # 200.0
```

## Licence

MIT
