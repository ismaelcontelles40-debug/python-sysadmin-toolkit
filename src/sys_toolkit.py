from pathlib import Path
from inventory_manager import analyze_inventory
from generate_inventory import generate_inventory
from log_parser import parse_failed_ssh_logins
from log_parser import show_failed_ssh_report
from network_models import demo_network_audit
from os_utils import check_disk_space
from os_utils import check_ping
from threat_intel import show_threat_intel_report


BASE_PATH = Path(__file__).resolve().parent.parent
AUTH_LOG_PATH = BASE_PATH / "data" / "auth.log"


def show_menu() -> None:
    print("\n=== Python SysAdmin Toolkit ===")
    print("1. Comprobar conectividad")
    print("2. Comprobar espacio en disco")
    print("3. Analizar logs SSH")
    print("4. Auditar dispositivos de red")
    print("5. Threat Intelligence de IPs sospechosas")
    print("6. Generar inventario")
    print("7. Analizar inventario")
    print("8. Salir")


def main() -> None:
    while True:
        show_menu()

        option: str = input("\nSelecciona una opción: ")

        if option == "1":
            ip: str = input("Introduce una IP: ")

            if check_ping(ip):
                print(f"\n✔ {ip} responde correctamente")
            else:
                print(f"\n✘ {ip} no responde")

        elif option == "2":
            check_disk_space()

        elif option == "3":
            show_failed_ssh_report(str(AUTH_LOG_PATH))

        elif option == "4":
            demo_network_audit()

        elif option == "5":
            failed_ips = parse_failed_ssh_logins(str(AUTH_LOG_PATH))
            show_threat_intel_report(failed_ips)

        elif option == "6":
            generate_inventory()

        elif option == "7":
            analyze_inventory()

        elif option == "8":
            print("\nSaliendo del toolkit...")
            break

        else:
            print("\nOpción no válida")


if __name__ == "__main__":
    main()