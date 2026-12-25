import pytest

from pharmacy_student_tools import (
    concentration_mg_per_ml,
    percentage,
    volume_for_dose_ml,
    weight_based_dose_mg,
)


def test_percentage():
    assert percentage(45, 60) == pytest.approx(75)


def test_weight_based_dose_mg():
    assert weight_based_dose_mg(10, 20) == pytest.approx(200)


def test_concentration_mg_per_ml():
    assert concentration_mg_per_ml(500, 10) == pytest.approx(50)


def test_volume_for_dose_ml():
    assert volume_for_dose_ml(125, 50) == pytest.approx(2.5)


@pytest.mark.parametrize(
    "function,args",
    [
        (percentage, (1, 0)),
        (weight_based_dose_mg, (10, 0)),
        (concentration_mg_per_ml, (500, 0)),
        (volume_for_dose_ml, (125, 0)),
    ],
)
def test_invalid_denominators(function, args):
    with pytest.raises(ValueError):
        function(*args)
