# Van Hove functions

Na<sub>3</sub>PS<sub>4</sub>, 432 atoms, 1000 frames.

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
| `VANHOVE_SELF_X` | r (Å), then one column for each time |
| `VANHOVE_PAIR_X-Y` | The same, for each pair |

Set switch 7 to `2` for the full distance–time maps, `VANHOVE_GRID_*.dat`. This takes much longer.

The `reference` folder holds the expected result.

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#switch-7-van-hove-functions).
