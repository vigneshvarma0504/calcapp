🧮 CalcApp — Professional Command-Line Calculator






A modular, professional-grade command-line calculator built in Python.
Designed with clean architecture, comprehensive unit testing, and continuous integration for 100% coverage.

🚀 Features

REPL interface: continuous user interaction with commands like add, sub, mul, and div.

Error handling: handles invalid inputs, missing arguments, and division by zero gracefully.

Command history: keeps track of all calculations in the current session.

Clean architecture: modular design with separation of concerns (operations, calculations, CLI).

Fully tested: 100% test coverage enforced via pytest + GitHub Actions.

🧱 Project Structure
calcproj/
│
├── src/
│   └── calcapp/
│       ├── __init__.py
│       ├── operation.py        # Core arithmetic functions
│       ├── calculation.py      # Calculation objects & history
│       └── cli.py              # Command-line REPL interface
│
├── tests/
│   ├── test_operations.py
│   ├── test_calculations.py
│   ├── test_cli.py
│   ├── test_cli_branches.py
│   └── test_cli_empty.py
│
├── pyproject.toml              # Project metadata for setuptools
├── pytest.ini                  # Pytest config (enforces 100% coverage)
├── requirements-dev.txt        # Dev dependencies
└── .github/
    └── workflows/
        └── python-app.yml      # CI workflow for automated testing

⚙️ Setup & Installation (Windows)
1. Clone the repository
git clone https://github.com/<yourusername>/calcapp.git
cd calcapp

2. Create and activate a virtual environment
py -3 -m venv .venv
.\.venv\Scripts\Activate

3. Install dependencies
pip install --upgrade pip
pip install -r requirements-dev.txt
pip install -e .

🧪 Run Tests and Check Coverage
python -m pytest


If you want to see the full coverage report:

pytest --cov=calcapp --cov-report=term-missing


The build will fail if coverage < 100% (as configured in pytest.ini).

💻 Run the Calculator
# Run via installed CLI
calc

# Or directly via Python
python -m calcapp.cli


Example session:

calc> add 2 3
2.0 + 3.0 = 5.0
calc> history
1: 2.0 + 3.0 = 5.0
calc> exit

🧰 Available Commands
Command	Description
add a b or + a b	Add two numbers
sub a b or - a b	Subtract b from a
mul a b or * a b	Multiply a and b
div a b or / a b	Divide a by b
history	Show all past calculations
clear	Clear the calculation history
help	Show command reference
exit or quit	Exit the calculator
🧩 Continuous Integration

The GitHub Actions workflow (.github/workflows/python-app.yml) automatically:

Installs dependencies

Runs pytest with coverage

Fails the build if coverage < 100%

🧠 Learning Outcomes

Practiced object-oriented design and modular programming in Python

Implemented comprehensive test coverage with pytest and pytest-cov

Applied CI/CD principles with GitHub Actions

Demonstrated both LBYL and EAFP error-handling paradigms
