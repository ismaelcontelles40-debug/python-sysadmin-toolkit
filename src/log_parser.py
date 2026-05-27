from pathlib import Path


def parse_failed_ssh_logins(log_path: str) -> dict[str, int]:
    failed_ips: dict[str, int] = {}

    try:
        with open(log_path, "r", encoding="utf-8") as file:
            for line in file:
                if "Failed password" in line and " from " in line:
                    ip: str = line.split(" from ")[1].split(" ")[0]
                    failed_ips[ip] = failed_ips.get(ip, 0) + 1

    except FileNotFoundError:
        print(f"No se encontró el archivo: {log_path}")

    return failed_ips


def show_failed_ssh_report(log_path: str) -> None:
    failed_ips: dict[str, int] = parse_failed_ssh_logins(log_path)

    if not failed_ips:
        print("\nNo se encontraron intentos fallidos.")
        return

    unique_ips: set[str] = set(failed_ips.keys())

    print("\n=== Informe de intentos SSH fallidos ===")
    print(f"IPs únicas detectadas: {len(unique_ips)}\n")

    for ip, attempts in failed_ips.items():
        print(f"IP: {ip} | Intentos fallidos: {attempts}")


if __name__ == "__main__":
    base_path = Path(__file__).resolve().parent.parent
    auth_log_path = base_path / "data" / "auth.log"
    show_failed_ssh_report(str(auth_log_path))