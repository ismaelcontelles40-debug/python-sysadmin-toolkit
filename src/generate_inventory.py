import csv
import random
from pathlib import Path

from faker import Faker


BASE_PATH = Path(__file__).resolve().parent.parent
INVENTORY_PATH = BASE_PATH / "data" / "inventory.csv"

fake = Faker("es_ES")


def generate_inventory(rows: int = 1000) -> None:
    departments: list[str] = [
        "Sistemas",
        "Redes",
        "Ciberseguridad",
        "Desarrollo",
        "Soporte",
        "Finanzas",
    ]

    operating_systems: list[str] = [
        "Ubuntu Server",
        "Debian",
        "Windows Server",
        "Rocky Linux",
        "AlmaLinux",
    ]

    with open(INVENTORY_PATH, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "hostname",
            "ip",
            "mac",
            "department",
            "operating_system",
            "ram_gb",
            "cpu_cores",
        ])

        for index in range(1, rows + 1):
            writer.writerow([
                f"srv-{index:04d}",
                fake.ipv4_private(),
                fake.mac_address(),
                random.choice(departments),
                random.choice(operating_systems),
                random.choice([2, 4, 8, 16, 32, 64]),
                random.choice([2, 4, 8, 16]),
            ])

    print(f"\nInventario generado correctamente en: {INVENTORY_PATH}")


if __name__ == "__main__":
    generate_inventory()