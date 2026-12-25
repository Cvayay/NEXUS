
import time


def start_focus():
    print("\nNEXUS > Focus mode activated.")

    try:
        minutes = float(input("NEXUS > Focus duration (minutes): "))

        if not 0 < minutes <= 180:
            print("NEXUS > Choose a duration between 0 and 180 minutes.")
            return

        seconds = int(minutes * 60)

        print("\nNEXUS > Focus session started!")

        while seconds > 0:
            mins, secs = divmod(seconds, 60)
            print(f"\rTime remaining: {mins:02d}:{secs:02d}", end="", flush=True)
            time.sleep(1)
            seconds -= 1

        print("\nNEXUS > Focus session completed!")

    except ValueError:
        print("NEXUS > Please enter a valid number.")

    except KeyboardInterrupt:
        print("\nNEXUS > Focus session stopped.")
