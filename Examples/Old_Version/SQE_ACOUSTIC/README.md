# Transverse and longitudinal S(Q,E) along a path

Transverse and longitudinal projections of S(Q,E) along (2 0 0) to (3 0 0) from a 432-atom Na<sub>3</sub>PS<sub>4</sub> trajectory with 1000 frames.

**Switch on line 2 of `INP_MDLAB`:** `0 0 0 0 5 1 0 0 0 0`

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `KLISTMAN` | Q path |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |
| `PPOSCAR, SPOSCAR` | Unit cell and 3×3×3 supercell |
| `plot.py` | Plots the result |

## Run

```bash
export OMP_NUM_THREADS=4
export OMP_STACKSIZE=1G
ulimit -s unlimited
/path/to/MDLAB
python plot.py
```

## Output

| File | Content |
| :--- | :--- |
| `ACOUSTIC` | Energy (meV), transverse, longitudinal. One block for each Q point |

The `reference` folder holds the expected result.

Keep switch 6 (MSD) on together with switch 5. Without it, the run stops with an error or writes only zeros.

Details: [user manual, section 5.5](../../../docs/USER_MANUAL.md#55-sqe-qens-and-sed).
