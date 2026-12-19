# Bond angles

S–P–S and S–Na–S bond-angle distributions from the first 100 frames of a 432-atom Na<sub>3</sub>PS<sub>4</sub> trajectory. Line 7 of `INP_MDLAB` sets the bond lengths and angles.

**Switch on line 2 of `INP_MDLAB`:** `0 1 0 0 0 0 0 0 0 0`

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
| `BONDANGLE.DAT` | Angle (degrees), S–P–S, S–Na–S |
| `AVG_ANGLE.DAT` | Average angle for each atom triplet |

> [!WARNING]
> Some builds of MDLAB write `*****` or very large numbers in `BONDANGLE.DAT`. Do not use those values. Please [contact the author](mailto:mayankaditya@gmail.com) for an updated build. A correct reference result is in [`test/example02`](../../../test/example02).

Details: [user manual, section 5.2](../../../docs/USER_MANUAL.md#52-bond-angles).
