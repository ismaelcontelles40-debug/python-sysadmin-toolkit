import requests


def get_ip_info(ip: str) -> dict[str, str]:
    url: str = f"https://ipinfo.io/{ip}/json"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()

        data = response.json()

        return {
            "ip": ip,
            "country": data.get("country", "Desconocido"),
            "org": data.get("org", "Desconocida"),
        }

    except requests.RequestException:
        return {
            "ip": ip,
            "country": "Error",
            "org": "No disponible",
        }


def show_threat_intel_report(failed_ips: dict[str, int]) -> None:
    if not failed_ips:
        print("\nNo hay IPs sospechosas para analizar.")
        return

    print("\n=== Threat Intelligence Report ===")
    print(f"{'IP':<18} {'Intentos':<10} {'País':<10} Organización")
    print("-" * 70)

    for ip, attempts in failed_ips.items():
        info = get_ip_info(ip)

        print(
            f"{ip:<18} "
            f"{attempts:<10} "
            f"{info['country']:<10} "
            f"{info['org']}"
        )