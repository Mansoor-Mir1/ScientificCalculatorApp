from history import History
from ScientificCalculator.CalculatorApp.memory import Memory

class Calculator:
    def __init__(self):
        self.history = History()   # composition, like new History() in C#
        self.memory  = Memory()

        self.__allowed_chars = "0123456789+-*/%.()[]<>=! "
        self.__allowed_words = {"and", "or", "not", "True", "False"}

    def __validate(self, expression):
        """Private method — your old validation logic."""
        for char in expression:
            if char not in self.__allowed_chars and not char.isalpha():
                print(f"Invalid character: '{char}'")
                return False

        for word in expression.split():
            if word.isalpha() and word not in self.__allowed_words:
                print(f"Invalid word: '{word}'")
                return False

        return True

    def calculate(self, raw_expression):
        """Your old calculate() function, now a method."""
        expression = raw_expression.strip()

        if not self.__validate(expression):
            return

        expression_for_eval = expression.replace('[', '(').replace(']', ')')

        try:
            result = eval(expression_for_eval)

            if isinstance(result, float) and result.is_integer():
                result = int(result)

            print(f"Result: {result}")
            self.history.save(expression, result)   # auto-save now!

        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")
        except Exception:
            print("Invalid expression! Please check your syntax.")