import os
import platform
import shutil
import time


def obter_uso_cpu() -> str:
    try:
        import psutil  # type: ignore
        return f"{psutil.cpu_percent(interval=0.5):.1f}%"
    except ImportError:
        if hasattr(os, "getloadavg"):
            load1, load5, load15 = os.getloadavg()
            nucleos = os.cpu_count() or 1
            return f"Load Avg: {load1:.2f}, {load5:.2f}, {load15:.2f} ({nucleos} núcleos)"
        return "Indisponível"


def obter_uso_memoria() -> str:
    try:
        import psutil  # type: ignore
        mem = psutil.virtual_memory()
        usado_gb = mem.used / (1024 ** 3)
        total_gb = mem.total / (1024 ** 3)
        return f"{usado_gb:.2f} GB / {total_gb:.2f} GB ({mem.percent:.1f}%)"
    except ImportError:
        meminfo = {}
        try:
            with open("/proc/meminfo", "r", encoding="utf-8") as f:
                for linha in f:
                    partes = linha.split(":")
                    if len(partes) == 2:
                        chave = partes[0].strip()
                        valor_kb = int(partes[1].strip().split()[0])
                        meminfo[chave] = valor_kb
            total_gb = meminfo.get("MemTotal", 0) / (1024 ** 2)
            disp_gb = meminfo.get("MemAvailable", 0) / (1024 ** 2)
            usado_gb = max(0.0, total_gb - disp_gb)
            pct = (usado_gb / total_gb * 100) if total_gb > 0 else 0.0
            return f"{usado_gb:.2f} GB / {total_gb:.2f} GB ({pct:.1f}%)"
        except OSError:
            return "Indisponível"


def obter_uso_disco(caminho: str = "/") -> str:
    uso = shutil.disk_usage(caminho)
    total_gb = uso.total / (1024 ** 3)
    usado_gb = uso.used / (1024 ** 3)
    pct = (uso.used / uso.total * 100) if uso.total > 0 else 0.0
    return f"{usado_gb:.2f} GB / {total_gb:.2f} GB ({pct:.1f}%)"


def exibir_snapshot() -> None:
    print("=" * 45)
    print(f"Host: {platform.node()} | OS: {platform.system()} {platform.release()}")
    print(f"CPU     : {obter_uso_cpu()}")
    print(f"Memória : {obter_uso_memoria()}")
    print(f"Disco(/): {obter_uso_disco('/')}")
    print("=" * 45)


def iniciar_monitor(intervalo: float = 2.0, iteracoes: int = 5) -> None:
    for _ in range(iteracoes):
        exibir_snapshot()
        time.sleep(intervalo)


if __name__ == "__main__":
    iniciar_monitor(intervalo=2.0, iteracoes=5)