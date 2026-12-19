# Transverse and longitudinal S(Q,E) on a grid

Transverse and longitudinal projections of S(Q,E) on a grid of Q points from a 432-atom Na<sub>3</sub>PS<sub>4</sub> trajectory with 1000 frames.

**Switch on line 2 of `INP_MDLAB`:** `0 0 0 0 6 1 0 0 0 0`

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `KGRID` | Largest index along each axis |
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
| `ACOUSTIC####` | Energy (meV), transverse, longitudinal. One file for each Q point |
| `KVALUES` | The Q points in file order, in units of the simulation cell |

`2 2 2` in `KGRID` runs each index from 0 to 2, giving 27 Q points.

Keep switch 6 (MSD) on together with switch 5. Without it, the run stops with an error or writes only zeros.

Details: [user manual, section 5.5](../../../docs/USER_MANUAL.md#55-sqe-qens-and-sed).
