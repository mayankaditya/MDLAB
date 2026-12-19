# Pair distribution function

Pair distribution function of every element pair from a 432-atom Na<sub>3</sub>PS<sub>4</sub> trajectory with 1000 frames.

**Switch on line 2 of `INP_MDLAB`:** `0 0 0 1 0 0 0 0 0 0`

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
| `PDF.DAT` | r (Å), Na–Na, Na–P, Na–S, P–P, P–S, S–S, total |

The `reference` folder holds the expected result.

Details: [user manual, section 5.4](../../../docs/USER_MANUAL.md#54-pair-distribution).
