# Mean squared displacement

Mean squared displacement from a 64,000-atom SnTe simulation. The included trajectory is shortened. `INP_MDLAB` has the settings of the full 8192-frame calculation, which needs several GB of memory.

**Switch on line 2 of `INP_MDLAB`:** `0 0 0 0 0 1 0 0 0 0`

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj` | First 10 frames, 0.01 ps apart |
| `MSD, MSDXYZ` | Results of the full calculation |

## Run

To try it with the included frames, change line 6 of `INP_MDLAB` to `1 10 0.01 5 1`, and run in a **copy** of this folder so that the full results are not overwritten:

```bash
/path/to/MDLAB
```

## Output

| File | Content |
| :--- | :--- |
| `MSD` | Time (ps), Sn, Te (Å²) |
| `MSDXYZ` | The same, resolved along x, y and z |

Details: [user manual, section 5.6](../../../docs/USER_MANUAL.md#56-mean-squared-displacement).
