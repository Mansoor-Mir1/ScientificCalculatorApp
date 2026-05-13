from calculator import Calculator

def main():
    calc = Calculator()    # create one object, like new Calculator() in C#

    print("--- Calculator ---")
    print("Commands: history | clear | memorystore | memoryrecall | memoryclear | exit\n")

    while True:
        user_input = input("Enter expression or command: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        elif user_input.lower() == "history":
            calc.history.show()
        elif user_input.lower() == "clear":
            calc.history.clear()
        elif user_input.lower() == "memorystore":
            val = input("Value to store: ")
            calc.memory.store(float(val))
        elif user_input.lower() == "memoryrecall":
            calc.memory.recall()
        elif user_input.lower() == "memoryclear":
            calc.memory.clear()
        elif user_input == "":
            continue
        else:
            calc.calculate(user_input)

if __name__ == "__main__":
    main()