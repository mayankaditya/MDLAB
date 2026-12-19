# MDLAB examples

One folder for each feature of the new version (December 2026), all using the Na<sub>3</sub>PS<sub>4</sub> trajectory in this repository. Every folder has an input file, any extra input files and a README.

> [!IMPORTANT]
> These inputs are for the new version of MDLAB, with 18 switches on line 2 of `INP_MDLAB`. They do not work with the earlier version, which has ten. For that one, use [`Old_Version`](Old_Version). To get the new version, write to [mayankaditya@gmail.com](mailto:mayankaditya@gmail.com).

Start with [`01_DOS`](01_DOS) or [`06_MSD`](06_MSD).

| Folder | Calculation | Setting |
| :--- | :--- | :--- |
| [`01_DOS`](01_DOS) | Phonon density of states | Switch 1 = 1 |
| [`02_Bond_Angle`](02_Bond_Angle) | Bond angles | Switch 2 = 1 |
| [`03_Diffraction`](03_Diffraction) | Diffraction | Switch 3 = 1 |
| [`04_PDF`](04_PDF) | Pair distribution function | Switch 4 = 1 |
| [`05_1_QENS`](05_1_QENS) | QENS | Switch 5 = 1 |
| [`05_2_SQE`](05_2_SQE) | Single-crystal S(Q,E) | Switch 5 = 2 |
| [`05_3_SED`](05_3_SED) | Phonon spectral energy density | Switch 5 = 3 |
| [`05_4_SQE_Powder`](05_4_SQE_Powder) | Powder S(\|Q\|,E) | Switch 5 = 4 |
| [`05_5_TA_LA`](05_5_TA_LA) | Transverse and longitudinal S(Q,E) | Switch 5 = 5 |
| [`06_MSD`](06_MSD) | Mean squared displacement | Switch 6 = 1 |
| [`07_Van_Hove`](07_Van_Hove) | Van Hove functions | Switch 7 = 1 |
| [`08_Probability`](08_Probability) | Atomic probability density | Switch 8 = 1 |
| [`09_1_Polyhedra`](09_1_Polyhedra) | Tetrahedral volumes | Switch 9 = 1 |
| [`09_3_Polyhedra_Auto`](09_3_Polyhedra_Auto) | Polyhedral volumes, automatic | Switch 9 = 3 |
| [`10_1_Linewidth`](10_1_Linewidth) | Phonon linewidths, energy domain | Switch 10 = 1 |
| [`10_2_Linewidth`](10_2_Linewidth) | Phonon linewidths, time domain | Switch 10 = 2 |
| [`11_Correlated_Diffusion`](11_Correlated_Diffusion) | Correlated diffusion (experimental) | Switch 11 = 1 |
| [`12_Snapshot`](12_Snapshot) | Snapshot in VASP format | Switch 12 = 1 |
| [`13_Smoothing`](13_Smoothing) | Trajectory smoothing (experimental) | Switch 13 = 1 |
| [`14_Jump`](14_Jump) | Jump analysis (experimental) | Switch 14 = 1 |
| [`15_ADP`](15_ADP) | Atomic displacement tensor | Switch 15 = 1 |
| [`16_3D_PDF`](16_3D_PDF) | 3D pair distribution function | Switch 16 = 1 |
| [`17_1_Diffuse`](17_1_Diffuse) | Diffuse scattering | Switch 17 = 1 |
| [`17_2_SQE_Plane`](17_2_SQE_Plane) | S(Q,E) on a plane | Switch 17 = 2 |
| [`18_Triplet_Area`](18_Triplet_Area) | Triplet area | Switch 18 = 1 |

## Simulation files and potentials

| Folder | Content |
| :--- | :--- |
| [`LLTO`](LLTO) | LAMMPS input and potential for Li<sub>0.29</sub>La<sub>0.57</sub>TiO<sub>3</sub> |
| [`APs`](APs) | Potentials for Na antiperovskites |

## Earlier version

[`Old_Version`](Old_Version) has the examples for the earlier program, including results from large SnTe and LiAlSiO<sub>4</sub> simulations.

## Notes

The trajectories are symbolic links. To copy a folder elsewhere, use `cp -rL`.

The sample trajectory is only 20 ps long. It is meant for testing your setup, not for research results.
