# Powder S(|Q|,E)

Na<sub>3</sub>PS<sub>4</sub>, first 64 frames. Takes a few minutes.

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |
| `PPOSCAR, SPOSCAR` | Unit cell and 3×3×3 supercell |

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
| `SQEMAP` | Total. One row for each \|Q\| range, one column for each energy |
| `SQEMAP_COH, SQEMAP_INC` | Coherent and incoherent parts |

Row 1 covers 0.0–0.1 Å⁻¹, row 2 covers 0.1–0.2 Å⁻¹, and so on. Column *n* is the energy (*n* − 1) × 4.136 / (64 × 0.02) meV. The first rows are zero, because this small cell has no Q points there. To restart from the beginning, delete `IQQQ`.

The `reference` folder holds the expected result.

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#value-4-powder-sqe).
