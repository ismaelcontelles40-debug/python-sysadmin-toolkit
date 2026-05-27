import platform
import shutil
import subprocess


def check_ping(ip: str) -> bool:
    param: str = "-n" if platform.system().lower() == "windows" else "-c"
    command: list[str] = ["ping", param, "1", ip]

    try:
        result = subprocess.run(
            command,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )
        return result.returncode == 0
    except Exception as error:
        print(f"Error ejecutando ping: {error}")
        return False


def check_disk_space(path: str = "C:\\") -> None:
    total, used, free = shutil.disk_usage(path)
    free_percent: float = (free / total) * 100

    print(f"\nEspacio libre en {path}: {free_percent:.2f}%")

    if free_percent < 20:
        print("ALERTA: menos del 20% de espacio libre")
    else:
        print("Espacio en disco correcto")