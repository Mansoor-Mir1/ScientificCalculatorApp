from scientific_calculator import ScientificCalculator

def show_menu(angle_mode):
    print("\n╔══════════════════════════════════════╗")
    print("║       🧮 Scientific Calculator        ║")
    print("╠══════════════════════════════════════╣")
    print("║  Basic    : 2+2  10*5  3**2  10//3   ║")
    print("║  Memory   : memorystore               ║")
    print("║           : memoryrecall              ║")
    print("║           : memoryclear               ║")
    print("║  Use in   : 5 + m  (m = memory value) ║")
    print("║  Science  : sin 30  cos 45  tan 60    ║")
    print("║           : sqrt 144  log 1000        ║")
    print("║           : ln 10  fact 5             ║")
    print("║           : pow 2 8                   ║")
    print("║  Angle    : deg  rad                  ║")
    print("║  History  : history  clear            ║")
    print("║  Exit     : exit                      ║")
    print("╠══════════════════════════════════════╣")
    print(f"║  Angle mode : {angle_mode:<24}║")
    print("╚══════════════════════════════════════╝\n")

def ask_next():
    choice = input("  Do you want to perform another operation? (yes/no): ").strip().lower()
    if choice in ("no", "n"):
        print("\n  Goodbye!")
        return False       # ← exit signal
    return True            # ← continue signal

def main():
    calc = ScientificCalculator()
    show_menu(calc.angle_mode)

    while True:
        user_input = input(">>> ").strip().lower()

        if user_input == "":
            continue

        elif user_input == "exit":
            print("\n  Goodbye!")
            break

        # --- history ---
        elif user_input == "history":
            calc.history.show()
            if not ask_next(): break

        elif user_input == "clear":
            calc.history.clear()
            if not ask_next(): break

        # --- memory ---
        elif user_input == "memorystore":
            val = input("  Value to store: ")
            calc.memory.store(float(val))
            if not ask_next(): break

        elif user_input == "memoryrecall":
            calc.memory.recall()
            if not ask_next(): break

        elif user_input == "memoryclear":
            calc.memory.clear()
            if not ask_next(): break

        # --- angle mode ---
        elif user_input == "deg":
            calc.angle_mode = "DEG"
            print("  Angle mode set to DEGREES")
            if not ask_next(): break

        elif user_input == "rad":
            calc.angle_mode = "RAD"
            print("  Angle mode set to RADIANS")
            if not ask_next(): break

        # --- smart command parser (e.g. sin 30, sqrt 144, pow 2 8) ---
        elif user_input.startswith(("sin ", "cos ", "tan ",
                                    "sqrt ", "log ", "ln ", "fact ")):
            parts = user_input.split()
            cmd   = parts[0]
            if len(parts) < 2:
                print("  Please provide a value. Example: sin 30")
                if not ask_next(): break
                show_menu(calc.angle_mode)
                continue
            try:
                val = float(parts[1])
                if   cmd == "sin":  calc.sin(val)
                elif cmd == "cos":  calc.cos(val)
                elif cmd == "tan":  calc.tan(val)
                elif cmd == "sqrt": calc.sqrt(val)
                elif cmd == "log":  calc.log(val)
                elif cmd == "ln":   calc.ln(val)
                elif cmd == "fact": calc.factorial(val)
            except ValueError:
                print("  Invalid value. Please enter a number.")
            if not ask_next(): break

        elif user_input.startswith("pow "):
            parts = user_input.split()
            if len(parts) < 3:
                print("  Usage: pow 2 8")
                if not ask_next(): break
                show_menu(calc.angle_mode)
                continue
            try:
                calc.power(float(parts[1]), float(parts[2]))
            except ValueError:
                print("  Invalid values. Example: pow 2 8")
            if not ask_next(): break

        # --- single word commands ---
        elif user_input == "sin":
            x = float(input("  Enter angle: "))
            calc.sin(x)
            if not ask_next(): break

        elif user_input == "cos":
            x = float(input("  Enter angle: "))
            calc.cos(x)
            if not ask_next(): break

        elif user_input == "tan":
            x = float(input("  Enter angle: "))
            calc.tan(x)
            if not ask_next(): break

        elif user_input == "sqrt":
            x = float(input("  Enter number: "))
            calc.sqrt(x)
            if not ask_next(): break

        elif user_input == "pow":
            base = float(input("  Enter base: "))
            exp  = float(input("  Enter exponent: "))
            calc.power(base, exp)
            if not ask_next(): break

        elif user_input == "log":
            x = float(input("  Enter number: "))
            calc.log(x)
            if not ask_next(): break

        elif user_input == "ln":
            x = float(input("  Enter number: "))
            calc.ln(x)
            if not ask_next(): break

        elif user_input == "fact":
            n = float(input("  Enter number: "))
            calc.factorial(n)
            if not ask_next(): break

        # --- default: math expression ---
        else:
            calc.calculate(user_input)
            if not ask_next(): break

        show_menu(calc.angle_mode)

if __name__ == "__main__":
    main()