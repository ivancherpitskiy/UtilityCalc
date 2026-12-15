from decimal import Decimal
from calculator import CalculationEngine
from database import DatabaseManager

def main():
    engine = CalculationEngine()
    db = DatabaseManager()

    print("=== UtilityCalc v1.0 ===")
    elec = engine.calc_two_zone(
        Decimal("1320"), Decimal("1450"), Decimal("4.32"),
        Decimal("600"), Decimal("680"), Decimal("2.16"),
    )
    water = engine.calc_single_zone(Decimal("210"), Decimal("222"), Decimal("30.38"))
    maintenance = Decimal("420.00")
    total = elec + water + maintenance

    anomaly = engine.validator.detect_anomaly(
        [Decimal("8"), Decimal("9"), Decimal("8.5")], Decimal("12")
    )

    print(f"Електроенергія (день/ніч): {elec} грн")
    print(f"Холодна вода:              {water} грн" + (" [АНОМАЛІЯ >30%!]" if anomaly else ""))
    print(f"Утримання будинку:         {maintenance} грн")
    print(f"РАЗОМ ДО СПЛАТИ:           {total} грн")

    inv_id = db.save_invoice(2026, 12, float(total))
    print(f"Збережено в БД SQLite (invoice_id={inv_id}).")
    db.close()

if __name__ == "__main__":
    main()