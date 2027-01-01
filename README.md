# The work cost of an unknown hot spot

If a battery must gain a specified amount of energy in one attempt, how much does it matter whether the engine knows which spins are warmer?

**Hiding one warm block among M spin banks adds log M to the dimensionless free energy needed for reliable battery charging at leading order. A single energy-conserving permutation attains the full crossover.**

| Regime | Result |
| --- | --- |
| Location known | The transition in standardized excess excitation occurs at √(2βΔ). |
| Location hidden | It moves to √(2βΔ + 2 ln M). |
| Either threshold plus x | The optimal charge probability tends to the standard normal CDF at x. |

The engine is isolated. Spins have unit gap, the battery starts in its ground state and β is fixed and positive. There are n spins per block, ln M = o(n^(1/3)), and βΔ/ln M tends to a positive finite constant. A fixed charge probability in the crossover is a single-attempt success criterion.

## Reading routes

- [Scientific account](science/README.md) · [What an isolated engine can do](science/shells.md) · [Finding the charge threshold](science/crossover.md)
- [Thirty milestones](learning/README.md) · [Background and worked example](learning/bridge.md)
- [Related work](references/README.md) · [Structured bibliography](references/works.json)
- [Verification](verification/README.md) · [Reader guide](llms.txt)

## Reproduce the finite checks

Run `python3 verification/check.py` from the repository root. Python 3.10 or newer and its standard library are sufficient. Exact enumeration checks shell capacities, likelihood ordering and symmetric tie allocation on four spins.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
