
import time
import json

ULVIS = {
    "name": "ULVIS OS",
    "version": "0.1.0",
    "codename": "GENESIS",
    "team": ["ULTRON", "JARVIS"]
}

def banner():
    print("""
╦ ╦╦  ╦  ╦╔═╗
║ ║║  ║  ║╚═╗
╚═╝╩═╝╩  ╩╚═╝

    ULVIS OS - GENESIS
    Your Future. Your OS.
    """)

def ultron():
    print("ULTRON: Greetings. Systems analysis initiated.")

def jarvis():
    print("JARVIS: Hello! How can I help you today?")

def system_info():
    print(json.dumps(ULVIS, indent=4))

def main():
    banner()

    while True:
        print("\n===== ULVIS CONTROL CENTER =====")
        print("1. System information")
        print("2. Talk to ULTRON")
        print("3. Talk to JARVIS")
        print("4. Shutdown")

        choice = input("\nChoose an option: ")

        if choice == "1":
            system_info()
        elif choice == "2":
            ultron()
        elif choice == "3":
            jarvis()
        elif choice == "4":
            print("ULVIS shutting down. Goodbye!")
            break
        else:
            print("Invalid command. Try again.")

if __name__ == "__main__":
    main()
