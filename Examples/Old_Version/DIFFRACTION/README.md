# Diffraction

Powder diffraction pattern from a 432-atom Na<sub>3</sub>PS<sub>4</sub> trajectory with 1000 frames. H, K and L on line 8 refer to the 3×3×3 simulation cell.

**Switch on line 2 of `INP_MDLAB`:** `0 0 1 0 0 0 0 0 0 0`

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
| `POWDER_DIFFRACTION.DAT` | \|Q\| (Å⁻¹), intensity |
| `DIFFRACTION.DAT` | \|Q\|, H, K, L and intensity of each reflection |

The `reference` folder holds the expected result.

Details: [user manual, section 5.3](../../../docs/USER_MANUAL.md#53-diffraction).
