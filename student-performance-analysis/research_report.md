# Student Performance: Research Report

## 1. Introduction

This project explores factors associated with student
academic performance using the UCI Student Performance
dataset.

The analysis focuses on study time, school absences,
previous grades and final academic outcomes.

## 2. Dataset

Source: UCI Machine Learning Repository.
Dataset: Student Performance.
Mathematics records analysed: 395.
Variables: 33.

The dataset contained no missing values or duplicate
rows in the analysed sample.

## 3. Methodology

Python was used for data analysis and visualisation.

Libraries:
- Pandas
- Matplotlib
- Seaborn
- SciPy

Methods included descriptive statistics, Spearman
rank correlation and the Kruskal-Wallis test.

## 4. Findings

The mean final grade was 10.42 out of 20.

Study-time category 1 had a mean final grade of 10.05,
while category 3 had a mean of 11.40.

The Spearman correlation between study time and final
grade was 0.105 (p = 0.0367).

The Kruskal-Wallis test comparing study-time categories
returned p = 0.0556. This did not meet the conventional
0.05 significance threshold.

Previous grades were strongly associated with final
grades:
- G1: 0.878
- G2: 0.957

Absences had a very weak association with final grades
(rho = 0.018, p = 0.7254).

## 5. Interpretation

Previous assessment grades showed the strongest
associations with final academic performance.

Study time showed a weak positive association, but
the group comparison did not reach conventional
statistical significance.

No meaningful monotonic association between
absences and final grades was detected.

These findings describe associations, not causation.

## 6. Limitations

The analysis uses observational data from one
mathematics dataset.

The sample contains 395 students and may not
represent other schools or populations.

G1 and G2 are earlier assessments from the same
academic year as G3. Their strong association with
G3 should therefore be interpreted cautiously.

The correlation tests are unadjusted for multiple
comparisons.

Further analysis could explore confounding variables,
effect sizes and multivariable models.

## 7. Conclusion

This project demonstrates a reproducible Python
workflow for exploring educational data, conducting
statistical analysis and communicating findings.

## 8. Reference

Cortez, P. (2008). Student Performance.
UCI Machine Learning Repository.

https://doi.org/10.24432/C5TG7T
