# Van Hove functions

Self and distinct Van Hove functions from a 432-atom Na<sub>3</sub>PS<sub>4</sub> trajectory with 1000 frames. Set switch 7 to `1` for the self part, `2` for the distinct part or `3` for both.

**Switch on line 2 of `INP_MDLAB`:** `0 0 0 0 0 0 3 0 0 0`

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |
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
| `VANHOVE_SELF_X` | r (Å), then one column for each time |
| `VANHOVE_PAIR_X-Y` | The same, for each element pair |

The `reference` folder holds the expected distinct part for Na–Na.

> [!WARNING]
> The self part is unreliable in this program version and can change from run to run. Use only the distinct part.

Details: [user manual, section 5.7](../../../docs/USER_MANUAL.md#57-van-hove-functions).
