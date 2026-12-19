# Phonon linewidths

Energy, linewidth and lifetime of each phonon mode at two Q points, (1/3 1/3 0) and Γ, for LiAlSiO<sub>4</sub>. The velocity trajectory is too large to include, so a run needs your own.

**Switch on line 2 of `INP_MDLAB`:** `0 0 0 0 0 0 0 0 0 1`

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `INP_EV` | Fit settings, explained in the user manual |
| `band.yaml` | Phonopy output with eigenvectors |
| `PPOSCAR, SPOSCAR` | Unit cell and 20×20×10 supercell |

## Run

With your own trajectory:

```bash
/path/to/MDLAB
```

## Output

| File | Content |
| :--- | :--- |
| `KAPPA_LIFE` | Energy, FWHM, lifetime and related values of each mode |
| `KAPPA_VS_E, KAPPA_VS_L` | Cumulative thermal conductivity |
| `EVP_####, FIT_####` | Mode-resolved spectra and their fits |

The files in this folder are the results of the full calculation.

> [!WARNING]
> This program version gives lifetimes and thermal conductivities that are **twice too large**. It uses the decay time of the vibration amplitude instead of its energy. Divide `TAU`, `LAMBDA` and all `KAPPA` values by 2. Energies and linewidths are correct. The December 2026 version is corrected. This also applies to the results in this folder.

Details: [user manual, section 5.10](../../../../docs/USER_MANUAL.md#510-phonon-linewidths).
