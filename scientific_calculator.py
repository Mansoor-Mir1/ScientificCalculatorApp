import math
from calculator import Calculator

class ScientificCalculator(Calculator):
    def __init__(self):
        super().__init__()
        self.angle_mode = "DEG"
        self.__max_fact = 1000       # fix #16 — factorial limit

    def __to_rad(self, angle):
        return math.radians(angle) if self.angle_mode == "DEG" else angle

    def __is_tan_undefined(self, x):
        """Fix #6 — tan(90), tan(270) etc. are undefined in DEG mode."""
        if self.angle_mode == "DEG":
            return (x % 180 == 90)
        else:
            # in RAD mode check if cos is effectively zero
            return abs(math.cos(x)) < 1e-10

    def sin(self, x):
        result = round(math.sin(self.__to_rad(x)), 6)
        print(f"  Result: {result}")
        self.history.save(f"sin({x})", result)

    def cos(self, x):
        result = round(math.cos(self.__to_rad(x)), 6)
        print(f"  Result: {result}")
        self.history.save(f"cos({x})", result)

    def tan(self, x):
        if self.__is_tan_undefined(x):                          # fix #6
            print(f"  Error: tan({x}) is undefined (division by zero).")
            return
        result = round(math.tan(self.__to_rad(x)), 6)
        print(f"  Result: {result}")
        self.history.save(f"tan({x})", result)

    def sqrt(self, x):
        if x < 0:
            print("  Error: Cannot sqrt a negative number.")
            return
        result = round(math.sqrt(x), 6)
        print(f"  Result: {result}")
        self.history.save(f"sqrt({x})", result)

    def power(self, base, exp):
        if base == 0 and exp == 0:                              # fix #7
            print("  Error: 0 ** 0 is mathematically undefined.")
            return
        if exp > 1000:                                          # fix #17
            print("  Error: Exponent too large. Max allowed is 1000.")
            return
        result = base ** exp
        print(f"  Result: {result}")
        self.history.save(f"{base}^{exp}", result)

    def log(self, x, base=10):
        if x <= 0:
            print("  Error: log requires a positive number.")
            return
        result = round(math.log(x, base), 6)
        print(f"  Result: {result}")
        self.history.save(f"log({x})", result)

    def ln(self, x):
        if x <= 0:
            print("  Error: ln requires a positive number.")
            return
        result = round(math.log(x), 6)
        print(f"  Result: {result}")
        self.history.save(f"ln({x})", result)

    def factorial(self, n):
        if n < 0:
            print("  Error: No factorial for negative numbers.")
            return
        if n != int(n):                                         # fix #16
            print("  Error: Factorial only works on whole numbers.")
            return
        if n > self.__max_fact:                                 # fix #16
            print(f"  Error: Number too large. Max factorial allowed is {self.__max_fact}.")
            return
        result = math.factorial(int(n))
        print(f"  Result: {result}")
        self.history.save(f"{n}!", result)