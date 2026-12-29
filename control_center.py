
import json
from pathlib import Path

print("""
╦ ╦╦  ╦  ╦╔═╗
║ ║║  ║  ║╚═╗
╚═╝╩═╝╩  ╩╚═╝

       ULVIS OS
    GENESIS CONTROL CENTER
""")

config_path = Path(__file__).with_name("config.json")

with open(config_path, "r", encoding="utf-8") as file:
    config = json.load(file)

print("System:", config["os_name"])
print("Version:", config["version"])
print("Codename:", config["codename"])

while True:
    print("\n===== CONTROL CENTER =====")
    print("1. System information")
    print("2. Meet ULTRON")
    print("3. Meet JARVIS")
    print("4. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        print(json.dumps(config, indent=4))

    elif choice == "2":
        print("ULTRON: Systems analysis initiated.")

    elif choice == "3":
        print("JARVIS: Good day! How may I assist you?")

    elif choice == "4":
        print("ULVIS shutting down. Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
