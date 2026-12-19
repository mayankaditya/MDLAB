# Atomic probability map

Probability density of Sn and Te folded into the primitive cell, from a 64,000-atom SnTe simulation. The included trajectory has only the first frame, to show the format.

**Switch on line 2 of `INP_MDLAB`:** `0 0 0 0 0 0 0 1 0 0`

## Files

| File | Purpose |
| :--- | :--- |
| `INP_MDLAB` | Input file |
| `REF.vasp` | Primitive cell in POSCAR format |
| `trajectory.lammpstrj` | First frame only |

## Run

Lines 11–13 of `INP_MDLAB` give the supercell matrix relative to `REF.vasp`. With the full trajectory:

```bash
/path/to/MDLAB
```

Open the results in [VESTA](https://jp-minerals.org/vesta/en/).

## Output

| File | Content |
| :--- | :--- |
| `PROB_Sn.vasp, PROB_Te.vasp` | Probability density of each element |
| `PROBTOTAL.vasp` | Probability density of all atoms |

The files in this folder are the results of the full calculation.

Details: [user manual, section 5.8](../../../docs/USER_MANUAL.md#58-probability-maps).
