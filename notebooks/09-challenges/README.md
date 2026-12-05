<sub>[quantum-lab](../../README.md) / notebooks / 09-challenges</sub>

# 09 · Coding challenges

> Short, self-checking problems in the style of the PennyLane coding challenges.

Eight compact problems, each with a task, a solution and an automatic check: swap and Hadamard tests, one-CNOT state preparation, the quantum Zeno effect, the GHZ game, variational compilation, the optimal 1→2 cloner and the Elitzur–Vaidman bomb tester. Problem statements are my own.

| | |
|:--|:--|
| **Concepts** | swap test · Hadamard test · Zeno effect · non-local games · variational compilation · optimal cloning · interaction-free measurement |
| **Prerequisites** | [01 · Foundations](../01-foundations/README.md). |

## Notebooks

| # | Notebook | What it does | Key result | Open in |
|:-:|:--|:--|:--|:-:|
| **01** | [**Part 1**](01_challenges_part1.ipynb)<br/><sub>PennyLane</sub> | Swap test, Hadamard test, one-CNOT state preparation, quantum Zeno effect. | swap test, Hadamard test, 1-CNOT state prep, quantum Zeno | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/09-challenges/01_challenges_part1.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/09-challenges/01_challenges_part1.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **02** | [**Part 2**](02_challenges_part2.ipynb)<br/><sub>PennyLane</sub> | GHZ game, variational compilation, optimal cloner (fidelity 5/6), bomb tester. | GHZ game, variational compilation, optimal cloner (5/6), bomb tester | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/09-challenges/02_challenges_part2.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/09-challenges/02_challenges_part2.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

## Selected figures

<table>
  <tr>
    <td width="50%" valign="top"><img src="../../figures/09_quantum_zeno.png" alt="Quantum Zeno effect: frequent measurement freezes evolution."/><br/><sub><b>Figure 1.</b> Quantum Zeno effect: frequent measurement freezes evolution.</sub></td>
    <td width="50%" valign="top"><img src="../../figures/09_ghz_game.png" alt="The GHZ game won with certainty."/><br/><sub><b>Figure 2.</b> The GHZ game won with certainty.</sub></td>
  </tr>
</table>

## Running this module

```bash
python scripts/run_all_notebooks.py --module 09-challenges
```

Notebooks execute top to bottom with fixed seeds and write their figures to [`figures/`](../../figures). Each ends with a **Results** cell that quotes the executed output.

## Further reading

1. H. Buhrman, R. Cleve, J. Watrous and R. de Wolf, *Quantum fingerprinting*, Phys. Rev. Lett. **87**, 167902 (2001).
2. B. Misra and E. C. G. Sudarshan, *The Zeno's paradox in quantum theory*, J. Math. Phys. **18**, 756 (1977).
3. N. D. Mermin, *Quantum mysteries revisited*, Am. J. Phys. **58**, 731 (1990).
4. V. Bužek and M. Hillery, *Quantum copying: beyond the no-cloning theorem*, Phys. Rev. A **54**, 1844 (1996).
5. A. C. Elitzur and L. Vaidman, *Quantum mechanical interaction-free measurements*, Found. Phys. **23**, 987 (1993).

---

<sub>[← 08 · Q# and cross-SDK work](../08-qsharp/README.md) · [10 · Projects →](../10-projects/README.md)</sub>
