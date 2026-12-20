# MDLAB: molecular dynamics post-processing for neutron scattering, thermal and transport properties

<p align="center">
  <img src="docs/images/banner.png" alt="MDLAB: from molecular dynamics trajectories to neutron and X-ray observables" width="100%">
</p>

<p align="center">
  <a href="https://doi.org/10.1016/j.cpc.2025.109982"><img src="https://img.shields.io/badge/Paper-Comput.%20Phys.%20Commun.%20320%2C%20109982-2a1a5e" alt="Paper"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-GPLv3-0f9d76" alt="License: GPLv3"></a>
  <img src="https://img.shields.io/badge/Platform-Linux%20x86--64-475569" alt="Platform: Linux x86-64">
  <img src="https://img.shields.io/badge/Language-Fortran-734f96" alt="Language: Fortran">
</p>

<p align="center">
  <a href="https://mayankaditya.github.io/MDLAB/"><b>Website</b></a> &nbsp;·&nbsp;
  <a href="docs/USER_MANUAL.md"><b>User manual</b></a> &nbsp;·&nbsp;
  <a href="docs/FEATURE_GUIDE.md"><b>Feature guide</b></a> &nbsp;·&nbsp;
  <a href="#quick-start"><b>Quick start</b></a> &nbsp;·&nbsp;
  <a href="#examples"><b>Examples</b></a> &nbsp;·&nbsp;
  <a href="https://docs.google.com/forms/d/e/1FAIpQLSdQ9PEDaxh9RVDJntfDnVJAgQlXTHk-4S4v3yLeuI0wZV8YVg/viewform?usp=dialog"><b>Download</b></a> &nbsp;·&nbsp;
  <a href="#citation"><b>Cite</b></a>
</p>

**MDLAB** (Molecular Dynamics Post-Processing Suite) computes what a neutron or X-ray scattering experiment measures, directly from a molecular dynamics (MD) trajectory: the dynamic structure factor S(Q,E) for inelastic neutron scattering (INS), quasielastic neutron scattering (QENS) spectra, the neutron-weighted phonon density of states and diffraction patterns. From the same run it also calculates thermal transport (phonon linewidths, lifetimes and lattice thermal conductivity), ion transport (mean squared displacement, diffusion coefficients and Van Hove functions) and structure.

It is written in Fortran and reads trajectories from LAMMPS, VASP, GPUMD and DL-POLY.

<p align="center">
  <img src="docs/images/workflow.png" alt="Workflow: a trajectory from LAMMPS, VASP, DL-POLY or GPUMD is read by MDLAB, which writes scattering, transport, lattice dynamics and structure results as text files" width="100%">
</p>

## What you can calculate

| Neutron and X-ray scattering | Lattice dynamics and thermal transport |
| :--- | :--- |
| Single-crystal and powder-averaged S(Q,E) | Phonon density of states, partial and neutron-weighted |
| Coherent and incoherent contributions | Spectral energy density (SED) |
| Atom-resolved QENS spectra | Phonon linewidths and lifetimes |
| Diffraction and diffuse scattering | Lattice thermal conductivity from phonon lifetimes |
| | Acoustic dispersion in crystals, glasses and liquids |

| Diffusion and transport | Structure |
| :--- | :--- |
| Mean squared displacement | Pair distribution functions, neutron- and X-ray-weighted |
| Velocity auto-correlation function | Bond-angle distributions |
| Diffusion coefficients | Atomic probability density maps |
| Van Hove functions, self and distinct | Anisotropic displacement patterns |

The new version adds diffuse scattering maps, 3D pair distribution functions, atomic displacement tensors and time-domain linewidths, and experimental tools for correlated diffusion and jump analysis. The [feature guide](docs/FEATURE_GUIDE.md) explains all 18 features with equations and input formats.

## Results from the included examples

![Six results: S(Q,E) of SnTe, spectral energy density of LiAlSiO4, and the density of states, mean squared displacement, pair distribution and diffraction pattern of Na3PS4](docs/images/gallery.png)

## Quick start

This calculates the phonon density of states of Na<sub>3</sub>PS<sub>4</sub> from a trajectory included in this repository. It takes a few seconds.

> [!NOTE]
> These steps are for the earlier program, with ten switches. For the new version, start with [`Examples/01_DOS`](Examples/01_DOS).

**1. Get MDLAB.** Fill in the [download form](https://docs.google.com/forms/d/e/1FAIpQLSdQ9PEDaxh9RVDJntfDnVJAgQlXTHk-4S4v3yLeuI0wZV8YVg/viewform?usp=dialog), then make the program executable:

```bash
chmod +x /path/to/MDLAB
```

**2. Install the Intel libraries.** No administrator rights are needed:

```bash
python3 -m venv mdlab-env
source mdlab-env/bin/activate
pip install "mkl==2024.2.2" "intel-fortran-rt==2024.2.1"
export LD_LIBRARY_PATH=$VIRTUAL_ENV/lib:$LD_LIBRARY_PATH
```

If your cluster provides Intel oneAPI, you can load that instead. See [Installation](docs/USER_MANUAL.md#1-installation).

**3. Run the example:**

```bash
cd test/example01
export OMP_NUM_THREADS=4
ulimit -s unlimited
/path/to/MDLAB
```

When MDLAB prints `NDOS in meV`, type the maximum energy, `100`, and press Enter.

**4. Plot the result:**

```bash
pip install numpy scipy matplotlib
python nwdos.py
```

Your plot should match the density of states shown above. To use your own data, go to the [user manual](docs/USER_MANUAL.md).

## Supported MD codes

File layouts are shown in the [trajectory format guide](docs/FEATURE_GUIDE.md#2-trajectory-formats).

| MD code | Trajectory file | First word in `INP_MDLAB` |
| :--- | :--- | :--- |
| LAMMPS | `trajectory.lammpstrj`, `velocity.lammpstrj` | `LAMMPS` |
| VASP | `XDATCAR` | `VASP` |
| DL-POLY | `HISTORY` | `DLPOLY` |
| GPUMD | `movie.xyz` (new version: `dump.xyz`) | `GPUMD` |

## Examples

| Scattering | Phonons | Diffusion and structure |
| :--- | :--- | :--- |
| [QENS](Examples/05_1_QENS) | [Density of states](Examples/01_DOS) | [Mean squared displacement](Examples/06_MSD) |
| [Single-crystal S(Q,E)](Examples/05_2_SQE) | [Spectral energy density](Examples/05_3_SED) | [Van Hove functions](Examples/07_Van_Hove) |
| [Powder S(Q,E)](Examples/05_4_SQE_Powder) | [TA/LA modes](Examples/05_5_TA_LA) | [Probability density](Examples/08_Probability) |
| [S(Q,E) on a plane](Examples/17_2_SQE_Plane) | [Linewidths, energy domain](Examples/10_1_Linewidth) | [Pair distribution](Examples/04_PDF), [in 3D](Examples/16_3D_PDF) |
| [Diffraction](Examples/03_Diffraction) | [Linewidths, time domain](Examples/10_2_Linewidth) | [Bond angles](Examples/02_Bond_Angle) |
| [Diffuse scattering](Examples/17_1_Diffuse) | [Atomic displacement tensor](Examples/15_ADP) | [Polyhedral volumes](Examples/09_3_Polyhedra_Auto) |

These examples are for the **new version** (December 2026). The [examples overview](Examples) lists all of them. Inputs for the earlier program are in [`Examples/Old_Version`](Examples/Old_Version).

Also included are LAMMPS files and neural-network potentials for [Li<sub>0.29</sub>La<sub>0.57</sub>TiO<sub>3</sub>](Examples/LLTO) ([paper](https://www.nature.com/articles/s43246-026-01164-3)) and [Na antiperovskites](Examples/APs).

## Citation

If MDLAB helps your research, please cite:

> M. K. Gupta, *A molecular dynamics postprocessing tool for analyzing the structure and dynamics of materials*, Computer Physics Communications **320**, 109982 (2026). [doi:10.1016/j.cpc.2025.109982](https://doi.org/10.1016/j.cpc.2025.109982)

<details>
<summary>BibTeX</summary>

```bibtex
@article{Gupta2026MDLAB,
  author  = {Gupta, M. K.},
  title   = {A molecular dynamics postprocessing tool for analyzing the structure and dynamics of materials},
  journal = {Computer Physics Communications},
  volume  = {320},
  pages   = {109982},
  year    = {2026},
  doi     = {10.1016/j.cpc.2025.109982}
}
```

</details>

## Support

For questions, problems or collaboration, write to [mayankaditya@gmail.com](mailto:mayankaditya@gmail.com). If something fails, check [Troubleshooting](docs/USER_MANUAL.md#7-troubleshooting) first, and include your `INP_MDLAB` and the screen output in your message.

## License

GNU General Public License v3. See [LICENSE](LICENSE).
