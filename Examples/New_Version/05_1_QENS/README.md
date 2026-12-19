# QENS

Na<sub>3</sub>PS<sub>4</sub>, 432 atoms, 1000 frames. Takes about a minute.

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `trajectory.lammpstrj, velocity.lammpstrj` | Links to the trajectory in `test/example01` |
| `PPOSCAR, SPOSCAR` | Unit cell and 3×3×3 supercell |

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
| `ISQWTOT##` | Energy (meV), incoherent spectrum of Na, P, S, total |
| `CSQWTOT##` | Energy (meV), coherent spectrum of each pair, total |
| `IFQT##, CFQT##` | Intermediate scattering functions against time (ps) |
| `KKLIST##` | Q points used in each range |

File `01` covers 0.2–0.4 Å⁻¹, `02` covers 0.4–0.6 Å⁻¹, and so on. To restart from the beginning, delete `IQQQ`.

The `reference` folder holds the expected result.

Method: [feature guide](../../../docs/FEATURE_GUIDE.md#value-1-powder-qens).
