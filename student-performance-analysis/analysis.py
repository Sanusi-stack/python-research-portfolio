import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import spearmanr, kruskal

from pathlib import Path

df = pd.read_csv("data/student-mat.csv", sep=";")

output = Path("outputs")
figures = output / "figures"

figures.mkdir(parents=True, exist_ok=True)

print("STUDENT PERFORMANCE ANALYSIS")
print("Records:", len(df))
print("Variables:", len(df.columns))

print("\nMissing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())

print("\nGrade statistics:")
print(df[["G1", "G2", "G3"]].describe().round(2))

# GROUP ANALYSIS

print("\nAVERAGE FINAL GRADE BY STUDY TIME")

study_summary = df.groupby("studytime")["G3"].agg(
    ["count", "mean", "median"]
)

print(study_summary.round(2))

study_summary.to_csv(output / "studytime_summary.csv")

# CORRELATION ANALYSIS

print("\nCORRELATION WITH FINAL GRADE")

for variable in ["studytime", "absences", "G1", "G2"]:
    r, p = spearmanr(df[variable], df["G3"])
    print(variable, "Correlation:", round(r, 3), "p-value:", round(p, 4))

# STATISTICAL TEST

groups = [
    group["G3"].values
    for _, group in df.groupby("studytime")
]

statistic, p_value = kruskal(*groups)

print("\nKRUSKAL-WALLIS TEST")
print("Statistic:", round(statistic, 3))
print("P-value:", round(p_value, 4))

# VISUALISATION 1: GRADE DISTRIBUTION

sns.set_theme(style="whitegrid")

plt.figure(figsize=(8, 5))
sns.histplot(df["G3"], bins=11, kde=True)
plt.title("Distribution of Final Student Grades")
plt.xlabel("Final grade out of 20")
plt.savefig(output / "grade_distribution.png", dpi=300)
plt.close()

# VISUALISATION 2: STUDY TIME

plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="studytime", y="G3")
plt.title("Study Time and Final Academic Performance")
plt.xlabel("Weekly study-time category")
plt.ylabel("Final grade")
plt.savefig(output / "studytime_vs_grades.png", dpi=300)
plt.close()

# VISUALISATION 3: ABSENCES

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="absences", y="G3", alpha=0.6)
plt.title("School Absences and Final Grades")
plt.savefig(output / "absences_vs_grades.png", dpi=300)
plt.close()

# VISUALISATION 4: CORRELATION HEATMAP

plt.figure(figsize=(8, 6))
sns.heatmap(
    df[["G1", "G2", "G3", "studytime", "absences"]].corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("Student Performance Correlation Heatmap")
plt.savefig(output / "correlation_heatmap.png", dpi=300)
plt.close()

print("\nANALYSIS COMPLETED SUCCESSFULLY")
print("Results saved in:", output.resolve())
