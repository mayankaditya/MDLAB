# Simulation files for LLTO

Files to run molecular dynamics of Li<sub>0.29</sub>La<sub>0.57</sub>TiO<sub>3</sub> in LAMMPS, from [this paper](https://www.nature.com/articles/s43246-026-01164-3).

| File | Purpose |
| :--- | :--- |
| `input` | LAMMPS input at 200 K. Writes position and velocity files in the format MDLAB reads |
| `POSCAR.lmp` | Starting structure |
| `frozen_model.pb` | DeepMD neural-network potential |
| `input.json` | DeepMD training input |

This folder is for running simulations, so it has no `INP_MDLAB`. Use `input` as a template for your own LAMMPS runs.
