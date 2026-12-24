# ContactlessCaging experimental analysis

This directory contains analysis and plotting scripts
supporting the ContactlessCaging experimental evaluation.

## 1. Software requirements

- Python 3
- NumPy
- Pandas
- Matplotlib
- OpenPyXL

Install the required packages from the repository root:

    python -m pip install -r requirements.txt

## 2. Figure 7a: Acoustic pressure profiles

Script:

    analysis/Figure7a_Plot.py

Input dataset:

    Supplementary_Data/Supplementary_Data_1_Acoustic_Pressure.xlsx

Run from the repository root:

    python analysis/Figure7a_Plot.py Supplementary_Data/Supplementary_Data_1_Acoustic_Pressure.xlsx

The script generates the acoustic pressure comparison
between the individual-array reference and the combined
four-robot configuration.

## 3. Figure 7b: Robot trajectory tracking

Script:

    analysis/Figure7b_Plot.py

Associated dataset:

    Supplementary_Data/Supplementary_Data_2_Trajectory.csv

Run from the repository root:

    python analysis/Figure7b_Plot.py

The script reproduces the reference path, single-robot
PAT-board trajectory and four-robot PAT-board
geometric-centre trajectory.

The current plotting script contains the corresponding
11 sampled trajectory coordinates.

## 4. Trajectory performance metrics

The transport_metrics.py script calculates:

- Mean absolute lateral deviation.
- Maximum absolute lateral deviation.
- Lateral root-mean-square error (RMSE).

The reference lateral position is 40 cm.

The metrics are descriptive results calculated from
the 11 plotted trajectory samples and are not
across-trial statistical estimates.

The original transport_metrics.py utility expects a
separate trajectory CSV with x_cm and y_cm columns.

## 5. Experimental data

The supplementary datasets and their limitations
are documented in the Supplementary_Data directory
and docs/ACQUISITION_AND_DATA.md.