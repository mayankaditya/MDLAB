# Phonon spectral energy density

Na<sub>3</sub>PS<sub>4</sub>, 432 atoms, 1000 frames.

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |
| `PPOSCAR, SPOSCAR` | Unit cell and 3×3×3 supercell |
| `KLISTMAN` | Q path, in units of the `PPOSCAR` reciprocal lattice |

## Run

```bash
export OMP_NUM_THREADS=4
export OMP_STACKSIZE=512M
ulimit -s unlimited
mpirun -np 1 /path/to/TMDLAB
```

## Output

| File | Content |
| :--- | :--- |
| `SEDTOTAL` | Energy (meV), Na, P, S, total. One block for each Q point |

The `reference` folder holds the expected result.

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#value-3-phonon-spectral-energy-density).
