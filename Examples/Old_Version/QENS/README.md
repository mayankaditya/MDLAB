# QENS

Powder-averaged coherent and incoherent quasi-elastic spectra from a 432-atom Na<sub>3</sub>PS<sub>4</sub> trajectory with 1000 frames. This run takes about half a minute on two CPU cores.

**Switch on line 2 of `INP_MDLAB`:** `0 0 0 0 1 0 0 0 0 0`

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

## Output

| File | Content |
| :--- | :--- |
| `CSQWTOT##` | Coherent spectrum for each element pair, then the total |
| `ISQWTOT##` | Incoherent spectrum for each element, then the total |

The `reference` folder holds the expected spectra for 1.0–1.2 Å⁻¹.

Each number covers a \|Q\| range of 0.2 Å⁻¹, starting from 0.2 Å⁻¹. This 20 ps trajectory gives an energy step of 0.2 meV. Use a much longer trajectory to resolve real quasi-elastic broadening.

Details: [user manual, section 5.5](../../../docs/USER_MANUAL.md#55-sqe-qens-and-sed).
