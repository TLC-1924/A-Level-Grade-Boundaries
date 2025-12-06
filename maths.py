import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data = {
    "Year": ["J2018", "J2019", "N2020", "N2021", "J2022", "J2023", "J2024", "J2025"],
    "p1": [83, 72, 66, 66, 73, 74, 73, 84],
    "p2": [75, 76, 69, 69, 62, 67, 72, 83],
    "p3": [82, 68, 67, 62, 58, 68, 71, 75]
}

df = pd.DataFrame(data)

# plot with markers
plt.plot(df["Year"], df["p1"], label="Paper 1", marker="o")
plt.plot(df["Year"], df["p2"], label="Paper 2", marker="o")
plt.plot(df["Year"], df["p3"], label="Paper 3", marker="o")

# y-axis shows every integer tick between min and max
y_min = df[["p1","p2","p3"]].min().min()
y_max = df[["p1","p2","p3"]].max().max()

plt.yticks(np.arange(y_min, y_max + 1, 1))


plt.xlabel("Year")
plt.ylabel("Grade Boundary (%)")
plt.title("Grade Boundaries for A* in Maths OCR A")
plt.legend()
plt.tight_layout()
plt.show()
