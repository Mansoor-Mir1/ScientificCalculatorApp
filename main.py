from scientific_calculator import ScientificCalculator
from exceptions import CalculatorError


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
        return False
    return True


def print_result(value):
    """Central place to display any successful result."""
    print(f"  Result: {value}")


def print_error(message):
    """Central place to display any error message."""
    print(f"  Error: {message}")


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

        elif user_input == "history":
            calc.history.show()
            if not ask_next(): break

        elif user_input == "clear":
            calc.history.clear()
            if not ask_next(): break

        elif user_input == "memorystore":
            try:
                val = float(input("  Value to store: "))
                calc.memory.store(val)
            except ValueError:
                print_error("Please enter a valid number.")
            if not ask_next(): break

        elif user_input == "memoryrecall":
            calc.memory.recall()
            if not ask_next(): break

        elif user_input == "memoryclear":
            calc.memory.clear()
            if not ask_next(): break

        elif user_input == "deg":
            calc.angle_mode = "DEG"
            print("  Angle mode set to DEGREES")
            if not ask_next(): break

        elif user_input == "rad":
            calc.angle_mode = "RAD"
            print("  Angle mode set to RADIANS")
            if not ask_next(): break

        elif user_input.startswith(("sin ", "cos ", "tan ",
                                    "sqrt ", "log ", "ln ", "fact ")):
            parts = user_input.split()
            cmd   = parts[0]
            try:
                val = float(parts[1])
                if   cmd == "sin":  print_result(calc.sin(val))
                elif cmd == "cos":  print_result(calc.cos(val))
                elif cmd == "tan":  print_result(calc.tan(val))
                elif cmd == "sqrt": print_result(calc.sqrt(val))
                elif cmd == "log":  print_result(calc.log(val))
                elif cmd == "ln":   print_result(calc.ln(val))
                elif cmd == "fact": print_result(calc.factorial(val))
            except (ValueError, IndexError):
                print_error(f"Usage: {cmd} <number>   e.g. {cmd} 30")
            except CalculatorError as e:
                print_error(e)
            if not ask_next(): break

        elif user_input.startswith("pow "):
            parts = user_input.split()
            try:
                print_result(calc.power(float(parts[1]), float(parts[2])))
            except (ValueError, IndexError):
                print_error("Usage: pow <base> <exponent>   e.g. pow 2 8")
            except CalculatorError as e:
                print_error(e)
            if not ask_next(): break

        elif user_input in ("sin", "cos", "tan", "sqrt", "log", "ln", "fact"):
            try:
                prompt = "  Enter angle: " if user_input in ("sin", "cos", "tan") \
                         else "  Enter number: "
                val = float(input(prompt))
                fn  = getattr(calc, user_input if user_input != "fact"
                              else "factorial")
                print_result(fn(val))
            except ValueError:
                print_error("Please enter a valid number.")
            except CalculatorError as e:
                print_error(e)
            if not ask_next(): break

        elif user_input == "pow":
            try:
                base = float(input("  Enter base: "))
                exp  = float(input("  Enter exponent: "))
                print_result(calc.power(base, exp))
            except ValueError:
                print_error("Please enter valid numbers.")
            except CalculatorError as e:
                print_error(e)
            if not ask_next(): break

        else:
            try:
                print_result(calc.calculate(user_input))
            except CalculatorError as e:
                print_error(e)
            if not ask_next(): break

        show_menu(calc.angle_mode)


if __name__ == "__main__":
    main()