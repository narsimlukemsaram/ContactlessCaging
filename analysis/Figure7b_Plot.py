"""Figure 7b — PhaseSpace robot trajectory tracking, ContactlessCaging.

Run: python Figure7b_Plot.py
Requires: matplotlib (install with: python -m pip install matplotlib)

"""
from __future__ import annotations

import csv
from pathlib import Path
from math import sqrt
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent

# Source coordinates from the original transport.py; units: cm.
reference_x = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
reference_y = [40.00] * 11

single_x = [0.39, 10.53, 20.74, 30.93, 40.75, 50.53, 60.39,
            70.14, 80.41, 90.63, 99.42]
single_y = [40.36, 41.53, 42.10, 43.67, 42.81, 41.23, 39.56,
            38.75, 37.53, 38.16, 39.38]

four_x = [0.06, 10.22, 20.41, 30.65, 40.52, 50.23, 60.39,
          70.14, 80.18, 90.83, 100.05]
four_y = [40.23, 41.37, 41.85, 42.45, 41.73, 41.16, 39.28,
          38.67, 38.41, 39.86, 39.23]

assert all(len(series) == 11 for series in
           (reference_x, reference_y, single_x, single_y, four_x, four_y))

# Export the original data points, unmodified, as CSV.
csv_path = HERE / "Figure7b_TrajectoryData.csv"
with csv_path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Sample", "Reference_X_cm", "Reference_Y_cm",
                     "Single_PAT_X_cm", "Single_PAT_Y_cm",
                     "Four_PAT_GeometricCentre_X_cm", "Four_PAT_GeometricCentre_Y_cm"])
    for row in zip(range(1, 12), reference_x, reference_y,
                   single_x, single_y, four_x, four_y):
        writer.writerow(row)

# Original colour scheme: green reference, black single robot, red four robots.
COLORS = {"reference": "#008B1A", "single": "#171717", "four": "#E02020"}

fig, ax = plt.subplots(figsize=(9, 5.5), dpi=300)
ax.plot(reference_x, reference_y, color=COLORS["reference"],
        linewidth=2.2, linestyle="-", label="Reference path", zorder=2)
ax.plot(single_x, single_y, color=COLORS["single"],
        linewidth=2.1, linestyle="-", marker="o", markersize=4.2,
        markerfacecolor="white", markeredgewidth=1.1,
        label="Single robot: PAT position", zorder=3)
ax.plot(four_x, four_y, color=COLORS["four"],
        linewidth=2.2, linestyle="-", marker="s", markersize=4.2,
        markerfacecolor="white", markeredgewidth=1.1,
        label="Four robots: PAT centre", zorder=4)

ax.set_xlabel("Longitudinal position, X (cm)", fontsize=12)
ax.set_ylabel("Lateral position, Y (cm)", fontsize=12)
# ax.set_title("Robot trajectory tracking", fontsize=13, pad=13)
ax.set_xlim(-2, 102)
ax.set_ylim(36, 45)
ax.set_xticks([0, 20, 40, 60, 80, 100])
ax.set_yticks(range(36, 46))
ax.tick_params(axis="both", labelsize=11)
ax.grid(True, linestyle="--", linewidth=0.65, alpha=0.35)
# ax.legend(loc="upper right", fontsize=9.5, framealpha=0.94,
#          fancybox=False, edgecolor="#D1D5DB")
ax.legend(
    loc="lower center",
    bbox_to_anchor=(0.5, 1.02),
    ncol=3,
    frameon=False,
    fontsize=9.5,
    columnspacing=1.2,
    handlelength=2.0,
    borderaxespad=0
)
fig.tight_layout()

for ext in ("png", "pdf", "svg"):
        fig.savefig(HERE / f"Figure7b_Revised.{ext}",
            dpi=600, bbox_inches="tight")
plt.close(fig)

# Metrics: vertical (lateral) deviations from y = 40 cm reference.
def metrics(values):
    deviations = [v - 40.0 for v in values]
    return (sum(abs(v) for v in deviations) / len(deviations),
            max(abs(v) for v in deviations),
            sqrt(sum(v * v for v in deviations) / len(deviations)))

single_metrics = metrics(single_y)
four_metrics = metrics(four_y)
# change = (single_metrics[2] - four_metrics[2]) / single_metrics[2] * 100.0
report = (
    "Figure 7b: lateral deviation relative to reference y = 40 cm\n"
    "Source: original transport.py; 11 sampled positions per curve.\n"
    "Coordinates represent PhaseSpace robot/PAT-board tracking, NOT particle tracking.\n"
    "This set of 11 samples is distinct from the repeated transport trials (15 trials per configuration).\n\n"
    "Single-robot PAT-board position:\n"
    f"  Mean absolute lateral deviation: {single_metrics[0]:.3f} cm\n"
    f"  Maximum absolute lateral deviation: {single_metrics[1]:.3f} cm\n"
    f"  Lateral RMSE: {single_metrics[2]:.3f} cm\n\n"
    "Four-robot PAT-board geometric centre:\n"
    f"  Mean absolute lateral deviation: {four_metrics[0]:.3f} cm\n"
    f"  Maximum absolute lateral deviation: {four_metrics[1]:.3f} cm\n"
    f"  Lateral RMSE: {four_metrics[2]:.3f} cm\n\n"
    # f"Relative reduction in lateral RMSE: {change:.1f}%\n"
    "This comparison is descriptive; robot reference points differ across configurations.\n"
)
(HERE / "Figure7b_Metrics.txt").write_text(report, encoding="utf-8")
print(report)
print("Generated: Figure7b.png, .pdf, .svg, Figure7b_TrajectoryData.csv, Figure7b_Metrics.txt")
