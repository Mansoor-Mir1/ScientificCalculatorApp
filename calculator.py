import math
import re
import ast
import operator
from history import History
from memory import Memory
from exceptions import CalculatorError


class Calculator:
    def __init__(self):
        self.history = History()
        self.memory  = Memory()
        self.__allowed_chars = "0123456789+-*/%.()[]<>=! "
        self.__allowed_words = {"and", "or", "not", "True", "False"}

    def __safe_eval(self, expression):
        """Safely evaluate a math expression using ast — no eval() used.

        Only allows: numbers, +  -  *  /  //  %  ** and unary +/-
        Raises CalculatorError for anything else.
        """
        ALLOWED_OPERATORS = {
            ast.Add:      operator.add,
            ast.Sub:      operator.sub,
            ast.Mult:     operator.mul,
            ast.Div:      operator.truediv,
            ast.FloorDiv: operator.floordiv,
            ast.Mod:      operator.mod,
            ast.Pow:      operator.pow,
            ast.UAdd:     operator.pos,
            ast.USub:     operator.neg,
        }

        def _eval(node):
            if isinstance(node, ast.Expression):
                return _eval(node.body)
            elif isinstance(node, ast.Constant):
                if isinstance(node.value, (int, float)):
                    return node.value
                raise CalculatorError("Invalid expression.")
            elif isinstance(node, ast.BinOp):
                op = type(node.op)
                if op not in ALLOWED_OPERATORS:
                    raise CalculatorError("Invalid operator.")
                left  = _eval(node.left)
                right = _eval(node.right)
                try:
                    return ALLOWED_OPERATORS[op](left, right)
                except ZeroDivisionError:
                    raise CalculatorError("Division by zero is not allowed.")
            elif isinstance(node, ast.UnaryOp):
                op = type(node.op)
                if op not in ALLOWED_OPERATORS:
                    raise CalculatorError("Invalid operator.")
                return ALLOWED_OPERATORS[op](_eval(node.operand))
            else:
                raise CalculatorError("Invalid expression.")

        try:
            tree = ast.parse(expression, mode="eval")
        except SyntaxError:
            raise CalculatorError("Invalid expression.")

        return _eval(tree)

    def __clean_expression(self, expression):
        """Add parentheses around bare function arguments: sin30 → sin(30)."""
        functions = ["sin", "cos", "tan", "sqrt", "log", "ln", "fact", "abs"]
        for func in functions:
            pattern     = func + r"(\d+\.?\d*)"
            replacement = func + r"(\1)"
            expression  = re.sub(pattern, replacement, expression)
        return expression

    def __safe_tan(self, x):
        """Raises CalculatorError if tan is undefined, otherwise returns result."""
        if x % 180 == 90:
            raise CalculatorError(f"tan({x}) is undefined (division by zero).")
        return math.tan(math.radians(x))

    def __resolve_functions(self, expression):
        """Replace named functions (sin, cos, …) with their numeric results."""
        math_functions = {
            "sin":  lambda x: math.sin(math.radians(x)),
            "cos":  lambda x: math.cos(math.radians(x)),
            "tan":  lambda x: self.__safe_tan(x),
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
                    inner  = float(self.__safe_eval(match.group(1)))
                    result = func(inner)
                    expression = (
                        expression[:match.start()]
                        + str(result)
                        + expression[match.end():]
                    )
                    changed = True
            if not changed:
                break
        return expression

    def __check_brackets(self, expression):
        count = 0
        for char in expression:
            if char in ("(", "["):   count += 1
            elif char in (")", "]"): count -= 1
            if count < 0:
                raise CalculatorError("Unbalanced brackets. Check your expression.")
        if count != 0:
            raise CalculatorError("Unbalanced brackets. Check your expression.")

    def __check_operators(self, expression):
        if not expression:
            raise CalculatorError("Empty expression.")
        if expression[0] in "*/":
            raise CalculatorError("Expression cannot start with an operator.")
        if expression[-1] in "+-*/":
            raise CalculatorError("Expression cannot end with an operator.")
        invalid_pairs = ["++", "--", "*/", "/*", "*+", "*-"]
        for pair in invalid_pairs:
            if pair in expression:
                raise CalculatorError(f"Invalid operator combination: '{pair}'")

    def __check_dots(self, expression):
        tokens = re.findall(r"[\d.]+", expression)
        for token in tokens:
            if token.count(".") > 1:
                raise CalculatorError(f"Invalid number: '{token}'")

    def __check_large_numbers(self, expression):
        pattern = r"(\d+)\s*\*\*\s*(\d+)"
        match   = re.search(pattern, expression)
        if match:
            base = int(match.group(1))
            exp  = int(match.group(2))
            if exp > 1000 or (base > 1 and exp > 999):
                raise CalculatorError("Exponent too large. Max allowed is 1000.")

    def __validate(self, expression):
        for char in expression:
            if char not in self.__allowed_chars and not char.isalpha():
                raise CalculatorError(f"Invalid character: '{char}'")
        for word in expression.split():
            if word.isalpha() and word not in self.__allowed_words:
                raise CalculatorError(f"Invalid word: '{word}'")

    def calculate(self, raw_expression):
        """Evaluate a math expression string.

        Raises:
            CalculatorError: for any invalid input or math error.
        """
        expression = raw_expression.strip()

        expression = expression.replace("m", str(self.memory.recall_value()))
        expression = self.__clean_expression(expression)

        self.__check_brackets(expression)
        self.__check_operators(expression)
        self.__check_dots(expression)
        self.__check_large_numbers(expression)

        if re.search(r"\b0\s*\*\*\s*0\b", expression):
            raise CalculatorError("0 ** 0 is mathematically undefined.")

        expression = self.__resolve_functions(expression)

        self.__validate(expression)

        expression_for_eval = expression.replace("[", "(").replace("]", ")")

        result = self.__safe_eval(expression_for_eval)
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        self.history.save(raw_expression, result)
        return result