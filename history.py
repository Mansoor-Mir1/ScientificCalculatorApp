import os

class History:
    def __init__(self):
        self.__file = "history.txt"   # private, like private string in C#

    def save(self, expression, result):
        """Save one calculation to file."""
        with open(self.__file, "a") as f:
            f.write(f"{expression} = {result}\n")

    def show(self):
        """Your old show_history() function."""
        if not os.path.exists(self.__file):
            print("No history found!")
            return

        with open(self.__file, "r") as f:
            lines = f.readlines()

        if not lines:
            print("No history found!")
            return

        print("\n--- Calculation History ---")
        for line in reversed(lines):
            print(line.strip())
        print("---------------------------\n")

    def clear(self):
        """Your old clear_history() function."""
        with open(self.__file, "w") as f:
            pass
        print("History cleared!\n")