from decimal import Decimal
import pytest
from calculator import CalculationEngine

def test_two_zone_electricity():
    engine = CalculationEngine()
    res = engine.calc_two_zone(
        Decimal("1320"), Decimal("1450"), Decimal("4.32"),
        Decimal("600"), Decimal("680"), Decimal("2.16"),
    )
    assert res == Decimal("734.40")

def test_monotonic_validation_error():
    engine = CalculationEngine()
    with pytest.raises(ValueError):
        engine.calc_consumption(Decimal("200"), Decimal("150"))

def test_anomaly_detection():
    engine = CalculationEngine()
    assert engine.validator.detect_anomaly([Decimal("8"), Decimal("9"), Decimal("8.5")], Decimal("12")) is True