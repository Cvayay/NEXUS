
from nexus.core.brain import NexusBrain


def main():
    print("""
    ╔══════════════════════════════╗
    ║          N E X U S           ║
    ║     One Mind. Multiple Arms.  ║
    ╚══════════════════════════════╝
    """)

    brain = NexusBrain()

    print("NEXUS > System online.")
    print("NEXUS > Central brain initialized.")
    print("NEXUS > Type 'help' for commands.")

    while True:
        try:
            command = input("\nYou > ")
            result = brain.process(command)

            if result == "exit":
                break

        except KeyboardInterrupt:
            print("\nNEXUS > Interrupted. Shutting down.")
            break


if __name__ == "__main__":
    main()
