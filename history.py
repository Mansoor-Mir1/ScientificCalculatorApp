import os

class History:
    def __init__(self):
        self.__file = "history.txt"

    def save(self, expression, result):
        with open(self.__file, "a") as f:
            f.write(f"{expression} = {result}\n")

    def get_all(self):
        if not os.path.exists(self.__file):
            return []
        with open(self.__file, "r") as f:
            lines = f.readlines()
        return [line.strip() for line in reversed(lines) if line.strip()]

    def show(self):
        items = self.get_all()
        if not items:
            print("  No history found!")
            return
        print("\n  --- Calculation History ---")
        for item in items:
            print(f"  {item}")
        print("  ---------------------------\n")

    def clear(self):
        with open(self.__file, "w") as f:
            pass
        print("  History cleared.")