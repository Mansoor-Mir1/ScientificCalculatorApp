import math
import re
from history import History
from memory import Memory

class Calculator:
    def __init__(self):
        self.history = History()
        self.memory  = Memory()
        self.__allowed_chars = "0123456789+-*/%.()[]<>=! "
        self.__allowed_words = {"and", "or", "not", "True", "False"}

    def __clean_expression(self, expression):
        functions = ["sin", "cos", "tan", "sqrt", "log", "ln", "fact", "abs"]
        for func in functions:
            pattern     = func + r"(\d+\.?\d*)"
            replacement = func + r"(\1)"
            expression  = re.sub(pattern, replacement, expression)
        return expression

    def __safe_tan(self, x):
        """Returns None if tan is undefined, otherwise returns result."""
        if x % 180 == 90:
            print(f"  Error: tan({x}) is undefined (division by zero).")
            return None
        return math.tan(math.radians(x))

    def __resolve_functions(self, expression):
        math_functions = {
            "sin":  lambda x: math.sin(math.radians(x)),
            "cos":  lambda x: math.cos(math.radians(x)),
            "tan":  lambda x: self.__safe_tan(x),       # ← uses safe check
            "sqrt": lambda x: math.sqrt(x),
            "log":  lambda x: math.log10(x),
            "ln":   lambda x: math.log(x),
            "fact": lambda x: math.factorial(int(x)),
            "abs":  lambda x: abs(x),
        }
        for _ in range(10):
            changed = False
            for name, func in math_functions.items():
                pattern = name + r"\(([^()]+)\)"
                match   = re.search(pattern, expression)
                if match:
                    inner  = float(eval(match.group(1)))
                    result = func(inner)
                    if result is None:                   # ← error occurred
                        return None
                    expression = expression[:match.start()] + str(result) + expression[match.end():]
                    changed    = True
            if not changed:
                break
        return expression

    def __check_brackets(self, expression):
        count = 0
        for char in expression:
            if char in ("(", "["):  count += 1
            elif char in (")", "]"): count -= 1
            if count < 0: return False
        return count == 0

    def __check_operators(self, expression):
        if expression[0] in "*/":
            return False, "Expression cannot start with an operator."
        if expression[-1] in "+-*/":
            return False, "Expression cannot end with an operator."
        invalid_pairs = ["++", "--", "*/", "/*", "*+", "*-"]
        for pair in invalid_pairs:
            if pair in expression:
                return False, f"Invalid operator combination: '{pair}'"
        return True, ""

    def __check_dots(self, expression):
        tokens = re.findall(r"[\d.]+", expression)
        for token in tokens:
            if token.count(".") > 1:
                return False, f"Invalid number: '{token}'"
        return True, ""

    def __check_large_numbers(self, expression):
        pattern = r"(\d+)\s*\*\*\s*(\d+)"
        match   = re.search(pattern, expression)
        if match:
            base = int(match.group(1))
            exp  = int(match.group(2))
            if exp > 1000 or (base > 1 and exp > 999):
                return False, "Exponent too large. Max allowed is 1000."
        return True, ""

    def __validate(self, expression):
        for char in expression:
            if char not in self.__allowed_chars and not char.isalpha():
                return False, f"Invalid character: '{char}'"
        for word in expression.split():
            if word.isalpha() and word not in self.__allowed_words:
                return False, f"Invalid word: '{word}'"
        return True, ""

    def calculate(self, raw_expression):
        expression = raw_expression.strip()

        expression = expression.replace("m", str(self.memory.recall_value()))
        expression = self.__clean_expression(expression)

        if not self.__check_brackets(expression):
            print("  Error: Unbalanced brackets. Check your expression.")
            return

        op_valid, op_error = self.__check_operators(expression)
        if not op_valid:
            print(f"  Error: {op_error}")
            return

        dot_valid, dot_error = self.__check_dots(expression)
        if not dot_valid:
            print(f"  Error: {dot_error}")
            return

        large_valid, large_error = self.__check_large_numbers(expression)
        if not large_valid:
            print(f"  Error: {large_error}")
            return

        if re.search(r"\b0\s*\*\*\s*0\b", expression):
            print("  Error: 0 ** 0 is mathematically undefined.")
            return

        expression = self.__resolve_functions(expression)
        if expression is None:
            return

        valid, error = self.__validate(expression)
        if not valid:
            print(f"  {error}")
            return

        expression_for_eval = expression.replace("[", "(").replace("]", ")")

        try:
            result = eval(expression_for_eval)
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            print(f"  Result: {result}")
            self.history.save(raw_expression, result)
        except ZeroDivisionError:
            print("  Error: Division by zero is not allowed.")
        except Exception:
            print("  Error: Invalid expression.")