
class NexusBrain:
    def __init__(self):
        self.commands = {
            "help": self.show_help,
            "status": self.show_status,
            "learn": self.activate_learning,
            "focus": self.activate_focus,
        }

    def process(self, user_input):
        command = user_input.strip().lower()

        if not command:
            return

        if command in ("exit", "quit"):
            print("NEXUS > Shutting down. Goodbye!")
            return "exit"

        action = self.commands.get(command)

        if action:
            action()
        else:
            print(f"NEXUS > I don't understand: {user_input}")
            print("NEXUS > Try 'help' to see available commands.")

    def show_help(self):
        print("""
NEXUS COMMAND CENTER

  help    - Show available commands
  status  - Check system status
  learn   - Activate learning arm
  focus   - Activate productivity arm
  exit    - Shut down NEXUS
        """)

    def show_status(self):
        print("NEXUS > Brain: ONLINE")
        print("NEXUS > Learning arm: READY")
        print("NEXUS > Productivity arm: READY")
        print("NEXUS > Cloud AI: NOT CONNECTED")

    def activate_learning(self):
        from nexus.arms.learning import start_learning
        start_learning()

    def activate_focus(self):
        from nexus.arms.productivity import start_focus
        start_focus()
