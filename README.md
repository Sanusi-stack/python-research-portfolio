# Python Research Portfolio

A collection of Python projects demonstrating applied programming, data processing, research methods and software testing.

## Project 1: Privacy Data Screening Demonstration

A small Python demonstration that uses regular expressions to identify and redact simple email addresses and phone number patterns in text.

### Features

- Email address pattern matching and redaction.
- Basic phone number pattern matching and redaction.
- Text processing using Python's built-in `re` module.
- Automated unit testing with pytest.

### Technologies

- Python 3
- Regular Expressions (re)
- pytest

### Running the tests

Activate the virtual environment and run:

`python -m pytest -v`

### Limitations

This is an educational demonstration, not a production-grade privacy or personal data detection system. Its regular expressions do not identify every possible email address or phone number format and may produce false positives or false negatives.

It uses synthetic example data and does not contain VOX production code.

### Development note

AI assistance was used during development. The code is intended to be reviewed, understood and further developed by the portfolio author.

## Project 2: Student Performance Analysis

A reproducible Python research project exploring factors associated with mathematics performance using the UCI Student Performance dataset.

### Features

- Dataset inspection and validation.
- Descriptive statistical analysis.
- Spearman rank correlation.
- Kruskal-Wallis statistical testing.
- Four data visualisations.
- Research report discussing findings and limitations.

### Technologies

- Python 3
- Pandas
- Matplotlib
- Seaborn
- SciPy

### Key Findings

The analysis examines associations between study time, school absences, earlier assessment grades and final mathematics performance.

It includes statistical interpretation and acknowledges the limitations of observational data.

### Project Files

See the [Student Performance Analysis project](student-performance-analysis/) for the source code, dataset, results and instructions.
