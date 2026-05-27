class NetworkDevice:
    def __init__(self, hostname: str, ip: str, mac: str) -> None:
        self.hostname = hostname
        self.ip = ip
        self.mac = mac

    def audit_device(self) -> None:
        print(f"Auditando dispositivo: {self.hostname}")


class Router(NetworkDevice):
    def __init__(self, hostname: str, ip: str, mac: str, routing_protocol: str) -> None:
        super().__init__(hostname, ip, mac)
        self.routing_protocol = routing_protocol

    def audit_device(self) -> None:
        print(f"\nRouter: {self.hostname}")
        print(f"IP: {self.ip}")
        print(f"MAC: {self.mac}")
        print(f"Protocolo de routing: {self.routing_protocol}")
        print("Recomendación: revisar contraseñas, firmware y acceso remoto.")


class Server(NetworkDevice):
    def __init__(self, hostname: str, ip: str, mac: str, operating_system: str) -> None:
        super().__init__(hostname, ip, mac)
        self.operating_system = operating_system

    def audit_device(self) -> None:
        print(f"\nServidor: {self.hostname}")
        print(f"IP: {self.ip}")
        print(f"MAC: {self.mac}")
        print(f"Sistema operativo: {self.operating_system}")
        print("Recomendación: revisar parches, usuarios y servicios expuestos.")


def demo_network_audit() -> None:
    devices: list[NetworkDevice] = [
        Router("router-core-01", "192.168.1.1", "AA:BB:CC:DD:EE:01", "OSPF"),
        Server("srv-web-01", "192.168.1.20", "AA:BB:CC:DD:EE:02", "Ubuntu Server"),
        Server("srv-db-01", "192.168.1.30", "AA:BB:CC:DD:EE:03", "Windows Server"),
    ]

    print("\n=== Auditoría de dispositivos de red ===")

    for device in devices:
        device.audit_device()