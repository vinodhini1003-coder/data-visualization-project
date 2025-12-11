# viz.py
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA = Path("data") / "data.csv"
OUT = Path("visuals")
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)

# 1) Histogram of marks
plt.figure(figsize=(6,4))
df['Marks'].plot(kind='hist', bins=8)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(OUT / "marks_hist.png")
plt.close()

# 2) Bar chart: average marks by Department
plt.figure(figsize=(6,4))
df.groupby('Department')['Marks'].mean().plot(kind='bar')
plt.title("Average Marks by Department")
plt.xlabel("Department")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.savefig(OUT / "avg_marks_by_dept.png")
plt.close()

# 3) Boxplot for marks
plt.figure(figsize=(6,4))
df.boxplot(column='Marks', by='Department')
plt.title("Marks by Department (boxplot)")
plt.suptitle("")  # remove automatic subtitle
plt.xlabel("Department")
plt.ylabel("Marks")
plt.tight_layout()
plt.savefig(OUT / "marks_boxplot.png")
plt.close()

print("Saved visuals to", OUT.resolve())
