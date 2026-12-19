# Bond angles

S–P–S and S–Na–S angles. Na<sub>3</sub>PS<sub>4</sub>, 432 atoms, 1000 frames.

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |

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
| `BONDANGLE.DAT` | Angle (degrees), S–P–S, S–Na–S |
| `AVG_ANGLE.DAT` | Average angle for each triplet |

The S–P–S peak is at 109°, as expected for a PS<sub>4</sub> tetrahedron.

The `reference` folder holds the expected result.

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#switch-2-bond-angle-distribution).
