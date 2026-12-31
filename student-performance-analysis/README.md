# Student Performance Analysis

A reproducible Python data analysis project exploring factors associated with students' mathematics performance using the UCI Student Performance dataset.

## Research Questions

1. Is weekly study time associated with students' final mathematics grades?
2. Is school absence associated with final academic performance?
3. How strongly are earlier assessment grades associated with final grades?

## Dataset

- **Source:** UCI Machine Learning Repository
- **Dataset:** Student Performance
- **Observations:** 395 students
- **Variables:** 33
- **Subset:** Mathematics (`student-mat.csv`)

The analysed dataset contained no missing values or duplicate records.

**Citation:**

Cortez, P. (2008). *Student Performance*. UCI Machine Learning Repository.  
https://doi.org/10.24432/C5TG7T

## Tools and Libraries

- Python
- Pandas
- Matplotlib
- Seaborn
- SciPy

## Methods

- Data inspection and validation
- Descriptive statistical analysis
- Spearman rank correlation
- Kruskal-Wallis statistical test
- Data visualisation

## Key Findings

- Mean final mathematics grade: **10.42 out of 20**.
- Study time had a weak positive correlation with final grade (Spearman's rho = 0.105, p = 0.0367).
- The Kruskal-Wallis comparison across study-time categories was not statistically significant at the 0.05 level (p = 0.0556).
- Absences showed virtually no monotonic correlation with final grades (rho = 0.018, p = 0.7254).
- Earlier assessment grades were strongly associated with final grades (G1: rho = 0.878; G2: rho = 0.957).

The correlation tests were not adjusted for multiple comparisons. The findings are observational and do not establish causation.

## Project Structure

```text
student-performance-analysis/
├── data/
│   └── student-mat.csv
├── outputs/
│   ├── studytime_summary.csv
│   ├── grade_distribution.png
│   ├── studytime_vs_grades.png
│   ├── absences_vs_grades.png
│   └── correlation_heatmap.png
├── analysis.py
├── research_report.md
├── requirements.txt
└── README.md
```

## How to Run

Clone the repository and navigate into this project directory.

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the analysis:

```bash
python analysis.py
```

The analysis generates summary statistics, a study-time CSV file and four visualisations in the `outputs/` directory.

## Limitations

- The analysis uses observational data from one mathematics dataset.
- The sample may not represent other schools or populations.
- G1 and G2 are earlier assessments from the same academic year as G3.
- Correlation does not establish causation.
- Further work could explore confounding variables and multivariable statistical models.

## Licence and Attribution

The dataset is attributed to the UCI Machine Learning Repository and its original authors. Please consult the dataset's repository record for licence and reuse conditions.

This repository contains an independent educational research and coding demonstration.
