# MDLAB Feature Guide

[← Main page](../README.md) · [User manual](USER_MANUAL.md) · [Examples](../Examples)

This guide explains all 18 features of the new MDLAB version (December 2026): what each one calculates, how to switch it on, the method behind it and what it writes.

> [!IMPORTANT]
> This guide describes the **new version**. The [user manual](USER_MANUAL.md) and [`Examples/Old_Version`](../Examples/Old_Version) describe the earlier program, which has ten switches. [Section 4](#4-differences-from-the-earlier-version) lists the differences.
>
> Ready-to-run inputs for every feature are in [`Examples`](../Examples).

## Contents

1. [Compile and run](#1-compile-and-run)
2. [Trajectory formats](#2-trajectory-formats): [LAMMPS](#21-lammps) · [VASP](#22-vasp) · [GPUMD](#23-gpumd)
3. [The input file](#3-the-input-file)
4. [Differences from the earlier version](#4-differences-from-the-earlier-version)
5. [Features](#5-features)

| Switch | Feature | Switch | Feature |
| :---: | :--- | :---: | :--- |
| 1 | [Phonon density of states](#switch-1-phonon-density-of-states) | 10 | [Phonon linewidth and thermal conductivity](#switch-10-phonon-linewidth-and-thermal-conductivity) |
| 2 | [Bond-angle distribution](#switch-2-bond-angle-distribution) | 11 | [Correlated diffusion](#switch-11-correlated-diffusion-experimental) 🧪 |
| 3 | [Diffraction](#switch-3-diffraction) | 12 | [Snapshot in VASP format](#switch-12-snapshot-in-vasp-format) |
| 4 | [Pair distribution function](#switch-4-pair-distribution-function) | 13 | [Trajectory smoothing](#switch-13-trajectory-smoothing-experimental) 🧪 |
| 5 | [S(Q,E), QENS and SED](#switch-5-sqe-qens-and-sed) | 14 | [Jump analysis](#switch-14-jump-analysis-experimental) 🧪 |
| 6 | [Mean squared displacement](#switch-6-mean-squared-displacement) | 15 | [Atomic displacement tensor](#switch-15-atomic-displacement-tensor) |
| 7 | [Van Hove functions](#switch-7-van-hove-functions) | 16 | [3D pair distribution function](#switch-16-3d-pair-distribution-function) |
| 8 | [Atomic probability density](#switch-8-atomic-probability-density) | 17 | [Diffuse scattering](#switch-17-diffuse-scattering) |
| 9 | [Polyhedral volumes](#switch-9-polyhedral-volumes) | 18 | [Triplet area](#switch-18-triplet-area) |

🧪 = **experimental**. These features are still being developed. Check their results independently before using them in a publication.

---

## 1. Compile and run

MDLAB is one Fortran source file. It needs FFTW3 and LAPACK, and runs in parallel with MPI and OpenMP. If you received a ready-made executable, skip to **Run**.

**Intel compiler and MKL**

```bash
source /opt/intel/oneapi/setvars.sh
mpiifx -O3 -qopenmp -I${MKLROOT}/include/fftw MDLAB_Dec2026.F90 -o MDLAB -qmkl
```

MKL supplies both FFTW3 and LAPACK. With an older Intel MPI, use `mpiifort` and the same options.

**GNU compiler**

```bash
sudo apt install gfortran openmpi-bin libopenmpi-dev libfftw3-dev liblapack-dev libblas-dev
mpif90 -O3 -fopenmp -ffree-line-length-none -fallow-argument-mismatch \
       MDLAB_Dec2026.F90 -o MDLAB -lfftw3 -llapack -lblas
```

**Run**

```bash
cd my_run/                                      # contains INP_MDLAB and the trajectory
export OMP_NUM_THREADS=8                        # OpenMP threads for each MPI rank
export OMP_STACKSIZE=512M
ulimit -s unlimited
mpirun -np 4 /path/to/MDLAB > mdlab.log 2>&1
```

Keep MPI ranks × threads at or below the number of CPU cores. Use the `mpirun` that belongs to the MPI library MDLAB was built with. On one machine, `mpirun -np 1` is enough.

A successful run ends with `End of Code!`. Every run also writes `DRIFT.dat`, the drift of the whole system, which MDLAB removes before the analysis.

## 2. Trajectory formats

| MD code | Trajectory file | Velocities |
| :--- | :--- | :--- |
| LAMMPS | `trajectory.lammpstrj` | Separate file, `velocity.lammpstrj` |
| VASP | `XDATCAR` | Calculated by MDLAB |
| GPUMD | `dump.xyz` | Same file, in the `vel` columns |
| DL-POLY | `HISTORY` | – |

For every format:

- **Velocities:** if they are not available, MDLAB calculates them from the positions by finite differences.
- **Unwrapping:** atoms that cross a cell boundary must be followed continuously for the MSD and many other results. MDLAB unwraps wrapped trajectories, but saving unwrapped positions during the simulation is safer.
- **Order of atoms:** must be the same in every frame, and must follow the element order in `INP_MDLAB`.

### 2.1 LAMMPS

MDLAB reads positions and velocities from two files. Choose one of these four column layouts.

| Layout | `trajectory.lammpstrj` | `velocity.lammpstrj` |
| :--- | :--- | :--- |
| ID and type | `id type xu yu zu` | `id type vx vy vz` |
| Type only | `type xu yu zu` | `type vx vy vz` |
| Coordinates only | `xu yu zu` | `vx vy vz` |
| Element name | `element xu yu zu` | `element vx vy vz` |

LAMMPS commands for the first layout, writing every 10 steps:

```
dump         1 all custom 10 trajectory.lammpstrj id type xu yu zu
dump         2 all custom 10 velocity.lammpstrj   id type vx vy vz
dump_modify  1 sort id
dump_modify  2 sort id
```

For the element layout, give the names as well:

```
dump_modify  1 element Na Cl O sort id
dump_modify  2 element Na Cl O sort id
```

> [!WARNING]
> `sort id` is required. Without it, LAMMPS can change the order of atoms between frames, and the results will be wrong.

**Structure of one frame** (from [`test/example01`](../test/example01)):

```
ITEM: TIMESTEP
0
ITEM: NUMBER OF ATOMS
432
ITEM: BOX BOUNDS xy xz yz pp pp pp
0.0 20.9895 0.0
0.0 20.9895 0.0
0.0 20.9895 0.0
ITEM: ATOMS id type xu yu zu
1 1 0 0 3.49825
2 1 6.9965 0 3.49825
...
```

`xu yu zu` are unwrapped coordinates. If your files have other names, link them:

```bash
ln -s my_positions.lammpstrj  trajectory.lammpstrj
ln -s my_velocities.lammpstrj velocity.lammpstrj
```

### 2.2 VASP

MDLAB reads `XDATCAR` from a constant-volume run (`ISIF = 2`), where the cell is written once at the top.

```
Test                                          comment
     1                                        scale factor
   9.220000   0.000000   0.000000             cell vector a (Å)
   0.000000   9.220000   0.000000             cell vector b
   0.000000   0.000000   9.220000             cell vector c
  Li  O                                       element names
  64  32                                      number of atoms of each element
Direct configuration=     1                   start of frame 1
  0.12500000  0.12500000  0.12500000          fractional coordinates, one atom per line
  0.62500000  0.12500000  0.12500000
  ...
Direct configuration=     2                   start of frame 2
  0.12360010  0.12487537  0.12421034
  ...
```

The text on the right is explanation and is not part of the file. `XDATCAR` has no velocities, so set the velocity flag to `0`. MDLAB unwraps the coordinates and calculates the velocities.

### 2.3 GPUMD

MDLAB reads the extended XYZ format:

```
112000
Time=100010.00 pbc="T T T" Lattice="ax ay az bx by bz cx cy cz" Properties=species:S:1:pos:R:3:vel:R:3
Br -2.37972542 5.75746905 3.01265663 0.00239428 -0.00207453 -0.00096608
Br -1.64887181 6.28938680 12.68657843 0.00169390 0.00055509 -0.00141669
...
```

| Part | Meaning |
| :--- | :--- |
| First line | Number of atoms |
| `Lattice` | Nine numbers: the three cell vectors, one after another |
| `species:S:1` | One text column, the element |
| `pos:R:3` | Three number columns, the position |
| `vel:R:3` | Three number columns, the velocity (if saved) |

This block repeats for every frame.

## 3. The input file

One text file, `INP_MDLAB`, controls everything. Lines are read in order, and text after `!` is a comment.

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

If line 2 has fewer than 18 switches, the missing ones are set to 0.

**Line 6 explained**

| Value | Meaning |
| :--- | :--- |
| `1` | First frame to use |
| `32768` | Last frame to use |
| `0.01` | Time between saved frames, in ps |
| `16493` | Number of time origins for the MSD |
| `10` | Stride: use every 10th frame for diffraction, bond angles, PDF, 3D PDF and diffuse scattering |

To skip equilibration, raise the first frame. With 10000 saved frames, `1001 10000` drops the first 1000 and analyses 9000.

> [!TIP]
> The number of frames used is last − first + 1. For S(Q,E), QENS, SED and linewidths, 2<sup>n</sup> frames (8192, 16384, 32768 and so on) are a good choice. Other lengths also work: MDLAB leaves out a few frames at the end if that makes the calculation faster.

**Optional sixth value on line 6.** Add a number to read only every n-th frame and save memory. For example, `1 32768 0.01 16493 10 4` reads every 4th frame.

## 4. Differences from the earlier version

| Item | Earlier version | New version |
| :--- | :--- | :--- |
| Switches on line 2 | 10 | 18 |
| Line 14 | Grid size and resolution | Simulation temperature |
| Line 15 | Simulation temperature | 3D PDF settings |
| Switch 7 (Van Hove) | 1 = self, 2 = distinct, 3 = both | 1 = both, at selected times; 2 = both, on a full time grid |
| Switch 10 (linewidth) | 1 | 1 = energy domain, 2 = time domain |
| Density of states | Asks for the maximum energy | Does not ask |
| Phonopy file for linewidths | `band.yaml` | `band.yaml` or `mesh.yaml` |
| GPUMD trajectory | `movie.xyz` | `dump.xyz` |
| Parallel computing | OpenMP | MPI and OpenMP |

---

## 5. Features

Each feature shows the first two lines of `INP_MDLAB`. The other lines follow [section 3](#3-the-input-file). Equation numbers refer to the [MDLAB paper](https://doi.org/10.1016/j.cpc.2025.109982).

### Switch 1: Phonon density of states

```
LAMMPS 1 1 1
1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
```

**Needs:** velocities, or positions.

Shows how many vibrations exist at each energy, for each element and in total. It also gives the neutron-weighted version, which is what an inelastic neutron scattering experiment measures.

The partial density of states of element *j* is the Fourier transform of its velocity autocorrelation (Eq. 3):

```math
g_j(E)=\frac{1}{\langle \vec v_j(0)\cdot\vec v_j(0)\rangle}\int e^{iEt/\hbar}\,\langle \vec v_j(t)\cdot\vec v_j(0)\rangle\,dt
```

The total and the neutron-weighted total follow (Eqs. 4, 5), where σ is the neutron cross-section and *M* the mass:

```math
g(E)=\sum_j g_j(E),\qquad g^{(n)}(E)=\sum_k\frac{\sigma_k}{M_k}\,g_k(E)
```

Without a velocity file, MDLAB uses

```math
\vec v_i(t)\simeq\frac{\vec r_i(t+\Delta t)-\vec r_i(t-\Delta t)}{2\,\Delta t}
```

Line 9 sets a Gaussian broadening, useful for matching an instrument's resolution:

```math
\mathrm{FWHM}(E)=\sqrt{\mathrm{FWHM}_1^2+(\mathrm{FWHM}_2\cdot E/100)^2}
```

**Output:** `DOS.DAT` (partial and total), `NWDOS` (neutron-weighted), `DOSXYZ.DAT` (x, y and z), `VACF.DAT`.

### Switch 2: Bond-angle distribution

```
LAMMPS 0 1 1
0 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
```

**Needs:** positions. **Settings:** line 7.

Gives the distribution of chosen bond angles. Use it to follow tilting or distortion of polyhedra in framework structures.

`1.0 3.0 2 S P S S Na S` means: use bonds of 1.0 to 3.0 Å, and calculate two angles, S–P–S and S–Na–S. The middle atom is the centre.

Bond vectors use the nearest periodic image, where **h** is the cell matrix:

```math
\mathbf r_{ij}=\mathbf r_j-\mathbf r_i-\mathbf h\,\mathrm{nint}\big(\mathbf h^{-1}(\mathbf r_j-\mathbf r_i)\big)
```

```math
\theta_{jik}=\arccos\!\left(\frac{\mathbf r_{ij}\cdot\mathbf r_{ik}}{|\mathbf r_{ij}|\,|\mathbf r_{ik}|}\right),\qquad r_{\min}\le|\mathbf r_{ij}|,|\mathbf r_{ik}|\le r_{\max}
```

All angles are collected in a histogram and averaged over time.

**Output:** `BONDANGLE.DAT` (distribution of each angle), `AVG_ANGLE.DAT` (average angles).

### Switch 3: Diffraction

```
LAMMPS 0 1 1
0 0 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
```

**Needs:** positions. **Settings:** line 8 (maximum H K L) and the stride on line 6.

Calculates the powder diffraction pattern with neutron and X-ray weights. Thermal motion is included directly through the trajectory, so no Debye–Waller model is needed.

```math
\mathbf Q_{hkl}=h\,\mathbf b_1+k\,\mathbf b_2+l\,\mathbf b_3
```

```math
F(\mathbf Q,t)=\sum_{j=1}^{N}w_j(Q)\,e^{i\mathbf Q\cdot\mathbf r_j(t)},\qquad I_{\mathrm{Bragg}}(\mathbf Q)=\big|\langle F(\mathbf Q,t)\rangle_t\big|^2
```

The weight *w* is the neutron scattering length *b*, or the X-ray form factor *f(Q)*. Intensities with the same |Q| are added to form the powder pattern. H, K and L refer to the **simulation cell**.

| Value | Method | Output |
| :---: | :--- | :--- |
| 1 | Sum over H K L, as above | `diffraction_powder.dat`, `diffraction_hkl.dat` |
| 2 | From the pair distribution function. Much faster | `diffraction_powder_debye.dat` |

### Switch 4: Pair distribution function

```
LAMMPS 0 1 1
0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0
```

**Needs:** positions. **Settings:** stride on line 6.

Gives the probability of finding two atoms a distance *r* apart, for every pair of elements, with neutron- and X-ray-weighted totals (Eq. 11):

```math
g_{\alpha\beta}(r)=\frac{1}{4\pi r^2N_\alpha N_\beta}\sum_{i\in\alpha}\sum_{j\in\beta}\big\langle\delta(r-|\vec r_{ij}|)\big\rangle
```

```math
g(r)=\frac{\sum_{\alpha\beta}c_\alpha c_\beta\,w_\alpha w_\beta\,g_{\alpha\beta}(r)}{\big(\sum_\alpha c_\alpha w_\alpha\big)^2}
```

Integrating a peak gives the coordination number:

```math
n_{\alpha\beta}(r)=4\pi\rho_\beta\int_0^r g_{\alpha\beta}(r')\,r'^2\,dr'
```

**Output:** `PDF.DAT`, with every pair, the total, and the X-ray- and neutron-weighted totals.

### Switch 5: S(Q,E), QENS and SED

The value of this switch selects one of six calculations.

| Value | Calculation | Needs | Extra files |
| :---: | :--- | :--- | :--- |
| 1 | [Powder QENS](#value-1-powder-qens) | Positions | `PPOSCAR`, `SPOSCAR` |
| 2 | [Single-crystal S(Q,E)](#value-2-single-crystal-sqe) | Positions | `KLISTMAN`, `PPOSCAR`, `SPOSCAR` |
| 3 | [Phonon spectral energy density](#value-3-phonon-spectral-energy-density) | Velocities | `KLISTMAN`, `PPOSCAR`, `SPOSCAR` |
| 4 | [Powder S(\|Q\|,E)](#value-4-powder-sqe) | Positions | `PPOSCAR`, `SPOSCAR` |
| 5 | [Transverse and longitudinal S(Q,E)](#value-5-transverse-and-longitudinal-sqe) | Both | `KLISTMAN`, `PPOSCAR`, `SPOSCAR` |
| 6 | [The same, on a Q grid](#value-6-transverse-and-longitudinal-sqe-on-a-grid) (earlier version only) | Both | `KGRID`, `PPOSCAR`, `SPOSCAR` |

`PPOSCAR` is the primitive cell and `SPOSCAR` the supercell. `KLISTMAN` lists the Q path and `KGRID` the Q grid. Their formats are in the [user manual](USER_MANUAL.md#55-sqe-qens-and-sed).

**Choosing the simulation size.** The length τ₀ (in ps) sets the energy resolution. The supercell N₁×N₂×N₃ sets the Q resolution:

```math
\Delta E=\frac{4.136}{\tau_0}\ \mathrm{meV},\qquad \Delta\vec q=\frac{\vec a^*}{N_1}+\frac{\vec b^*}{N_2}+\frac{\vec c^*}{N_3}
```

| Calculation | Supercell | Length |
| :--- | :--- | :--- |
| QENS (value 1) | Moderate, 1,000–10,000 atoms | Long, about 1 ns or more |
| Phonons (values 2–6) | Large, about 10×10×10 cells | Moderate, about 100 ps for 0.04 meV |

#### Value 1: Powder QENS

```
LAMMPS 0 1 1
0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 0 0
```

Calculates coherent and incoherent quasi-elastic spectra for |Q| from 0.2 to 4 Å⁻¹, in bins of 0.2 Å⁻¹. Broadening around zero energy shows that atoms are diffusing.

The measured intensity combines both parts (Eq. 7):

```math
I(Q,E)=\frac12\sum_{ij}b^i_{\mathrm{coh}}b^j_{\mathrm{coh}}S^{ij}_{\mathrm{coh}}(Q,E)+\sum_i\big(b^i_{\mathrm{inc}}\big)^2S^i_{\mathrm{inc}}(Q,E)
```

The incoherent part of element *I* (Eq. 8) is

```math
S^I_{\mathrm{inc}}(Q,E)=\frac{1}{2\pi}\int_{-\infty}^{\infty}\sum_i e^{iQ\cdot\vec R_i(0)}\,e^{-iQ\cdot\vec R_i(t)}\,e^{iEt/\hbar}\,dt
```

Fit each spectrum with an elastic line plus a Lorentzian of half-width Γ, convolved with the resolution *R* (Eq. 10):

```math
S(Q,E)=\Big[A\,\delta(E)+B\,\frac{\pi\Gamma}{\Gamma^2+\omega^2}\Big]\otimes R(Q,E)+C(Q,E)
```

Then fit Γ(Q) with the Chudley–Elliott model to get the jump length *l*, the residence time τ and the diffusion coefficient *D*:

```math
\Gamma(Q)=\frac{\hbar}{\tau}\Big[1-\frac{\sin(Ql)}{Ql}\Big],\qquad D=\frac{l^2}{6\tau}
```

**Output:** `ISQWTOT##` (incoherent) and `CSQWTOT##` (coherent) against energy, and `IFQT##`, `CFQT##` against time. File `01` covers 0.2–0.4 Å⁻¹, `02` covers 0.4–0.6 Å⁻¹, and so on.

#### Value 2: Single-crystal S(Q,E)

```
LAMMPS 0 1 1
0 0 0 0 2 0 0 0 0 0 0 0 0 0 0 0 0 0
```

Calculates coherent and incoherent S(Q,E) along the path in `KLISTMAN`. Compare it directly with triple-axis or time-of-flight measurements on a single crystal. The coherent part between elements *I* and *J* (Eq. 9) is

```math
S^{I-J}_{\mathrm{coh}}(\mathbf Q,E)=\frac{1}{2\pi}\int_{-\infty}^{\infty}\sum_{i,j}e^{i\mathbf Q\cdot\vec R_i(0)}\,e^{-i\mathbf Q\cdot\vec R_j(t)}\,e^{iEt/\hbar}\,dt
```

**Output:** `SQETOTAL`, with total, coherent and incoherent S(Q,E) for each Q point, one after another.

#### Value 3: Phonon spectral energy density

```
LAMMPS 1 1 1
0 0 0 0 3 0 0 0 0 0 0 0 0 0 0 0 0 0
```

Shows the energy in vibrations at each wavevector and energy, in total and for each element. It gives phonon dispersion at finite temperature, with anharmonic shifts and broadening included. Save the velocities during the MD run (Eq. 6):

```math
\varphi(\vec q,E)=\frac{1}{4\pi\tau_0N}\sum_{\alpha,k}m_k\left|\sum_{n=1}^{N}\int_0^{\tau_0}\dot u_\alpha\big(\begin{smallmatrix}n\\k\end{smallmatrix};t\big)\,\exp\!\big[i\vec q\cdot\vec r\big(\begin{smallmatrix}n\\k\end{smallmatrix}\big)-iEt/\hbar\big]dt\right|^2
```

Here α is the direction (x, y, z), *k* the atom in the unit cell and *n* the unit cell.

**Output:** `SEDTOTAL`, with each element and the total for each Q point, one after another.

#### Value 4: Powder S(|Q|,E)

```
LAMMPS 0 1 1
0 0 0 0 4 0 0 0 0 0 0 0 0 0 0 0 0 0
```

Averages S(Q,E) over all directions for |Q| up to 20 Å⁻¹, in bins of 0.1 Å⁻¹. Compare it with inelastic neutron scattering from a powder.

```math
S(|Q|,E)=\frac{1}{N_{\mathbf Q}}\sum_{|\mathbf Q|\in[Q,\,Q+\Delta Q)}S(\mathbf Q,E)
```

**Output:** `SQEMAP`, `SQEMAP_COH` and `SQEMAP_INC`. Each row is one \|Q\| bin and each column one energy.

#### Value 5: Transverse and longitudinal S(Q,E)

```
LAMMPS 1 1 1
0 0 0 0 5 0 0 0 0 0 0 0 0 0 0 0 0 0
```

Separates acoustic vibrations into transverse (TA, motion perpendicular to the wave) and longitudinal (LA, motion along the wave). It works for crystals, glasses and liquids. Each velocity is split relative to the wave direction q̂ (Eqs. 14–16):

```math
\vec j_T(\vec q,t)=\sum_i\{\vec v_i-(\vec v_i\cdot\hat q)\,\hat q\}\,e^{i\vec q\cdot\vec r_i(t)},\qquad \vec j_L(\vec q,t)=\sum_i(\vec v_i\cdot\hat q)\,\hat q\,e^{i\vec q\cdot\vec r_i(t)}
```

```math
S_{T/L}(\vec q,E)=\int_0^\infty\big\langle\vec j_{T/L}(\vec q,t)\cdot\vec j_{T/L}(-\vec q,0)\big\rangle\,e^{iEt/\hbar}\,dt
```

**Output:** `ACOUSTIC`, with the transverse and longitudinal spectrum for each Q point, one after another.

#### Value 6: Transverse and longitudinal S(Q,E) on a grid

```
LAMMPS 1 1 1
0 0 0 0 6 0 0 0 0 0 0 0 0 0 0 0 0 0
```

> [!NOTE]
> This option is in the [earlier program](../Examples/Old_Version/SQE_ACOUSTIC_GRID). It is not available in the December 2026 version.

The same as value 5, on a three-dimensional grid defined in `KGRID`:

```math
\vec q_{n_1n_2n_3}=\frac{n_1}{N_1}\vec a^*+\frac{n_2}{N_2}\vec b^*+\frac{n_3}{N_3}\vec c^*
```

Take constant-energy or constant-Q cuts through the result to map how the acoustic modes depend on direction.

### Switch 6: Mean squared displacement

```
LAMMPS 0 1 1
0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 0
```

**Needs:** positions. **Settings:** time origins on line 6.

Tracks how far atoms move with time, which gives the diffusion coefficient. The average uses many time origins (Eq. 2):

```math
\langle u_j^2(\tau)\rangle=\frac{1}{N_jN_{\mathrm{origin}}}\sum_{j=1}^{N_j}\sum_{i=1}^{N_{\mathrm{origin}}}\big|\vec r_j(\tau+t_i)-\vec r_j(t_i)\big|^2
```

The slope gives *D*, and repeating at several temperatures gives the activation energy:

```math
D=\lim_{\tau\to\infty}\frac{\langle u^2(\tau)\rangle}{6\tau},\qquad D=D_0\,e^{-E_a/k_BT}
```

| Value | Method |
| :---: | :--- |
| 1 | Uses the number of time origins on line 6 |
| 2 | Uses all time origins, with a fast algorithm |
| 3 | Low-memory version of 1 |

**Output:** `MSD`, `MSDXYZ` (x, y and z), `MSD_Atoms` (values 1 and 2, each atom) and `HAVEN_RATIO.dat` (diffusion coefficients).

For value 1, only the first (frames − origins) points have full statistics. Increase the number of origins until the curve stops changing, then fit the straight part.

For atoms that only vibrate, the expected value from phonons of energy *E* (Eq. 1) is a useful check:

```math
\langle u_k^2(T,E)\rangle=\Big(n+\frac12\Big)\frac{\hbar^2}{m_kE}\,g_k(E),\qquad n=\Big[\exp\Big(\frac{E}{k_BT}\Big)-1\Big]^{-1}
```

### Switch 7: Van Hove functions

```
LAMMPS 0 1 1
0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0
```

**Needs:** positions. **Settings:** line 10 (time origins, interval in frames).

| Value | Output |
| :---: | :--- |
| 1 | Curves of G(r,t) against *r* at times 0, 1×, 2×, 3× the interval: `VANHOVE_SELF_X`, `VANHOVE_PAIR_X-Y` |
| 2 | A full map of G(r,t) against distance and time: `VANHOVE_GRID_*.dat`. Takes much longer |

The **self** part shows how far one atom has moved after time *t* (Eq. 12). The **distinct** part shows where other atoms are relative to where an atom started (Eq. 13).

```math
G_s^I(r,t)=\frac{1}{N_I}\sum_{i=1}^{N_I}\delta\big(r-|\vec r^{\,I}_i(0)-\vec r^{\,I}_i(t)|\big)
```

```math
G_d^{IJ}(r,t)=\frac1N\sum_{i\ne j}\delta\big(r-|\vec r^{\,I}_i(0)-\vec r^{\,J}_j(t)|\big)
```

Simple diffusion gives a Gaussian self part. Extra peaks show hopping between sites.

### Switch 8: Atomic probability density

```
LAMMPS 0 1 1
0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0
```

**Needs:** positions and `REF.vasp` (the unit cell). **Settings:** supercell matrix on lines 11–13 and temperature on line 14.

Shows where atoms spend their time. The supercell is folded into one unit cell, divided into 100×100×100 small boxes:

```math
P_\alpha(\mathbf s)=\frac{1}{N_t\,\Delta V}\sum_t\sum_{i\in\alpha}\mathbf 1\big[\mathbf s_i^{\mathrm{uc}}(t)\in\mathrm{voxel}(\mathbf s)\big]
```

The density gives a free-energy map and an estimate of the barrier between sites:

```math
F(\mathbf s)=-k_BT\,\ln\frac{P(\mathbf s)}{P_{\max}},\qquad E_b\approx F_{\mathrm{saddle}}-F_{\mathrm{site}}
```

**Output:** `PROB_X.vasp` for each element and `PROBTOTAL.vasp`, for [VESTA](https://jp-minerals.org/vesta/en/).

### Switch 9: Polyhedral volumes

```
LAMMPS 0 1 1
0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0
```

| Value | How polyhedra are defined |
| :---: | :--- |
| 1 | You list the atoms in `TETRAINDEX` and/or `OCTAINDEX` |
| 2 | General polyhedra with any number of atoms, listed in `POLYINDEXGEN` (advanced) |
| 3 | MDLAB finds the atoms around each centre, using `INP_POLYVOLAUTO` |

**Value 1.** Each line of `TETRAINDEX` has a number followed by four atom numbers, for example `1 273 262 304 351`. `OCTAINDEX` has six atom numbers. The program then asks for the number of tetrahedra and octahedra:

```bash
echo "54 0" | mpirun -np 1 /path/to/MDLAB
```

**Output:** `TETRAVOL`, `AVGTETRAVOL`, `TETRAAREA`, `OCTAVOL`, `AVGOCTAVOL`.

**Value 3.** `INP_POLYVOLAUTO` has three lines:

```
P S        centre and ligand elements
3.0        cutoff distance (Å)
4 4        number of nearest ligands (0 = all within the cutoff), minimum number
```

**Output:** `POLYVOLAUTO_AVG`, `POLYVOLAUTO_TOTDIST`, `POLYVOLAUTO_CN`, `POLYVOLAUTO_VS_T`.

Gives the distribution of tetrahedral and octahedral volumes, averaged over time and space. Volume fluctuations often open and close the path of a diffusing ion.

```math
V_{\mathrm{tet}}=\frac16\big|(\mathbf r_b-\mathbf r_a)\cdot[(\mathbf r_c-\mathbf r_a)\times(\mathbf r_d-\mathbf r_a)]\big|
```

An octahedron is divided into four tetrahedra around the axis joining its two apex atoms. The width of the distribution measures the fluctuation:

```math
\sigma_V^2=\langle V^2\rangle-\langle V\rangle^2
```

### Switch 10: Phonon linewidth and thermal conductivity

```
LAMMPS 1 1 1
0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0
```

**Needs:** velocities, `PPOSCAR`, `SPOSCAR`, `INP_EV` and a phonopy file with eigenvectors and group velocities. `INP_EV` has one value on each line:

```
4            number of q-points in the phonopy file
16           number of atoms in the unit cell
band.yaml    phonopy file
0            0 for band.yaml, 1 for mesh.yaml
300          temperature (K)
1            first q-point
```

The q-points must fit the supercell, for example multiples of 1/3 for a 3×3×3 supercell.

> [!TIP]
> - Keep the broadening on line 9 small, such as `0.05 0`. It also widens the phonon lines, which makes the lifetimes and thermal conductivity too small.
> - All q-points count equally in the average. If you use `mesh.yaml`, make it with `MESH_SYMMETRY = .FALSE.` in phonopy, so that it holds the full mesh.

**Output:** `KAPPA_LIFE` (energy, width and lifetime of each mode), `EVP_####` and `FIT_####` (data and fits), `KAPPA_VS_E` and `KAPPA_VS_L`.

| Value | Method |
| :---: | :--- |
| 1 | Fit each mode as intensity against **energy** |
| 2 | Fit each mode as a decay in **time**. More precise for narrow lines, because it is not limited by the energy step |

Gives the energy and linewidth of every phonon mode, including all anharmonic effects, and its contribution to thermal conductivity.

The velocities are projected onto each mode with eigenvector *e* (Eq. 19):

```math
\xi(\vec q,\nu,t)=\sum_{n=1}^{N}\sum_k\sqrt{m_k}\;\dot{\vec u}\big(\begin{smallmatrix}n\\k\end{smallmatrix};t\big)\cdot e(\vec q,\nu,n,k)\,\exp\!\big[i\vec q\cdot\vec r\big(\begin{smallmatrix}n\\k\end{smallmatrix}\big)\big]
```

**Value 1** uses the mode spectrum (Eq. 18), fitted with a damped oscillator of energy ω₀ and width Γ:

```math
\varphi_\nu(\vec q,E)=\frac{1}{4\pi\tau_0N}\left|\int_0^{\tau_0}\xi(\vec q,\nu,t)\,e^{-iEt/\hbar}\,dt\right|^2
```

**Value 2** uses the autocorrelation in time (Eq. 20):

```math
\varphi_\nu(\vec q,t)=\frac{\langle\xi(\vec q,\nu,t)\,\xi^*(\vec q,\nu,0)\rangle}{\langle\xi(\vec q,\nu,0)\,\xi^*(\vec q,\nu,0)\rangle}\approx e^{-\Gamma t}\cos(\omega_0t)
```

The lifetime of a mode is the decay time of its **energy**. It follows from the full width at half maximum (FWHM) in energy:

```math
\tau=\frac{\hbar}{\mathrm{FWHM}}=\frac{0.658\ \mathrm{meV\,ps}}{\mathrm{FWHM}}
```

In the time-domain fit above, the **amplitude** decays at the rate Γ and the energy at 2Γ, so τ = 1/(2Γ).

The thermal conductivity adds up all modes, with heat capacity *C*, group velocity *v* and lifetime τ:

```math
\kappa_L^{\alpha\beta}=\frac{1}{N_qV}\sum_{\vec q\nu}C_{\vec q\nu}\,v^\alpha_{\vec q\nu}\,v^\beta_{\vec q\nu}\,\tau_{\vec q\nu}
```

### Switch 11: Correlated diffusion (experimental)

```
LAMMPS 0 1 1
0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0
```

> [!CAUTION]
> Experimental feature.

**Needs:** positions and `INP_CORR`, with one value on each line:

```
1        position of the mobile element in the element list
1.0      relaxation time (ps)
2.0      hop length (Å)
5.0      cutoff distance (Å)
```

**Output:** `NUMBER_OF_CORRELATEDIONS`, `JUMPLENGTH`, `DCORR_vs_TIME`, `GRAPH`.

 Method: *Chem. Mater.* **38**, 287 (2026).

Finds groups of ions that hop together, using graph theory. An ion counts as hopping if it moves at least *d*<sub>hop</sub> within the relaxation time τ<sub>r</sub>:

```math
h_i(t)=\mathbf 1\big[\,|\mathbf r_i(t+\tau_r)-\mathbf r_i(t)|\ge d_{\mathrm{hop}}\big]
```

Hopping ions closer than the cutoff are linked, and each connected group is one cluster. With *N<sub>n</sub>* clusters of *n* ions, the fraction of correlated hops is

```math
f_{\mathrm{corr}}=\frac{\sum_{n\ge2}n\,N_n}{\sum_{n\ge1}n\,N_n}
```

A value near 0 means ions hop alone. A value near 1 means they mostly move in groups.

### Switch 12: Snapshot in VASP format

```
LAMMPS 0 1 1
0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0
```

**Needs:** positions.

Writes one or two chosen frames as VASP `POSCAR` files. The program waits for two frame numbers, with `0` for none:

```bash
echo "1 500" | mpirun -np 1 /path/to/MDLAB
```

**Output:** `P00001.vasp`, `P00500.vasp`. Use it to view a structure, or as the starting point of a DFT calculation. The cell comes from the LAMMPS box, including its tilts, and atoms are wrapped back into the cell:

```math
\mathbf h=\begin{pmatrix}l_x&0&0\\xy&l_y&0\\xz&yz&l_z\end{pmatrix},\qquad \mathbf s_i=\mathbf h^{-T}(\mathbf r_i-\mathbf r_{\mathrm{lo}})
```

### Switch 13: Trajectory smoothing (experimental)

```
LAMMPS 0 1 1
0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0
```

> [!CAUTION]
> Experimental feature.

**Needs:** positions and velocities, plus `INP_DIFFUSIVE`, one line with the mobile elements, such as `Na`.

Removes fast vibrations so that slow hops and rotations are easier to see. Combine it with another switch, such as the MSD, which then uses the smoothed trajectory.

- **Mobile elements** are smoothed with a rolling average over 200 frames.
- **All other atoms** keep only motion below 2 meV.

The rolling average is

```math
\bar{\mathbf r}_i(t)=\frac{1}{2w+1}\sum_{k=-w}^{w}\mathbf r_i(t+k\,\Delta t)
```

This suppresses motion faster than about 1/[(2w+1)Δt]. Do not use a smoothed trajectory for phonons or S(Q,E), because the vibrations have been removed.

### Switch 14: Jump analysis (experimental)

```
LAMMPS 0 1 1
0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0
```

> [!CAUTION]
> Experimental feature.

**Needs:** positions, `INP_JUMP` and `CENTRE`. `INP_JUMP` needs two lines, and more optional settings can follow:

```
2.0 162 Na     site cutoff (Å), number of reference sites, mobile element
1.0            residence time (ps)
```

`CENTRE` lists the reference sites, one on each line, in fractional coordinates of the simulation cell.

**Output:** `Li-Cummulative-Hops-Sum-Li`, `Li-Simultaneous-Jump-Statistics`, `Li-Waiting-Time-Histogram` and others. The names start with `Li` for every mobile element.

Counts jumps between reference sites. Each ion is assigned to its nearest site within the cutoff. A change of site counts as a jump only if the ion stays at the new site for at least τ<sub>r</sub>, which removes back-and-forth rattling.

The output gives the total number of jumps with time and the number of jumps in the same time window. From the jump rate Γ and jump length ℓ:

```math
D_J=\frac{\Gamma\,\ell^2}{6},\qquad f=\frac{D_{\mathrm{MSD}}}{D_J}
```

If *f* is near 1, jumps are independent. A value below 1 means many jumps are reversed.

### Switch 15: Atomic displacement tensor

```
LAMMPS 0 1 1
0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0
```

**Needs:** positions.

Gives the anisotropic displacement parameters (ADPs), the size and shape of each atom's thermal motion. Compare them directly with values refined from diffraction data.

```math
\mathbf u_i(t)=\mathbf r_i(t)-\langle\mathbf r_i\rangle_t-[\mathbf R_{\mathrm{cm}}(t)-\langle\mathbf R_{\mathrm{cm}}\rangle]
```

```math
U_i^{kl}=\langle u_i^k\,u_i^l\rangle_t,\qquad U_{\mathrm{iso}}=\tfrac13\mathrm{Tr}\,\mathbf U,\qquad B=8\pi^2U_{\mathrm{iso}}
```

The term in brackets removes any drift of the whole system. The tensor can also be given in the crystal axes used by refinement programs. **Output:** `ADP_MATRIX`, one tensor (Å²) for each element.

ADPs are meaningful only for atoms that stay at their sites, not for diffusing ions.

### Switch 16: 3D pair distribution function

```
LAMMPS 0 1 1
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0
```

**Needs:** positions. **Settings:** line 15. `401 0.1` means 401 grid points along each axis and a bin size of 0.1 Å.

Extends the pair distribution function to three dimensions. It keeps the direction between atoms as well as the distance, so it shows directional local order that a normal g(r) averages away.

```math
g_{\alpha\beta}(\mathbf r)=\frac{V}{N_\alpha N_\beta\,\Delta^3}\Big\langle\sum_{i\in\alpha}\sum_{j\in\beta}\mathbf 1\big[\mathbf r_{ij}(t)\in\mathrm{voxel}(\mathbf r)\big]\Big\rangle_t
```

**Output:** `GR3D_X-Y.txt` for each pair and `GR3D_TOTAL.txt`.

It is related to single-crystal diffuse scattering by a Fourier transform:

```math
\Delta\mathrm{PDF}(\mathbf r)=\mathcal F^{-1}[I_{\mathrm{diff}}(\mathbf Q)]
```

### Switch 17: Diffuse scattering

```
LAMMPS 0 1 1
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0
```

| Value | Calculation | Output |
| :---: | :--- | :--- |
| 1 | Diffuse scattering | `Neutron_Pairs.txt`, `X_Ray_Pairs.txt`, `Unweighted_Pairs.txt` |
| 2 | S(Q,E) at every point of the plane | `SQE_TOTAL_grid.dat`, `SQE_grid_energy_axis.dat` and others |

**Needs:** positions, `PPOSCAR`, `SPOSCAR` and `HKLPLANE`:

```
1 1 0  0 0 1  0 0 0      first direction, second direction, offset
-3 3 0.3333333333        minimum, maximum, step along the first direction
-4 4 0.3333333333        minimum, maximum, step along the second direction
```

The step must fit the supercell: 1/3 for a 3×3×3 supercell.

Calculates scattering between the Bragg peaks in a plane of reciprocal space, with neutron and X-ray weights, in total and for each pair of elements. It reveals short-range order and correlated motion. Diffuse scattering is the total minus the Bragg part:

```math
I_{\mathrm{diff}}(\mathbf Q)=\langle|F(\mathbf Q,t)|^2\rangle_t-|\langle F(\mathbf Q,t)\rangle_t|^2
```

```math
I_{\alpha\beta}(\mathbf Q)=\mathrm{Re}\,\big\langle\delta F_\alpha^*(\mathbf Q,t)\,\delta F_\beta(\mathbf Q,t)\big\rangle_t,\qquad\sum_{\alpha\beta}I_{\alpha\beta}=I_{\mathrm{diff}}
```

### Switch 18: Triplet area

```
LAMMPS 0 1 1
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1
```

**Needs:** positions and `INP_TRIPLETS`. The first line is the number of triplets, followed by three atom numbers on each line. **Output:** `TRIPLET_AREA`.

Calculates the distribution of the area of the triangle formed by three atoms. In ionic conductors, this triangle is often the bottleneck that an ion passes through, so a larger or more strongly fluctuating area makes hopping easier.

---

## Citation

M. K. Gupta, *Computer Physics Communications* **320**, 109982 (2026). [doi:10.1016/j.cpc.2025.109982](https://doi.org/10.1016/j.cpc.2025.109982)

Questions: [mayankaditya@gmail.com](mailto:mayankaditya@gmail.com)
