from pathlib import Path

import pandas as pd


BASE_PATH = Path(__file__).resolve().parent.parent
INVENTORY_PATH = BASE_PATH / "data" / "inventory.csv"
REPORTS_PATH = BASE_PATH / "data" / "reports"
EXCEL_REPORT_PATH = REPORTS_PATH / "inventory_report.xlsx"


def analyze_inventory() -> None:
    try:
        df = pd.read_csv(INVENTORY_PATH)

        vulnerable_servers = df[
            (df["operating_system"] == "Windows Server")
            | (df["ram_gb"] < 4)
        ]

        servers_by_department = df.groupby("department")["hostname"].count()

        REPORTS_PATH.mkdir(parents=True, exist_ok=True)

        with pd.ExcelWriter(EXCEL_REPORT_PATH, engine="openpyxl") as writer:
            vulnerable_servers.to_excel(
                writer,
                sheet_name="Servidores vulnerables",
                index=False,
            )

            servers_by_department.to_excel(
                writer,
                sheet_name="Resumen departamentos",
            )

        print("\n=== Servidores vulnerables o antiguos ===")
        print(vulnerable_servers.head(20).to_string(index=False))

        print("\n=== Servidores por departamento ===")
        print(servers_by_department.to_string())

        print(f"\nTotal de servidores analizados: {len(df)}")
        print(f"Servidores vulnerables detectados: {len(vulnerable_servers)}")
        print(f"Informe Excel generado en: {EXCEL_REPORT_PATH}")

    except FileNotFoundError:
        print("\nNo se encontró data/inventory.csv. Primero ejecuta la opción 6.")