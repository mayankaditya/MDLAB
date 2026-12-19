# MDLAB examples

Each folder has an `INP_MDLAB` and a README. New to MDLAB? Start with [`DOS`](DOS).

**Using the new version?** Go to [`New_Version`](New_Version), which has an example for every feature.

## Ready to run

These use a small Na<sub>3</sub>PS<sub>4</sub> trajectory included in the repository.

| Folder | Calculation | Switch on line 2 |
| :--- | :--- | :--- |
| [`DOS`](DOS) | Phonon density of states | 1st = 1 |
| [`Bond-Angle`](Bond-Angle) | Bond angles (see the warning in the folder) | 2nd = 1 |
| [`DIFFRACTION`](DIFFRACTION) | Diffraction pattern | 3rd = 1 |
| [`PDF`](PDF) | Pair distribution function | 4th = 1 |
| [`QENS`](QENS) | Powder-averaged QENS | 5th = 1 |
| [`SQE_POWDER`](SQE_POWDER) | Powder-averaged S(Q,E), long run | 5th = 4 |
| [`SQE_ACOUSTIC`](SQE_ACOUSTIC) | Transverse and longitudinal S(Q,E) along a path | 5th = 5, 6th = 1 |
| [`SQE_ACOUSTIC_GRID`](SQE_ACOUSTIC_GRID) | Transverse and longitudinal S(Q,E) on a grid | 5th = 6, 6th = 1 |
| [`VANHOVE`](VANHOVE) | Van Hove functions | 7th = 3 |

## Inputs with results from large simulations

The full trajectories are too large for GitHub. These folders show the inputs and the final results.

| Folder | Calculation | Switch on line 2 |
| :--- | :--- | :--- |
| [`SQE`](SQE) | Single-crystal S(Q,E) of SnTe | 5th = 2 |
| [`SED`](SED) | Spectral energy density of LiAlSiO<sub>4</sub> | 5th = 3 |
| [`MSD`](MSD) | Mean squared displacement of SnTe | 6th = 1 |
| [`PROBABILITY_MAP`](PROBABILITY_MAP) | Atomic probability map of SnTe | 8th = 1 |
| [`Linewidth/Frequency`](Linewidth/Frequency) | Phonon linewidths of LiAlSiO<sub>4</sub> | 10th = 1 |

## Template

| Folder | Calculation | Switch on line 2 |
| :--- | :--- | :--- |
| [`POLYVOL`](POLYVOL) | Polyhedral volumes | 9th = 1 |

## Simulation files and potentials

| Folder | Content |
| :--- | :--- |
| [`LLTO`](LLTO) | LAMMPS input and potential for Li<sub>0.29</sub>La<sub>0.57</sub>TiO<sub>3</sub> |
| [`APs`](APs) | Potentials for Na antiperovskites |

## Using VASP, DL-POLY or GPUMD

All examples use LAMMPS. For another code, change the first word of `INP_MDLAB` to `VASP`, `DLPOLY` or `GPUMD` and use the matching [trajectory file name](../docs/USER_MANUAL.md#2-preparing-the-trajectory). The other lines stay the same.

The ready-to-run folders use symbolic links to the trajectory. If you copy a folder elsewhere, use `cp -rL` so that the trajectory is copied too.
