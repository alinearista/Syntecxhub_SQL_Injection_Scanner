
# SQL Injection Scanner — Local Security Testing Lab

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Flask](https://img.shields.io/badge/Framework-Flask-black)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)
![Testing](https://img.shields.io/badge/Testing-Pytest-green)
![Scanner Coverage](https://img.shields.io/badge/Scanner%20Coverage-100%25-green)

## Overview

A Python-based SQL injection detection prototype developed
as part of my cybersecurity internship at Syntecxhub.

The project demonstrates error-based vulnerability detection,
HTTP response analysis, secure database interactions,
automated testing, and structured security reporting within
a controlled local environment.

## Features

- Automated HTTP request handling
- SQL database error-signature detection
- Input validation
- HTTP response analysis
- Baseline and edge-case testing
- Timestamped JSON security reports
- Command-line interface (CLI)
- SQLite database integration
- Local Flask REST API
- Automated unit and integration testing
- GitHub Actions continuous integration

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Flask | Local REST API |
| SQLite | Relational database |
| Requests | HTTP communication |
| Pytest | Automated testing |
| Pytest-cov | Code coverage analysis |
| Argparse | Command-line interface |
| Git | Version control |
| GitHub Actions | Continuous integration |

## Project Structure

```text
Syntecxhub_SQL_Injection_Scanner/
├── .github/
│   └── workflows/
│       └── ci.yml
├── lab/
│   ├── __init__.py
│   ├── app.py
│   └── database.py
├── scanner/
│   ├── __init__.py
│   ├── detector.py
│   ├── engine.py
│   ├── reporter.py
│   └── validator.py
├── tests/
│   ├── __init__.py
│   ├── test_database.py
│   ├── test_detector.py
│   ├── test_engine.py
│   ├── test_integration.py
│   ├── test_reporter.py
│   └── test_validator.py
├── reports/
│   └── .gitkeep
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/alinearista/Syntecxhub_SQL_Injection_Scanner.git
cd Syntecxhub_SQL_Injection_Scanner
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Initialize the database:

```bash
python -m lab.database
```

Start the local Flask server:

```bash
python -m lab.app
```

Open a second terminal, activate the virtual environment,
and execute:

```bash
python main.py
```

Select specific predefined test inputs:

```bash
python main.py --ids 1 2 99
```

Run without generating a report:

```bash
python main.py --ids 2 --no-report
```

Display available commands:

```bash
python main.py --help
```

## Security Detection Methodology

The application examines HTTP response bodies for known
SQL database error signatures.

It records:

- HTTP status codes
- Response times
- Response lengths
- Returned record counts
- Matched database error signatures
- Input validation results
- Potential security findings

Database error signatures are treated as indicators rather
than definitive evidence of SQL injection.

## Automated Testing

Run the test suite:

```bash
python -m pytest -v
```

Generate a coverage report:

```bash
python -m pytest --cov=scanner --cov=lab --cov-branch --cov-report=term-missing --cov-report=html
```

### Local Coverage Results

| Metric | Result |
|---|---:|
| Scanner package coverage | 100% |
| Combined statement coverage | 98% |
| Combined branch coverage | 83% |
| Combined statement and branch coverage | 96% |

Coverage measurements include the scanner and lab packages,
but exclude the main CLI entry point.

### Testing Methodologies

- Unit testing
- Integration testing
- Parameterized testing
- Positive and negative testing
- Boundary testing
- Mocking
- Exception handling
- Database schema validation
- Data integrity testing
- Test isolation
- Regression testing

## Security Controls

- Localhost-only HTTP destination
- Restricted command-line test inputs
- Parameterized SQL queries
- HTTP request timeouts
- Disabled automatic redirects
- Disabled Flask debugger
- Isolated test databases

## Limitations

This project is an educational error-signature detection
prototype, not a production penetration testing tool.

Positive detection scenarios use controlled simulated
database error responses.

The application does not establish exploitability or
guarantee the absence of SQL injection vulnerabilities.

Code coverage measures execution of source code, not
vulnerability detection accuracy.

## Future Improvements

- Automated CLI testing
- Expanded controlled response fixtures
- Improved false-positive classification
- Enhanced report visualization
- Dependency version management
- Additional security regression tests

## Ethical Use

This project is intended exclusively for educational
purposes and authorized security testing in controlled
environments.

## Author

**Aline Arista**

Software Development Engineering Student |
AI Evaluation | Quality Assurance | Cybersecurity

GitHub: https://github.com/alinearista

Developed as part of the Syntecxhub Cybersecurity Internship.
