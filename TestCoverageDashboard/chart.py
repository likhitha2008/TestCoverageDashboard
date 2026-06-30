import matplotlib.pyplot as plt
from parser import get_coverage_data

files, coverage = get_coverage_data()

colors = []

for c in coverage:
    if c >= 80:
        colors.append("green")
    else:
        colors.append("red")

plt.figure(figsize=(8,5))
plt.bar(files, coverage, color=colors)

plt.xlabel("Files")
plt.ylabel("Coverage %")
plt.title("Python Test Coverage Dashboard")

plt.ylim(0,100)

plt.savefig("static/coverage_chart.png")