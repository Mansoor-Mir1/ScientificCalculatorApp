import math
from calculator import Calculator
from exceptions import CalculatorError


class ScientificCalculator(Calculator):

    MAX_EXPONENT = 1000

    def __init__(self):
        super().__init__()
        self.angle_mode = "DEG"

    def __to_rad(self, angle):
        return math.radians(angle) if self.angle_mode == "DEG" else angle

    def __is_tan_undefined(self, x):
        if self.angle_mode == "DEG":
            return x % 180 == 90
        else:
            return abs(math.cos(x)) < 1e-10

    def sin(self, x):
        result = round(math.sin(self.__to_rad(x)), 6)
        self.history.save(f"sin({x})", result)
        return result

    def cos(self, x):
        result = round(math.cos(self.__to_rad(x)), 6)
        self.history.save(f"cos({x})", result)
        return result

    def tan(self, x):
        if self.__is_tan_undefined(x):
            raise CalculatorError(f"tan({x}) is undefined (division by zero).")
        result = round(math.tan(self.__to_rad(x)), 6)
        self.history.save(f"tan({x})", result)
        return result

    def sqrt(self, x):
        if x < 0:
            raise CalculatorError("Cannot take the square root of a negative number.")
        result = round(math.sqrt(x), 6)
        self.history.save(f"sqrt({x})", result)
        return result

    def power(self, base, exp):
        if base == 0 and exp == 0:
            raise CalculatorError("0 ** 0 is mathematically undefined.")
        if exp > self.MAX_EXPONENT:
            raise CalculatorError(
                f"Exponent too large. Max allowed is {self.MAX_EXPONENT}."
            )
        result = base ** exp
        self.history.save(f"{base}^{exp}", result)
        return result

    def log(self, x, base=10):
        if x <= 0:
            raise CalculatorError("log requires a positive number.")
        result = round(math.log(x, base), 6)
        self.history.save(f"log({x})", result)
        return result

    def ln(self, x):
        if x <= 0:
            raise CalculatorError("ln requires a positive number.")
        result = round(math.log(x), 6)
        self.history.save(f"ln({x})", result)
        return result

    def factorial(self, n):
        if n < 0:
            raise CalculatorError("No factorial for negative numbers.")
        if n != int(n):
            raise CalculatorError("Factorial only works on whole numbers.")
        if n > self.MAX_EXPONENT:
            raise CalculatorError(
                f"Number too large. Max factorial allowed is {self.MAX_EXPONENT}."
            )
        result = math.factorial(int(n))
        self.history.save(f"{int(n)}!", result)
        return result