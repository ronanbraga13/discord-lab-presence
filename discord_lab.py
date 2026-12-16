import json
import logging
import os
import subprocess
import time
from pathlib import Path
from pypresence import Presence

ROOT = Path(__file__).resolve().parent
logging.basicConfig(filename=ROOT / "discord_lab.log", level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s")


def lab_running(vm_name):
    command = (
        "Get-Process vmplayer,vmware -ErrorAction SilentlyContinue | "
        "Select-Object -ExpandProperty MainWindowTitle"
    )
    result = subprocess.run(
        ["powershell.exe", "-NoProfile", "-Command", command],
        capture_output=True, text=True, errors="replace",
        creationflags=subprocess.CREATE_NO_WINDOW, timeout=15
    )
    prefix = (vm_name + " - VMware").casefold()
    return any(line.strip().casefold().startswith(prefix)
               for line in result.stdout.splitlines())


def disconnect(rpc, clear=False):
    if rpc is not None:
        if clear:
            try:
                rpc.clear()
            except Exception:
                pass
        try:
            rpc.close()
        except Exception:
            pass


def main():
    if os.name != "nt":
        raise SystemExit("Este monitor requer Windows.")
    config = json.loads((ROOT / "config.json").read_text(encoding="utf-8-sig"))
    client_id = str(config["client_id"])
    if not client_id.isdigit():
        raise SystemExit("Configure client_id no arquivo config.json.")
    interval = max(5, int(config.get("check_interval", 5)))
    rpc = None
    start_time = None
    fields = ("details", "state", "large_image", "large_text",
              "small_image", "small_text")
    activity = {key: config[key] for key in fields if config.get(key)}
    logging.info("Monitor iniciado")
    try:
        while True:
            try:
                if lab_running(config["vm_name"]):
                    if start_time is None:
                        start_time = int(time.time())
                    if rpc is None:
                        rpc = Presence(client_id)
                        rpc.connect()
                        rpc.update(start=start_time, **activity)
                        logging.info("Atividade ativada")
                    else:
                        # A atualização periódica também detecta falhas na conexão IPC.
                        rpc.update(start=start_time, **activity)
                else:
                    if rpc is not None:
                        disconnect(rpc, clear=True)
                        rpc = None
                        logging.info("Atividade removida")
                    start_time = None
            except Exception as error:
                logging.warning("Erro no monitor: %s", error)
                disconnect(rpc)
                rpc = None
            time.sleep(max(interval, 15) if rpc is not None else interval)
    finally:
        disconnect(rpc, clear=True)


if __name__ == "__main__":
    main()
