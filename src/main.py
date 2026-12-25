
def main():
    print("""
    ╔══════════════════════════════╗
    ║          N E X U S           ║
    ║     One Mind. Multiple Arms.  ║
    ╚══════════════════════════════╝
    """)

    print("NEXUS > System online.")
    print("NEXUS > Type 'help' for commands.")

    while True:
        command = input("\nYou > ").strip().lower()

        if command == "exit":
            print("NEXUS > Shutting down. Goodbye!")
            break

        elif command == "help":
            print("  learn - Start learning mode")
            print("  focus - Start focus mode")


        elif command == "learn":
            print("NEXUS > Learning mode activated.")
            print("NEXUS > What are we learning today?")

        elif command == "focus":
            print("NEXUS > Focus mode activated.")
            print("NEXUS > Ready when you are.")

        else:
            print("NEXUS > Unknown command.")


if __name__ == "__main__":
    main()
