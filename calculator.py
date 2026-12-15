from decimal import Decimal, ROUND_HALF_UP

class ValidationService:
    def __init__(self, anomaly_threshold: float = 0.30):
        self.anomaly_threshold = Decimal(str(anomaly_threshold))

    def check_monotonic(self, prev_val: Decimal, curr_val: Decimal) -> bool:
        return curr_val >= prev_val

    def detect_anomaly(self, history: list[Decimal], current: Decimal) -> bool:
        if len(history) < 3:
            return False
        avg = sum(history[-3:]) / Decimal("3")
        if avg == 0:
            return False
        return abs(current - avg) / avg > self.anomaly_threshold


class CalculationEngine:
    def __init__(self):
        self.validator = ValidationService()

    def calc_consumption(self, prev_val: Decimal, curr_val: Decimal) -> Decimal:
        if not self.validator.check_monotonic(prev_val, curr_val):
            raise ValueError("Поточний показник не може бути меншим за попередній.")
        return curr_val - prev_val

    def calc_two_zone(
        self,
        prev_day: Decimal,
        curr_day: Decimal,
        rate_day: Decimal,
        prev_night: Decimal,
        curr_night: Decimal,
        rate_night: Decimal,
    ) -> Decimal:
        day_cost = self.calc_consumption(prev_day, curr_day) * rate_day
        night_cost = self.calc_consumption(prev_night, curr_night) * rate_night
        return (day_cost + night_cost).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    def calc_single_zone(
        self, prev_val: Decimal, curr_val: Decimal, rate: Decimal, fixed_fee: Decimal = Decimal("0")
    ) -> Decimal:
        cost = self.calc_consumption(prev_val, curr_val) * rate + fixed_fee
        return cost.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)