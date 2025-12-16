import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data = {
    "Year": ["J2019", "N2020", "N2021", "J2022", "J2023", "J2024", "J2025"],
    "Y420": [90, 83, 71, 76, 82, 91, 86],
    "Y431": [85, 75, 74, 52, 74, 72, 75],
    "Y432": [79, 80, 77, 74, 80, 80, 84],
    "Y434": [72, 62, 60, 67, 77, 80, 79]
}

df = pd.DataFrame(data)

# Plot with markers
plt.plot(df["Year"], df["Y420"], label="Core Pure Y420", marker="o")
plt.plot(df["Year"], df["Y431"], label="Mechanics Minor Y431", marker="o")
plt.plot(df["Year"], df["Y432"], label="Statistics Minor Y432", marker="o")
plt.plot(df["Year"], df["Y434"], label="Extra Pure Y434", marker="o")

# Force y-axis to show every integer tick between min and max
y_min = df[["Y420","Y431","Y432", "Y434"]].min().min()
y_max = df[["Y420","Y431","Y432", "Y434"]].max().max()
plt.yticks(np.arange(y_min, y_max + 1, 1))

plt.xlabel("Year")
plt.ylabel("Grade Boundary (%)")
plt.title("Grade Boundaries for A* in Further Maths OCR MEI")
plt.legend()
plt.tight_layout()
plt.show()
