
import json
from pathlib import Path

def boot_ulvis():
    print("""
    ==========================
          ULVIS OS
       GENESIS BOOT MANAGER
    ==========================
    """)

    config_file = Path(__file__).with_name("config.json")

    print("[1/4] Loading system configuration...")

    with open(config_file, "r", encoding="utf-8") as file:
        config = json.load(file)

    print("[2/4] Initializing system...")
    print("[3/4] Preparing AI teammates...")
    print("[4/4] Starting ULVIS services...")

    print("\nSYSTEM READY!")
    print("Operating System:", config["os_name"])
    print("Version:", config["version"])
    print("Welcome to ULVIS!")

if __name__ == "__main__":
    boot_ulvis()
