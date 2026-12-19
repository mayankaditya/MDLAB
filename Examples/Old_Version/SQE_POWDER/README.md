# Powder-averaged S(Q,E)

Powder-averaged S(Q,E) from the first 128 frames of a 432-atom Na<sub>3</sub>PS<sub>4</sub> trajectory.

**Switch on line 2 of `INP_MDLAB`:** `0 0 0 0 4 0 0 0 0 0`

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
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

This calculation is long, because each \|Q\| range contains many Q points. Use as many CPU cores as you can. `SQEMAP` grows as each range finishes, so you can plot it while MDLAB is still running.

## Output

| File | Content |
| :--- | :--- |
| `SQEMAP` | Energy (meV), total, coherent, incoherent. One block for each \|Q\| range of 0.2 Å⁻¹ |

Details: [user manual, section 5.5](../../../docs/USER_MANUAL.md#55-sqe-qens-and-sed).
