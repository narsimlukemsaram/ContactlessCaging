"""Generate Figure 7a from the verified two-profile pressure workbook.

Usage:
    python Figure7a.py
    python Figure7a.py "path/to/Supplementary_Data_1_Acoustic_Pressure.xlsx"

Dependencies: pip install pandas matplotlib numpy openpyxl
Outputs: Figure7a.pdf (vector) and Figure7a.png (600 dpi).
No measurements are interpolated, extrapolated, rounded, or changed.
"""

from argparse import ArgumentParser
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import fontManager

DEFAULT_WORKBOOK = "Supplementary_Data_1_Acoustic_Pressure.xlsx"

# Change these two colours to match Figure 7b, if necessary.
INDIVIDUAL_COLOUR = "#171717"  # Black
COMBINED_COLOUR = "#E02020"    # Red


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "workbook", nargs="?", type=Path,
        default=Path(__file__).resolve().with_name(DEFAULT_WORKBOOK),
        help="Path to the revised two-profile Excel workbook"
    )
    parser.add_argument(
        "--output-dir", type=Path, default=None,
        help="Output folder (defaults to the workbook's folder)"
    )
    args = parser.parse_args()
    workbook = args.workbook.resolve()
    if not workbook.is_file():
        parser.error(f"Workbook not found: {workbook}")
    output_dir = (args.output_dir or workbook.parent).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Data sheet, columns B:D, rows 31:111 (81 measured positions).
    data = pd.read_excel(
        workbook, sheet_name="Data", usecols="B:D",
        skiprows=30, nrows=81, header=None,
        engine="openpyxl"
    )
    data.columns = ["Position", "Individual_Array", "Four_Robots"]
    data = data.apply(pd.to_numeric, errors="raise")
    if data.shape != (81, 3) or not np.isfinite(data.to_numpy()).all():
        raise ValueError("Expected 81 complete numeric rows in B31:D111.")
    if not np.allclose(data["Position"], np.arange(0, 40.5, 0.5)):
        raise ValueError("Expected scan positions 0–40 mm at 0.5 mm intervals.")

    # Select an available sans-serif font.
    installed = {f.name for f in fontManager.ttflist}
    font = next((f for f in ("Arial", "Liberation Sans", "DejaVu Sans")
                 if f in installed), "DejaVu Sans")
    plt.rcParams.update({
        "font.family": font, "font.size": 9,
        "axes.labelsize": 10, "axes.linewidth": 0.8,
        "xtick.labelsize": 9, "ytick.labelsize": 9,
        "legend.fontsize": 8, "pdf.fonttype": 42,
        "ps.fonttype": 42, "savefig.facecolor": "white"
    })

    fig, ax = plt.subplots(figsize=(4.5, 3.3))
    ax.plot(data["Position"], data["Individual_Array"],
            color=INDIVIDUAL_COLOUR, linewidth=1.5, linestyle="-",
            label="Individual-array reference (Pa)")
    ax.plot(data["Position"], data["Four_Robots"],
            color=COMBINED_COLOUR, linewidth=1.8, linestyle="-",
            label="Combined four-robot configuration (Pa)")
    ax.set_xlabel("Scan position (mm)")
    ax.set_ylabel("Acoustic pressure amplitude (Pa)")
    ax.set_xlim(0, 40)
    ax.set_ylim(0, 9000)
    ax.set_xticks(np.arange(0, 41, 10))
    ax.set_yticks(np.arange(0, 9001, 1500))
    if data[["Individual_Array", "Four_Robots"]].max().max() > 9000:
        raise ValueError("Pressure exceeds the configured 9000 Pa axis limit.")
    ax.set_axisbelow(True)
    ax.grid(True, linestyle=":", linewidth=0.5, alpha=0.4)
    
    ax.legend(
        loc="lower center",
        bbox_to_anchor=(0.5, 1.02),
        ncol=2,
        frameon=False,
        fontsize=8,
        columnspacing=1.2,
        handlelength=2.0
    )

    ax.tick_params(direction="out", length=3)
    fig.tight_layout()
    for extension in ("pdf", "png"):
        path = output_dir / f"Figure7a.{extension}"
        fig.savefig(path, dpi=600, bbox_inches="tight", pad_inches=0.04)
        print(f"Saved: {path}")
    plt.close(fig)

    for col, name in (("Individual_Array", "Individual-array reference"),
                      ("Four_Robots", "Combined four robots")):
        idx = data[col].idxmax()
        print(f"{name}: peak {data.loc[idx, col]:.1f} Pa at "
              f"{data.loc[idx, 'Position']:.1f} mm.")


if __name__ == "__main__":
    main()
