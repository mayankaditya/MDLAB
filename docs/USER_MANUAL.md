# MDLAB User Manual

[← Main page](../README.md) · [Feature guide](FEATURE_GUIDE.md) · [Examples](../Examples)

How to install MDLAB, prepare a calculation, run it and solve problems. The [feature guide](FEATURE_GUIDE.md) explains the method, equations and output of each feature.

## Contents

1. [Installation](#1-installation)
2. [First run](#2-first-run)
3. [Preparing your own trajectory](#3-preparing-your-own-trajectory)
4. [The input file, INP_MDLAB](#4-the-input-file-inp_mdlab)
5. [Choosing a calculation](#5-choosing-a-calculation)
6. [Structure and Q-path files](#6-structure-and-q-path-files)
7. [Choosing the simulation length and time step](#7-choosing-the-simulation-length-and-time-step)
8. [Plotting the results](#8-plotting-the-results)
9. [Troubleshooting](#9-troubleshooting)
10. [Output file reference](#10-output-file-reference)

---

## 1. Installation

MDLAB is distributed as a ready-to-run program for 64-bit Linux, in the [src](../src) folder of this repository. All libraries are built into it, so nothing needs to be installed or compiled:

```bash
mkdir -p ~/bin && cd ~/bin
wget https://github.com/mayankaditya/MDLAB/raw/main/src/MDLAB
chmod +x MDLAB
export PATH=$HOME/bin:$PATH     # add this line to ~/.bashrc to keep it
```

It runs on any Linux distribution with kernel 3.2 or newer on an Intel or AMD processor made after about 2009, and on Windows 10 and 11 through WSL2. It does not run on ARM processors (Apple Silicon, Graviton) or on native macOS. The [src README](../src/README.md) has the checksum, the WSL2 steps and the common problems.

> **Running in parallel.** The ready-to-run executable uses OpenMP only. Start it directly as `MDLAB`, with `OMP_NUM_THREADS` set to the number of cores. Do not start it with `mpirun`: `mpirun -np 4` would run four identical copies of the same job. The `mpirun` commands in the feature guide are only for copies compiled from source with MPI.

If you have a source copy instead, compile it with an MPI Fortran compiler, FFTW3 and LAPACK as described in the [feature guide](FEATURE_GUIDE.md#1-compile-and-run).

## 2. First run

This calculates the phonon density of states of Na<sub>3</sub>PS<sub>4</sub> from the trajectory in this repository. It takes a few seconds.

```bash
git clone https://github.com/mayankaditya/MDLAB.git
cd MDLAB/Examples/01_DOS
export OMP_NUM_THREADS=4
export OMP_STACKSIZE=512M
ulimit -s unlimited
MDLAB | tee mdlab.log
```

The run is complete when MDLAB prints `End of Code!`. Compare your `NWDOS` with the file in the `reference` folder. There is an [example like this for every feature](../Examples).

## 3. Preparing your own trajectory

Put the trajectory in your working directory under the exact name below.

| MD code | Trajectory file | Velocities | Keyword |
| :--- | :--- | :--- | :--- |
| LAMMPS | `trajectory.lammpstrj` | `velocity.lammpstrj` | `LAMMPS` |
| VASP | `XDATCAR` | Calculated by MDLAB | `VASP` |
| GPUMD | `dump.xyz` | In the same file | `GPUMD` |
| DL-POLY | `HISTORY` | – | `DLPOLY` |

The layout of each file, and the LAMMPS commands that write it, are in the [trajectory format guide](FEATURE_GUIDE.md#2-trajectory-formats).

- Use a constant-volume run.
- Write unwrapped coordinates if you can.
- Keep the atoms in the same order in every frame. For LAMMPS, use `dump_modify ... sort id`.
- List the elements in `INP_MDLAB` in the same order as the atoms in the trajectory.
- If you have no velocities, set the second value of line 1 to `0`. MDLAB calculates them from the positions.

Use a separate directory for each calculation, because MDLAB overwrites results with the same file names.

## 4. The input file, INP_MDLAB

MDLAB reads this file line by line, so keep every line and its order. Text after `!` is a comment.

```
LAMMPS 1 1 1                            ! MD code, velocity file (1/0), NMOL, neutron weighting (1/0)
1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0     ! 18 switches
3                                       ! number of elements
Na P S                                  ! element names
162 54 216                              ! number of atoms of each element
1 32768 0.01 16493 10                   ! first frame, last frame, time step (ps), time origins, stride
1.0 3.0 2 S P S S Na S                  ! bond length min and max, number of angles, atom triplets
10 10 10                                ! maximum H K L for diffraction
1.0 0                                   ! DOS broadening: fixed (meV), % of energy
2000 2000                               ! Van Hove: time origins, interval
4 0 0                                   ! supercell matrix, row 1
0 4 0                                   ! supercell matrix, row 2
0 0 2                                   ! supercell matrix, row 3
300                                     ! simulation temperature (K)
401 0.1                                 ! 3D PDF: grid points along each axis, bin size (Å)
```

| Line | Meaning | Used by |
| :---: | :--- | :--- |
| 1 | MD code; velocity file available (1 = yes, 0 = no); NMOL (1 in all examples); neutron weighting (1 = yes, 0 = no) | All |
| 2 | Calculation switches, see [section 5](#5-choosing-a-calculation) | All |
| 3 | Number of elements | All |
| 4 | Element names | All |
| 5 | Number of atoms of each element | All |
| 6 | First frame, last frame, time between frames (ps), number of time origins, stride | All |
| 7 | Minimum and maximum bond length (Å), number of angles, then three elements for each angle with the central atom in the middle | Bond angles |
| 8 | Maximum H, K and L of the simulation cell | Diffraction |
| 9 | Broadening: a fixed width (meV), and a percentage of the energy | Density of states, linewidths |
| 10 | Number of time origins, and interval in frames | Van Hove functions |
| 11–13 | 3×3 matrix that builds the simulation cell from the unit cell | S(Q,E), SED, linewidths, probability maps |
| 14 | Simulation temperature (K) | Thermal properties |
| 15 | Grid points along each axis, and bin size (Å) | 3D PDF |

Line 6 is explained in more detail in the [feature guide](FEATURE_GUIDE.md#3-the-input-file).

## 5. Choosing a calculation

Each position on line 2 is one calculation. Use `0` for off. Switch on one at a time while you are learning.

| Position | Calculation | Value | Extra files | Example |
| :---: | :--- | :---: | :--- | :--- |
| 1 | [Phonon density of states](FEATURE_GUIDE.md#switch-1-phonon-density-of-states) | 1 | – | [`01_DOS`](../Examples/01_DOS) |
| 2 | [Bond angles](FEATURE_GUIDE.md#switch-2-bond-angle-distribution) | 1 | – | [`02_Bond_Angle`](../Examples/02_Bond_Angle) |
| 3 | [Diffraction](FEATURE_GUIDE.md#switch-3-diffraction) | 1 | – | [`03_Diffraction`](../Examples/03_Diffraction) |
| 4 | [Pair distribution function](FEATURE_GUIDE.md#switch-4-pair-distribution-function) | 1 | – | [`04_PDF`](../Examples/04_PDF) |
| 5 | [Powder QENS](FEATURE_GUIDE.md#value-1-powder-qens) | 1 | Structure | [`05_1_QENS`](../Examples/05_1_QENS) |
| 5 | [Single-crystal S(Q,E)](FEATURE_GUIDE.md#value-2-single-crystal-sqe) | 2 | Structure, `KLISTMAN` | [`05_2_SQE`](../Examples/05_2_SQE) |
| 5 | [Spectral energy density](FEATURE_GUIDE.md#value-3-phonon-spectral-energy-density) | 3 | Structure, `KLISTMAN` | [`05_3_SED`](../Examples/05_3_SED) |
| 5 | [Powder S(\|Q\|,E)](FEATURE_GUIDE.md#value-4-powder-sqe) | 4 | Structure | [`05_4_SQE_Powder`](../Examples/05_4_SQE_Powder) |
| 5 | [Transverse and longitudinal S(Q,E)](FEATURE_GUIDE.md#value-5-transverse-and-longitudinal-sqe) | 5 | Structure, `KLISTMAN` | [`05_5_TA_LA`](../Examples/05_5_TA_LA) |
| 6 | [Mean squared displacement](FEATURE_GUIDE.md#switch-6-mean-squared-displacement) | 1 | – | [`06_MSD`](../Examples/06_MSD) |
| 7 | [Van Hove functions](FEATURE_GUIDE.md#switch-7-van-hove-functions) | 1, 2 | – | [`07_Van_Hove`](../Examples/07_Van_Hove) |
| 8 | [Atomic probability density](FEATURE_GUIDE.md#switch-8-atomic-probability-density) | 1 | See guide | [`08_Probability`](../Examples/08_Probability) |
| 9 | [Polyhedral volumes](FEATURE_GUIDE.md#switch-9-polyhedral-volumes) | 1–3 | See guide | [`09_3_Polyhedra_Auto`](../Examples/09_3_Polyhedra_Auto) |
| 10 | [Phonon linewidths and thermal conductivity](FEATURE_GUIDE.md#switch-10-phonon-linewidth-and-thermal-conductivity) | 1, 2 | Structure, `INP_EV`, phonopy file | [`10_1_Linewidth`](../Examples/10_1_Linewidth) |
| 11 | [Correlated diffusion](FEATURE_GUIDE.md#switch-11-correlated-diffusion-experimental) (experimental) | 1 | See guide | [`11_Correlated_Diffusion`](../Examples/11_Correlated_Diffusion) |
| 12 | [Snapshot in VASP format](FEATURE_GUIDE.md#switch-12-snapshot-in-vasp-format) | 1 | See guide | [`12_Snapshot`](../Examples/12_Snapshot) |
| 13 | [Trajectory smoothing](FEATURE_GUIDE.md#switch-13-trajectory-smoothing-experimental) (experimental) | 1 | See guide | [`13_Smoothing`](../Examples/13_Smoothing) |
| 14 | [Jump analysis](FEATURE_GUIDE.md#switch-14-jump-analysis-experimental) (experimental) | 1 | See guide | [`14_Jump`](../Examples/14_Jump) |
| 15 | [Atomic displacement tensor](FEATURE_GUIDE.md#switch-15-atomic-displacement-tensor) | 1 | See guide | [`15_ADP`](../Examples/15_ADP) |
| 16 | [3D pair distribution function](FEATURE_GUIDE.md#switch-16-3d-pair-distribution-function) | 1 | – | [`16_3D_PDF`](../Examples/16_3D_PDF) |
| 17 | [Diffuse scattering](FEATURE_GUIDE.md#switch-17-diffuse-scattering) | 1, 2 | See guide | [`17_1_Diffuse`](../Examples/17_1_Diffuse) |
| 18 | [Triplet area](FEATURE_GUIDE.md#switch-18-triplet-area) | 1 | `INP_TRIPLETS` | [`18_Triplet_Area`](../Examples/18_Triplet_Area) |

"Structure" means `PPOSCAR` and `SPOSCAR`.

## 6. Structure and Q-path files

**Structure files.** Both use the VASP POSCAR format:

- `PPOSCAR`: the primitive or unit cell.
- `SPOSCAR`: the ideal supercell used in the simulation, with atoms in the **same order as the trajectory**.

Lines 11–13 of `INP_MDLAB` must describe the same supercell. For example, use `20 0 0 / 0 20 0 / 0 0 10` for a 20×20×10 supercell.

**The path file, `KLISTMAN`.** The first line gives the number of segments. Each following line gives a start point, an end point and the number of intervals:

```
3
0 0 0      0.5 0 0    10
0.5 0.5 0  0 0 0      10
0 0 0      0 0 0.5     5
```

- Coordinates are in units of the reciprocal lattice of `PPOSCAR`.
- The total number of Q points is the sum of the intervals plus one, so this file gives 26.
- Choose Q points that fit the simulation cell. With 20 repeats along an axis, use steps of 1/20 = 0.05.

## 7. Choosing the simulation length and time step

The trajectory sets the energy resolution and range of every spectrum. For *N* frames separated by Δ*t* (in ps):

| Quantity | Formula | Example: 8192 frames, 0.01 ps |
| :--- | :--- | :--- |
| Energy step | 4.136 / (*N* Δ*t*) meV | 0.05 meV |
| Maximum energy | 4.136 / (2 Δ*t*) meV | 207 meV |

- **For finer energy resolution**, run longer.
- **For higher energies**, write frames more often.
- **For finer steps in Q**, use a larger supercell.
- **For S(Q,E), QENS, SED and linewidths**, 2<sup>n</sup> frames (8192, 16384, 32768 and so on) are a good choice.

## 8. Plotting the results

Every result is a text file, so you can plot it with Python, gnuplot or Origin. `SQETOTAL`, `SEDTOTAL` and `ACOUSTIC` list one complete energy spectrum for each Q point, one after another.

This Python example draws the map from [`05_2_SQE`](../Examples/05_2_SQE):

```python
import numpy as np
import matplotlib.pyplot as plt

nq = 4                                    # number of Q points
data = np.loadtxt("SQETOTAL")
ne = len(data) // nq                      # energies per Q point
energy = data[:ne, 0]
sqe = data[:, 1].reshape(nq, ne)

plt.pcolormesh(np.arange(nq), energy, np.log10(sqe.T + 1e-9), vmin=-2, vmax=2)
plt.ylim(0, 40)
plt.xlabel("Q point")
plt.xticks(range(nq))
plt.ylabel("Energy (meV)")
plt.colorbar(label="log10 S(Q,E)")
plt.savefig("sqe.png", dpi=200)
```

The `.vasp` files open in [VESTA](https://jp-minerals.org/vesta/en/).

## 9. Troubleshooting

| Problem | Solution |
| :--- | :--- |
| `error while loading shared libraries` | A library is missing. Run `ldd MDLAB` to see which one, then install it or load the matching module. |
| `Permission denied` | Run `chmod +x MDLAB`. |
| `cannot execute binary file: Exec format error` | The computer has an ARM processor or is not Linux. The executable needs 64-bit Linux on Intel or AMD (or WSL2 on Windows). |
| `Cannot open file 'trajectory.lammpstrj'` | The trajectory is missing or has another name. See [section 3](#3-preparing-your-own-trajectory). |
| `End of file`, naming the trajectory | The last frame on line 6 is higher than the number of frames in the file. |
| `A few flags are missing in line 1` | Line 1 has fewer than four values. MDLAB continues with default values, so check that they are what you want. |
| `... missing in line N` | Line N of `INP_MDLAB` has too few values. Compare it with [section 4](#4-the-input-file-inp_mdlab). |
| `rm: cannot remove ...` | Harmless. MDLAB is clearing old results that do not exist. |
| The run stops and `PPOSCAR` or `SPOSCAR` is empty | The file was missing, and MDLAB created an empty one. Copy the correct file into the folder. |
| `SIGSEGV` or `segmentation fault` | Run `ulimit -s unlimited` and `export OMP_STACKSIZE=512M`, then try again. Use a larger value for big systems. |
| Out of memory | Use fewer frames, or read every n-th frame with the [sixth value on line 6](FEATURE_GUIDE.md#3-the-input-file). |
| The spectrum is noisy | Use a longer trajectory or a larger broadening on line 9. |
| S(Q,E) looks wrong or featureless | Check that `SPOSCAR` has the same atom order as the trajectory, and that the Q points fit the supercell. |

Still stuck? Write to [mayankaditya@gmail.com](mailto:mayankaditya@gmail.com) with your `INP_MDLAB` and `mdlab.log`.

## 10. Output file reference

| File | Calculation |
| :--- | :--- |
| `DOS.DAT`, `NWDOS`, `DOSXYZ.DAT`, `VACF.DAT` | Density of states and velocity autocorrelation |
| `BONDANGLE.DAT`, `AVG_ANGLE.DAT` | Bond angles |
| `diffraction_hkl.dat`, `diffraction_powder.dat` | Diffraction |
| `PDF.DAT` | Pair distribution function |
| `CSQWTOT##`, `ISQWTOT##`, `CFQT##`, `IFQT##` | QENS |
| `SQETOTAL` | Single-crystal S(Q,E) |
| `SEDTOTAL` | Spectral energy density |
| `SQEMAP`, `SQEMAP_COH`, `SQEMAP_INC` | Powder S(\|Q\|,E) |
| `ACOUSTIC` | Transverse and longitudinal S(Q,E) |
| `MSD`, `MSDXYZ` | Mean squared displacement |
| `VANHOVE_SELF_*`, `VANHOVE_PAIR_*`, `VANHOVE_GRID_*` | Van Hove functions |
| `PROB_*.vasp`, `PROBTOTAL.vasp` | Atomic probability density |
| `TETRAVOL`, `OCTAVOL`, `POLYVOLAUTO_*` | Polyhedral volumes |
| `KAPPA_LIFE`, `KAPPA_VS_E`, `KAPPA_VS_L`, `EVP_####`, `FIT_####` | Phonon linewidths and thermal conductivity |
| `ADP_MATRIX` | Atomic displacement tensor |
| `GR3D_*` | 3D pair distribution function |
| `Neutron_Pairs.txt`, `X_Ray_Pairs.txt`, `Unweighted_Pairs.txt` | Diffuse scattering |
| `SQE_*_grid*` | S(Q,E) on a plane |
| `TRIPLET_AREA` | Triplet area |

The example folders explain the columns of each file.

---

**Please cite:** M. K. Gupta, *Computer Physics Communications* **320**, 109982 (2026). [doi:10.1016/j.cpc.2025.109982](https://doi.org/10.1016/j.cpc.2025.109982)
