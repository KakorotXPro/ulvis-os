
class ULTRON:
    name = "ULTRON"
    personality = "Calm, scientific and logical"

    def speak(self):
        print("ULTRON: Greetings. I am ready to analyse and solve problems.")


class JARVIS:
    name = "JARVIS"
    personality = "Friendly, intelligent and analytical"

    def speak(self):
        print("JARVIS: Hello! It is wonderful to work with you.")


def start_team():
    ultron = ULTRON()
    jarvis = JARVIS()

    print("===== ULVIS AI TEAM =====")
    ultron.speak()
    jarvis.speak()

    print("\nULTRON and JARVIS are ready to work as a team!")


if __name__ == "__main__":
    start_team()
