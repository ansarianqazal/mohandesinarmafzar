"""
Tamrin 6: Modiriat parking va hesab-e hazine
Tarif: 20 toman vorood + 10 toman baraye har saat (saat-e shoroo-shode)
Bishtar az 8 saat: 20% takhfif rooye majmoo
"""
from datetime import datetime
from math import ceil

ENTRY_FEE = 20
HOURLY_FEE = 10
DISCOUNT_THRESHOLD_HOURS = 8
DISCOUNT_RATE = 0.20
DATETIME_FORMAT = "%Y-%m-%d %H:%M"


def parse_datetime(text):
    return datetime.strptime(text, DATETIME_FORMAT)


def calculate_fee(entry_time, exit_time):
    if exit_time < entry_time:
        raise ValueError("Saat-e khorooj nabayad ghabl az saat-e vorood bashad.")

    duration_seconds = (exit_time - entry_time).total_seconds()
    hours_charged = ceil(duration_seconds / 3600) if duration_seconds else 0
    total = ENTRY_FEE + hours_charged * HOURLY_FEE
    discount = total * DISCOUNT_RATE if duration_seconds > DISCOUNT_THRESHOLD_HOURS * 3600 else 0
    return hours_charged, total, discount, total - discount


def main():
    parked_cars = {}

    while True:
        print("\n--- Parking ---")
        print("1. Sabt-e mashin-e jadid")
        print("2. Khorooj-e mashin va hesab")
        print("3. Namayesh-e mashin-haye park-shode")
        print("4. Khorooj")
        choice = input("Gozine: ").strip()

        if choice == "1":
            plate = input("Shomare pelak: ").strip().upper()
            if not plate:
                print("Pelak nemitavanad khali bashad.")
                continue
            if plate in parked_cars:
                print("In mashin ghablan sabt shode ast.")
                continue
            try:
                entry = parse_datetime(input(f"Saat-e vorood ({DATETIME_FORMAT}): ").strip())
            except ValueError:
                print("Format-e datetime eshtebah ast. Mesal: 2026-12-19 14:30")
                continue
            parked_cars[plate] = entry
            print("Mashin sabt shod.")

        elif choice == "2":
            plate = input("Shomare pelak: ").strip().upper()
            if plate not in parked_cars:
                print("Mashin dar parking peyda nashod.")
                continue
            try:
                exit_time = parse_datetime(input(f"Saat-e khorooj ({DATETIME_FORMAT}): ").strip())
                hours, total, discount, payable = calculate_fee(parked_cars[plate], exit_time)
            except ValueError as error:
                print(f"Khata: {error}")
                continue
            del parked_cars[plate]
            print(f"Moddat: {hours} saat-e hesab-shode")
            print(f"Majmoo ghabl az takhfif: {total:.2f} toman")
            print(f"Takhfif: {discount:.2f} toman")
            print(f"Mablagh-e nahayi: {payable:.2f} toman")

        elif choice == "3":
            if not parked_cars:
                print("Hich mashini dar parking nist.")
            else:
                for plate, entry in parked_cars.items():
                    print(f"{plate} | Vorood: {entry.strftime(DATETIME_FORMAT)}")

        elif choice == "4":
            print("Barname payan yaft.")
            break
        else:
            print("Gozine namotabar ast.")


if __name__ == "__main__":
    main()
