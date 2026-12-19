# MDLAB User Manual

[← Back to the main page](../README.md) · [Feature guide for the new version](FEATURE_GUIDE.md)

> This manual is for the program with ten switches. For the new version with 18 features, read the [feature guide](FEATURE_GUIDE.md).

## Contents

1. [Installation](#1-installation)
2. [Preparing the trajectory](#2-preparing-the-trajectory)
3. [Running MDLAB](#3-running-mdlab)
4. [The input file, INP_MDLAB](#4-the-input-file-inp_mdlab)
5. [Calculations](#5-calculations)
   - [Phonon density of states](#51-phonon-density-of-states) · [Bond angles](#52-bond-angles) · [Diffraction](#53-diffraction) · [Pair distribution](#54-pair-distribution) · [S(Q,E), QENS and SED](#55-sqe-qens-and-sed) · [Mean squared displacement](#56-mean-squared-displacement) · [Van Hove functions](#57-van-hove-functions) · [Probability maps](#58-probability-maps) · [Polyhedral volumes](#59-polyhedral-volumes) · [Phonon linewidths](#510-phonon-linewidths)
6. [Choosing the simulation length and time step](#6-choosing-the-simulation-length-and-time-step)
7. [Troubleshooting](#7-troubleshooting)
8. [Output file reference](#8-output-file-reference)

---

## 1. Installation

MDLAB is one executable. It runs on 64-bit Linux and needs the Intel MKL, Fortran and OpenMP runtime libraries.

**Step 1.** Get MDLAB through the [download form](https://docs.google.com/forms/d/e/1FAIpQLSdQ9PEDaxh9RVDJntfDnVJAgQlXTHk-4S4v3yLeuI0wZV8YVg/viewform?usp=dialog) and make it executable:

```bash
chmod +x MDLAB
```

**Step 2.** Provide the Intel libraries in one of two ways.

*Option A: Python packages (no administrator rights needed)*

```bash
python3 -m venv mdlab-env
source mdlab-env/bin/activate
pip install "mkl==2024.2.2" "intel-fortran-rt==2024.2.1"
export LD_LIBRARY_PATH=$VIRTUAL_ENV/lib:$LD_LIBRARY_PATH
```

*Option B: Intel oneAPI on a workstation or cluster*

```bash
source /opt/intel/oneapi/setvars.sh     # or: module load <your Intel module>
```

> [!IMPORTANT]
> MDLAB needs MKL libraries ending in `.so.2`, such as `libmkl_core.so.2`. MKL 2026 provides `.so.3` files, which do not work.

**Step 3.** Check that every library is found. This command should print nothing:

```bash
ldd MDLAB | grep "not found"
```

## 2. Preparing the trajectory

Put the trajectory in your working directory under the exact name below.

| MD code | Trajectory file | Velocity file | Keyword |
| :--- | :--- | :--- | :--- |
| LAMMPS | `trajectory.lammpstrj` | `velocity.lammpstrj` | `LAMMPS` |
| VASP | `XDATCAR` | – | `VASP` |
| DL-POLY | `HISTORY` | – | `DLPOLY` |
| GPUMD | `movie.xyz` | `velocity.out` | `GPUMD` |

**LAMMPS dump commands.** Write unwrapped coordinates and sort by atom ID:

```
dump         1 all custom 10 trajectory.lammpstrj id type xu yu zu
dump         2 all custom 10 velocity.lammpstrj   id type vx vy vz
dump_modify  1 sort id
dump_modify  2 sort id
```

With a 0.001 ps timestep, writing every 10 steps gives a frame spacing of 0.01 ps. That is the value for line 6 of `INP_MDLAB`.

> [!NOTE]
> - Use a constant-volume (NVT) run. MDLAB's LAMMPS and GPUMD readers are labelled "NVT only".
> - The order of elements in `INP_MDLAB` must match the order of atoms in the trajectory.
> - If no velocity file is available, set the second entry of line 1 to `0`. MDLAB then calculates velocities from the positions.

## 3. Running MDLAB

A working directory contains at least the trajectory and `INP_MDLAB`. Then:

```bash
export OMP_NUM_THREADS=8        # number of CPU threads
export OMP_STACKSIZE=1G         # memory per thread, needed for powder S(Q,E)
ulimit -s unlimited
/path/to/MDLAB | tee mdlab.log
```

MDLAB prints an example input, then your settings and its progress. A successful run ends with `End of Code!`.

Use a separate directory for each calculation, because MDLAB overwrites earlier results with the same file names.

## 4. The input file, INP_MDLAB

MDLAB reads this file line by line, so keep every line and its order. Text after `!` is a comment.

> [!IMPORTANT]
> Line 1 needs all four values. If one is missing, MDLAB prints `Error in Line 1` and can read the following lines incorrectly.

 This is the [working example for Na<sub>3</sub>PS<sub>4</sub>](../test/example01/INP_MDLAB):

```
LAMMPS 1 1 1            ! MD code, velocity file available (1/0), NMOL, neutron weighting (1/0)
1 0 0 0 0 0 0 0 0 0     ! DOS,ANGLE,DIFFRACTION,PDF,SQE,MSD,VAN-Hove,PROBABILITY,POLYVOL,LINEWIDTH
3                       ! Number of elements
Na P S                  ! Element names
162 54 216              ! Number of atoms of each element
1 1000 0.02 500 5       ! First frame, last frame, frame spacing (ps), time origins, interval for diffraction/PDF
1.0 3.0 2 S P S S Na S  ! Min and max bond length, number of angles, atom triplets
10 10 10                ! Maximum H K L for diffraction
1.0 0                   ! DOS broadening: fixed (meV) and % of energy
200 200                 ! Van Hove: origins, interval
3 0 0                   ! Supercell matrix, row 1
0 3 0                   ! Supercell matrix, row 2
0 0 3                   ! Supercell matrix, row 3
205 0.1                 ! Grid size, resolution (Angstrom)
300                     ! Simulation temperature (K)
```

| Line | Meaning | Used by |
| :---: | :--- | :--- |
| 1 | MD code; velocity file available (1 = yes, 0 = no); NMOL (1 in all examples); neutron weighting (1 = yes, 0 = no) | All |
| 2 | Ten calculation switches | All |
| 3 | Number of elements | All |
| 4 | Element names | All |
| 5 | Number of atoms of each element | All |
| 6 | First frame, last frame, time between frames in ps, number of time origins, frame interval for diffraction and PDF | All |
| 7 | Minimum and maximum bond length in Å, number of angle types, then three elements per angle with the central atom in the middle | Bond angles |
| 8 | Maximum H, K and L of the simulation cell | Diffraction |
| 9 | Broadening: a fixed width, and a percentage of the energy | Density of states |
| 10 | Number of time origins, and interval in frames between output times | Van Hove |
| 11–13 | 3×3 matrix that builds the simulation cell from the unit cell | S(Q,E), SED, probability maps |
| 14 | Number of grid points and grid resolution in Å; `205 0.1` in all examples | Reserved for 3D maps |
| 15 | Simulation temperature in K | Thermal properties |

> [!NOTE]
> Older files in `test`, named `INP_DEVEL` or `INP_MD2024`, use a shorter layout. For new work, start from a file in [`Examples/Old_Version`](../Examples/Old_Version).

**The ten switches on line 2.** Use `0` for off. Switch on one calculation at a time while you are learning.

| Position | Calculation | Value | Section |
| :---: | :--- | :---: | :---: |
| 1 | Phonon density of states, VACF, diffusion coefficient | 1 | [5.1](#51-phonon-density-of-states) |
| 2 | Bond angles | 1 | [5.2](#52-bond-angles) |
| 3 | Diffraction | 1 | [5.3](#53-diffraction) |
| 4 | Pair distribution | 1 | [5.4](#54-pair-distribution) |
| 5 | S(Q,E), QENS or SED | 1–6 | [5.5](#55-sqe-qens-and-sed) |
| 6 | Mean squared displacement | 1 | [5.6](#56-mean-squared-displacement) |
| 7 | Van Hove functions | 1–3 | [5.7](#57-van-hove-functions) |
| 8 | Probability map | 1 | [5.8](#58-probability-maps) |
| 9 | Polyhedral volumes | 1 | [5.9](#59-polyhedral-volumes) |
| 10 | Phonon linewidths | 1 | [5.10](#510-phonon-linewidths) |

## 5. Calculations

### 5.1 Phonon density of states

**Line 2:** `1 0 0 0 0 0 0 0 0 0`

MDLAB prints `NDOS in meV` and waits. Type the **maximum energy** you want in meV, for example `100`. In a batch job, send the answer automatically:

```bash
echo 100 | /path/to/MDLAB
```

| Output | Content |
| :--- | :--- |
| `DOS.DAT` | Energy (meV), partial density of states of each element, total |
| `NWDOS` | The same, neutron-weighted |
| `DOSXYZ.DAT` | Density of states resolved along x, y and z |
| `VACF.DAT` | Velocity auto-correlation function |

The diffusion coefficients from the VACF, in cm²/s, are printed on the screen. Example: [`Examples/Old_Version/DOS`](../Examples/Old_Version/DOS).

### 5.2 Bond angles

**Line 2:** `0 1 0 0 0 0 0 0 0 0`

Line 7 defines the angles. `1.0 3.0 2 S P S S Na S` means: consider bonds of 1.0–3.0 Å and calculate two angles, S–P–S and S–Na–S.

| Output | Content |
| :--- | :--- |
| `BONDANGLE.DAT` | Angle (degrees), then one distribution column for each angle type |
| `AVG_ANGLE.DAT` | Average angle for each atom triplet |

Example: [`Examples/Old_Version/Bond-Angle`](../Examples/Old_Version/Bond-Angle).

### 5.3 Diffraction

**Line 2:** `0 0 1 0 0 0 0 0 0 0`

H, K and L on line 8 refer to the **simulation cell**, not the unit cell. For a 3×3×3 supercell, the unit-cell reflection (2 0 0) is (6 0 0).

| Output | Content |
| :--- | :--- |
| `DIFFRACTION.DAT` | \|Q\| (Å⁻¹), H, K, L and the intensity of each reflection |
| `POWDER_DIFFRACTION.DAT` | Powder pattern: \|Q\| (Å⁻¹) and intensity |

Example: [`Examples/Old_Version/DIFFRACTION`](../Examples/Old_Version/DIFFRACTION).

### 5.4 Pair distribution

**Line 2:** `0 0 0 1 0 0 0 0 0 0`

The last number on line 6 sets the frame interval: `5` uses every fifth frame.

| Output | Content |
| :--- | :--- |
| `PDF.DAT` | r (Å), one column for each pair of elements, total |

Example: [`Examples/Old_Version/PDF`](../Examples/Old_Version/PDF).

### 5.5 S(Q,E), QENS and SED

The fifth switch selects the type of calculation:

| Switch 5 | Calculation | Additional files | Main output |
| :---: | :--- | :--- | :--- |
| 1 | Powder-averaged QENS | None beyond the structure files | `CSQWTOT##`, `ISQWTOT##` |
| 2 | Single-crystal S(Q,E), coherent and incoherent | `KLISTMAN` | `SQETOTAL` |
| 3 | Spectral energy density (SED) | `KLISTMAN` | `SEDTOTAL` |
| 4 | Powder-averaged S(Q,E) | None beyond the structure files | `SQEMAP` |
| 5 | S(Q,E) with transverse and longitudinal projection along a path | `KLISTMAN` | `ACOUSTIC` |
| 6 | The same on a grid in the Brillouin zone | `KGRID` | `ACOUSTIC####` |

Modes 5 and 6 also need switch 6 (MSD) set to `1`. Without it, the run stops with an error or writes only zeros. For mode 6, `KGRID` holds the largest index along each axis: `2 2 2` gives 27 Q points.

Examples: [`QENS`](../Examples/Old_Version/QENS), [`SQE`](../Examples/Old_Version/SQE), [`SED`](../Examples/Old_Version/SED), [`SQE_POWDER`](../Examples/Old_Version/SQE_POWDER), [`SQE_ACOUSTIC`](../Examples/Old_Version/SQE_ACOUSTIC) and [`SQE_ACOUSTIC_GRID`](../Examples/Old_Version/SQE_ACOUSTIC_GRID).

**Structure files.** Provide two files in VASP POSCAR format:
- `PPOSCAR`: the primitive or unit cell.
- `SPOSCAR`: the ideal supercell used in the simulation, with atoms in the **same order as the trajectory**.

Lines 11–13 of `INP_MDLAB` must describe the same supercell. For example, use `20 0 0 / 0 20 0 / 0 0 10` for a 20×20×10 supercell. For a cubic supercell built from a primitive face-centred cell, see [`Examples/Old_Version/SQE`](../Examples/Old_Version/SQE).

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

**Reading the output.** `SQETOTAL` and `SEDTOTAL` list one complete energy spectrum for each Q point, one after another. Both have energy in meV in the first column.

- `SQETOTAL`: total, coherent, incoherent.
- `SEDTOTAL`: one column for each element, then the total.

This Python example draws an S(Q,E) map:

```python
import numpy as np
import matplotlib.pyplot as plt

nq = 41                                   # number of Q points
data = np.loadtxt("SQETOTAL")
ne = len(data) // nq                      # energies per Q point
energy = data[:ne, 0]
sqe = data[:, 1].reshape(nq, ne)

plt.pcolormesh(np.arange(nq), energy, np.log10(sqe.T + 1e-9), vmin=1, vmax=4)
plt.ylim(0, 15)
plt.xlabel("Q point")
plt.ylabel("Energy (meV)")
plt.colorbar(label="log10 S(Q,E)")
plt.savefig("sqe.png", dpi=200)
```

**QENS output.** Each numbered pair of files covers one |Q| range of 0.2 Å⁻¹. File `01` covers 0.2–0.4 Å⁻¹, file `02` covers 0.4–0.6 Å⁻¹, and so on.

- `CSQWTOT##`: coherent spectrum for each pair of elements, then the total.
- `ISQWTOT##`: incoherent spectrum for each element, then the total.

Powder averages take much longer than single-crystal runs, because MDLAB calculates many Q points in each range.

### 5.6 Mean squared displacement

**Line 2:** `0 0 0 0 0 1 0 0 0 0`

| Output | Content |
| :--- | :--- |
| `MSD` | Time (ps), then the MSD of each element (Å²) |
| `MSDXYZ` | The same, resolved along x, y and z |

To get the diffusion coefficient, fit the linear part of the curve and divide the slope by 6:

$$D = \frac{1}{6}\,\frac{d\,\langle |\mathbf{r}(t)-\mathbf{r}(0)|^2 \rangle}{dt}$$

A slope of 1 Å²/ps corresponds to *D* = 1.67 × 10⁻⁵ cm²/s.

Example: [`Examples/Old_Version/MSD`](../Examples/Old_Version/MSD).

### 5.7 Van Hove functions

**Line 2:** `0 0 0 0 0 0 3 0 0 0`

| Switch 7 | Calculation |
| :---: | :--- |
| 1 | Self part only |
| 2 | Distinct part only |
| 3 | Both |

The second number on line 10 sets the spacing of the output times. With `200 200` and 0.02 ps between frames, MDLAB writes curves at 0, 4, 8, 12 and 16 ps.

| Output | Content |
| :--- | :--- |
| `VANHOVE_SELF_X` | r (Å), then the self part for element X at each time |
| `VANHOVE_PAIR_X-Y` | r (Å), then the distinct part for the pair X–Y at each time |

> [!WARNING]
> The self part (`VANHOVE_SELF_X`) is unreliable in this program version and can change from run to run. The distinct part is not affected.

Example: [`Examples/Old_Version/VANHOVE`](../Examples/Old_Version/VANHOVE).

### 5.8 Probability maps

**Line 2:** `0 0 0 0 0 0 0 1 0 0`

This folds the whole trajectory into one unit cell to show where atoms spend their time, which makes diffusion pathways visible.

1. Save the unit cell as `REF.vasp` in POSCAR format.
2. On lines 11–13, enter the supercell matrix relative to `REF.vasp`.
3. Run MDLAB and open the output in [VESTA](https://jp-minerals.org/vesta/en/).

| Output | Content |
| :--- | :--- |
| `PROB_X.vasp` | Probability density of element X |
| `PROBTOTAL.vasp` | Probability density of all atoms |

Example: [`Examples/Old_Version/PROBABILITY_MAP`](../Examples/Old_Version/PROBABILITY_MAP).

### 5.9 Polyhedral volumes

**Line 2:** `0 0 0 0 0 0 0 0 1 0`

This follows the volume of tetrahedra and octahedra over time. MDLAB asks for further values on the screen. It also needs `TETRAINDEX` or `OCTAINDEX`, which list the atoms of each polyhedron. Please contact the author for their format. Template: [`Examples/Old_Version/POLYVOL`](../Examples/Old_Version/POLYVOL).

### 5.10 Phonon linewidths

**Line 2:** `0 0 0 0 0 0 0 0 0 1`

This projects the atomic velocities on phonon eigenvectors and fits each mode to obtain its energy, linewidth and lifetime.

| Input file | Content |
| :--- | :--- |
| `PPOSCAR`, `SPOSCAR` | Unit cell and supercell, as in [section 5.5](#55-sqe-qens-and-sed) |
| `band.yaml` | Phonopy band output **with eigenvectors**, at the Q points you want |
| `INP_EV` | Settings for the fit, one value per line |

`INP_EV` contains:

```
2            number of Q points
21           number of atoms in the unit cell
band.yaml    phonopy file
0            IDOS
300          temperature (K)
1            index of the first Q point
```

| Output | Content |
| :--- | :--- |
| `KAPPA_LIFE` | For each Q point and mode: energy W0 (meV), FWHM (meV), lifetime TAU (ps), velocity, mean free path and thermal-conductivity contributions |
| `KAPPA_VS_E`, `KAPPA_VS_L` | Cumulative thermal conductivity against energy and mean free path |
| `EVP_####` | Mode-resolved spectrum at each Q point: energy, then one column per mode |
| `FIT_####` | The fitted spectra, in the same layout |

> [!WARNING]
> This program version gives lifetimes and thermal conductivities that are **twice too large**. It uses the decay time of the vibration amplitude instead of its energy. Divide `TAU`, `LAMBDA` and all `KAPPA` values by 2. Energies and linewidths are correct. The December 2026 version is corrected.

Example: [`Examples/Old_Version/Linewidth/Frequency`](../Examples/Old_Version/Linewidth/Frequency).

## 6. Choosing the simulation length and time step

The trajectory sets the energy resolution and range of every spectrum. For *N* frames separated by Δ*t* (in ps):

| Quantity | Formula | Example: 8192 frames, 0.01 ps |
| :--- | :--- | :--- |
| Energy step | 4.136 / (*N* Δ*t*) meV | 0.05 meV |
| Maximum energy | 4.136 / (2 Δ*t*) meV | 207 meV |

- **For finer energy resolution**, run longer.
- **For higher energies**, write frames more often.
- **Use 2<sup>N</sup> frames**, such as 4096, 8192 or 16384. MDLAB pads other lengths with zeros.
- **For finer steps in Q**, use a larger supercell.

## 7. Troubleshooting

| Problem | Solution |
| :--- | :--- |
| `error while loading shared libraries: libmkl_intel_lp64.so.2` | The Intel libraries are missing, or MKL is too new. See [Installation](#1-installation). |
| `Permission denied` | Run `chmod +x MDLAB`. |
| MDLAB seems to stop at `NDOS in meV` | It is waiting for the maximum energy. Type a number such as `100`. |
| `DOS.DAT` contains only a header | The maximum energy was below 1 meV. Enter a whole number such as `100`. |
| `Error in Line N` | Line N of `INP_MDLAB` is missing or has the wrong number of values. Compare it with [section 4](#4-the-input-file-inp_mdlab). `Error in Line 1` means that one of its four values is missing. |
| `rm: cannot remove ...` | Harmless. MDLAB is clearing old results that do not exist. |
| `end-of-file during read ... PPOSCAR` | `PPOSCAR` or `SPOSCAR` is missing. MDLAB creates an empty file when it cannot find one. |
| `SIGSEGV` or `segmentation fault` | Run `ulimit -s unlimited` and `export OMP_STACKSIZE=1G`, then try again. |
| `*****` or very large numbers in `BONDANGLE.DAT` | A known problem in some builds. Do not use these values; contact the author for an updated build. |
| `insufficient virtual memory` | The trajectory does not fit in memory. Use fewer frames on line 6, or a machine with more memory. |
| `ACOUSTIC` contains only zeros | Set switch 6 (MSD) to `1` together with switch 5. |
| Spectrum is noisy | Use a longer trajectory or a larger broadening on line 9. |
| S(Q,E) looks wrong or featureless | Check that `SPOSCAR` has the same atom order as the trajectory, and that the Q points fit the supercell. |

Still stuck? Write to [mayankaditya@gmail.com](mailto:mayankaditya@gmail.com) with your `INP_MDLAB` and `mdlab.log`.

## 8. Output file reference

| File | Calculation | Section |
| :--- | :--- | :---: |
| `DOS.DAT`, `NWDOS`, `DOSXYZ.DAT`, `VACF.DAT` | Density of states and VACF | [5.1](#51-phonon-density-of-states) |
| `BONDANGLE.DAT`, `AVG_ANGLE.DAT` | Bond angles | [5.2](#52-bond-angles) |
| `DIFFRACTION.DAT`, `POWDER_DIFFRACTION.DAT` | Diffraction | [5.3](#53-diffraction) |
| `PDF.DAT` | Pair distribution | [5.4](#54-pair-distribution) |
| `SQETOTAL`, `SEDTOTAL`, `SQEMAP`, `CSQWTOT##`, `ISQWTOT##`, `ACOUSTIC` | S(Q,E), SED and QENS | [5.5](#55-sqe-qens-and-sed) |
| `KVALUES`, `KFRAC_KCART` | Q points used, in simulation-cell and Cartesian units | [5.5](#55-sqe-qens-and-sed) |
| `MSD`, `MSDXYZ` | Mean squared displacement | [5.6](#56-mean-squared-displacement) |
| `VANHOVE_SELF_*`, `VANHOVE_PAIR_*` | Van Hove functions | [5.7](#57-van-hove-functions) |
| `PROB_*.vasp`, `PROBTOTAL.vasp` | Probability maps | [5.8](#58-probability-maps) |
| `KAPPA_LIFE`, `KAPPA_VS_E`, `KAPPA_VS_L`, `EVP_*`, `FIT_*` | Phonon linewidths | [5.10](#510-phonon-linewidths) |

Files in the `test` folder came from earlier versions, so some have different names. For example, `GRTAVG.DAT` corresponds to `PDF.DAT`, and `ANGLEVAR.DAT` to `BONDANGLE.DAT`.

---

**Please cite:** M. K. Gupta, *Computer Physics Communications* **320**, 109982 (2026). [doi:10.1016/j.cpc.2025.109982](https://doi.org/10.1016/j.cpc.2025.109982)
