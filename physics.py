import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data = {
    "Year": ["J2018", "J2019", "N2020", "N2021", "J2022", "J2023", "J2024", "J2025"],
    "p1": [83, 88, 84, 83, 83, 74, 72, 75],
    "p2": [81, 87, 82, 78, 79, 81, 84, 64],
    "p3": [79, 79, 79, 76, 70, 80, 73, 68]
}

df = pd.DataFrame(data)

# Plot with markers
plt.plot(df["Year"], df["p1"], label="Paper 1", marker="o")
plt.plot(df["Year"], df["p2"], label="Paper 2", marker="o")
plt.plot(df["Year"], df["p3"], label="Paper 3", marker="o")

# Force y-axis to show every integer tick between min and max
y_min = df[["p1","p2","p3"]].min().min()
y_max = df[["p1","p2","p3"]].max().max()
plt.yticks(np.arange(y_min, y_max + 1, 1))

plt.xlabel("Year")
plt.ylabel("Grade Boundary (%)")
plt.title("Grade Boundaries for A* in Physics OCR A")

plt.legend(loc="lower left")
plt.tight_layout()
plt.show()
