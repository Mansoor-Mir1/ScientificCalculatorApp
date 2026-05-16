# Scientific Calculator App 🧮

A Python console application that performs both 
basic and scientific calculations. Built using 
Object-Oriented Programming (OOP) concepts with 
separate modules for clean and professional 
code structure.

---

## Features

- ✅ Basic operations — +, -, *, /, //, %, **
- ✅ Scientific operations — sin, cos, tan, 
  sqrt, log, ln, factorial, power, abs
- ✅ Angle mode — DEG and RAD support
- ✅ Memory system — store, recall, clear
- ✅ Calculation history — save and view
- ✅ Safe expression evaluation — no eval() used
- ✅ Custom exception handling
- ✅ Input validation and error messages
- ✅ Beautiful console menu interface

---

## Project Structure

| File | Description |
|------|-------------|
| main.py | Entry point of application |
| calculator.py | Basic calculator operations |
| scientific_calculator.py | Scientific operations |
| history.py | Calculation history tracking |
| memory.py | Memory store and recall |
| exceptions.py | Custom exception handling |

---

## How to Use

| Command | Example |
|---------|---------|
| Basic Math | 2+2  10*5  3**2 |
| Sin/Cos/Tan | sin 30  cos 45  tan 60 |
| Square Root | sqrt 144 |
| Logarithm | log 1000  ln 10 |
| Factorial | fact 5 |
| Power | pow 2 8 |
| Memory Store | memorystore |
| Memory Recall | memoryrecall |
| Memory Clear | memoryclear |
| Use Memory | 5 + m |
| Angle Mode | deg  rad |
| History | history |
| Clear History | clear |
| Exit | exit |

---

## How to Run

1. Clone the repository:
git clone https://github.com/Mansoor-Mir1/ScientificCalculatorApp.git
cd ScientificCalculatorApp

2. Run the program:
python main.py

---

## Project Highlights

- 🔒 **Safe evaluation** — uses AST parsing 
  instead of dangerous eval()
- 🧱 **OOP Design** — inheritance and 
  encapsulation used throughout
- ⚠️ **Edge cases handled** — tan undefined, 
  0**0, negative sqrt, large exponents
- 📁 **History saved** — calculations saved 
  to history.txt file
- 🧠 **Memory system** — store and reuse 
  values across calculations

---

## Technologies Used

- Python 3
- Built-in libraries only — math, re, ast, 
  operator, os
- No external dependencies required

---

## Author

Muhammad Mansoor
🔗 github.com/Mansoor-Mir1
