# Acoustic and robotic experiment acquisition

## 1. Acoustic pressure measurements

Figure 7a presents independently measured one-dimensional
acoustic pressure-amplitude profiles over a 0–40 mm scan
coordinate for two configurations:

- Individual-array reference configuration.
- Combined four-robot configuration.

Both profiles were independently obtained using microphone
measurements. The combined four-robot pressure profile
was not calculated by summing or scaling individual-array
pressure profiles.

Separate pressure measurements of all four individual
acoustic arrays are unavailable in the archived dataset.

The available measurements are provided in:

`Supplementary_Data/Supplementary_Data_1_Acoustic_Pressure.xlsx`

These one-dimensional measurements should not be interpreted
as a complete two-dimensional or three-dimensional acoustic
pressure field.

## 2. Robot trajectory measurements

The experimental system uses PhaseSpace tracking of the
PAT-board reference positions.

The single-robot trajectory corresponds to one tracked
PAT-board reference position, whereas the four-robot
trajectory represents the geometric centre of the four
PAT-board reference positions.

Each plotted trajectory contains 11 sampled positions.
The reference trajectory corresponds to a commanded
transport distance of 100 cm.

The trajectory measurements represent PAT-board motion
rather than the instantaneous position of the levitated
EPS particle.

The available trajectory data are provided in:

`Supplementary_Data/Supplementary_Data_2_Trajectory.csv`

Individual trial identifiers and timestamped trajectory
records for all 15 transport trials are unavailable in
the archived dataset.

## 3. Transport trial outcomes

A successful transport trial is defined as completion of
the prescribed transport path while maintaining levitation
of the EPS particle without falling.

| Configuration | Total trials | Successful | Unsuccessful |
| --- | ---: | ---: | ---: |
| Single robot | 15 | 14 | 1 |
| Four robots | 15 | 12 | 3 |

The corresponding success rates are 93.3% and 80.0%,
respectively.

The commanded transport distance was 100 cm, with a
nominal transport velocity of approximately 5 cm/s.

The nominal transport duration of 20 seconds is calculated
from the commanded distance and velocity. It is not an
experimentally measured mean transport duration.

The available aggregate results are provided in:

`Supplementary_Data/Supplementary_Data_3_Transport_Outcomes.xlsx`

Individual trial-level records are unavailable in the
archived dataset.

## 4. Clock synchronisation measurements

The FPGA–IR clock synchronisation system operates at
40 kHz, corresponding to a nominal signal period
of 25 microseconds.

| Robot pair | Temporal offset (µs) | Time base (µs/div) |
| --- | ---: | ---: |
| Robot 1–2 | 2.0 | 10 |
| Robot 1–3 | 1.9 | 5 |
| Robot 1–4 | 2.0 | 10 |

The maximum observed temporal offset was 2.0 microseconds,
corresponding to an equivalent phase offset of 28.8 degrees.

The original oscilloscope screenshots and accompanying
measurement summary are provided in:

`Supplementary_Data/Supplementary_Data_4_Clock_Synchronisation/`

The BMP files are original oscilloscope display images
rather than raw numerical waveform samples.

Continuous timing logs, total monitoring duration and
systematic cycle-to-cycle timing jitter measurements
are unavailable.

## 5. Data limitations

The archived experimental records support the reported
pressure profiles, sampled robot trajectories, aggregate
transport outcomes and representative clock synchronisation
measurements.

Unavailable measurements have not been reconstructed
or replaced with synthetic experimental data.