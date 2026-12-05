<sub>[quantum-lab](../../README.md) / notebooks / 11-applications</sub>

# 11 · Applications

> Cryptography, finance and medical data, each with an honest classical comparison.

Four application studies: BB84 quantum key distribution with eavesdropping and secret-key rates, portfolio selection with QAOA and CVaR-QAOA, European option pricing with amplitude estimation, and breast-cancer diagnosis with quantum kernel and variational classifiers next to classical baselines.

| | |
|:--|:--|
| **Concepts** | QBER · privacy amplification · Shor–Preskill bound · Markowitz model · CVaR objective · Black–Scholes · amplitude estimation · kernel bandwidth |
| **Prerequisites** | Modules [02](../02-algorithms/README.md), [03](../03-variational/README.md) and [04](../04-qml/README.md). |

## Notebooks

| # | Notebook | What it does | Key result | Open in |
|:-:|:--|:--|:--|:-:|
| **01** | [**BB84 quantum key distribution**](01_bb84_quantum_key_distribution.ipynb)<br/><sub>Qiskit + NumPy</sub> | Intercept–resend attacks, QBER, and the secret-key rate under channel noise. | intercept–resend QBER 0.254 (theory 0.25); key rate follows 1 − 2h(Q), zero beyond Q = 0.110 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/11-applications/01_bb84_quantum_key_distribution.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/11-applications/01_bb84_quantum_key_distribution.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **02** | [**Portfolio optimisation with CVaR-QAOA**](02_portfolio_optimization_cvar_qaoa.ipynb)<br/><sub>Qiskit (validated) + NumPy</sub> | Budget-constrained mean–variance selection; expectation vs. CVaR objectives. | 8 assets, budget 4: P(optimum) 0.041 with CVaR p = 3 vs. 0.020 expectation vs. 1/256 uniform | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/11-applications/02_portfolio_optimization_cvar_qaoa.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/11-applications/02_portfolio_optimization_cvar_qaoa.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **03** | [**Option pricing with amplitude estimation**](03_option_pricing_amplitude_estimation.ipynb)<br/><sub>Qiskit</sub> | Log-normal loading, payoff rotation, and MLAE versus Monte Carlo pricing. | MLAE error ∝ N^−0.92 vs. Monte Carlo N^−0.48; European call 0.10911 (grid 0.10909) | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/11-applications/03_option_pricing_amplitude_estimation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/11-applications/03_option_pricing_amplitude_estimation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **04** | [**Breast-cancer classification: quantum vs. classical**](04_breast_cancer_quantum_classifiers.ipynb)<br/><sub>PennyLane + scikit-learn</sub> | Quantum kernels and a VQC versus logistic regression and RBF-SVM (5-fold CV). | classical 0.96 accuracy; quantum kernel 0.76 → 0.94 after bandwidth tuning; VQC 0.90 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/11-applications/04_breast_cancer_quantum_classifiers.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/11-applications/04_breast_cancer_quantum_classifiers.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

## Selected figures

<table>
  <tr>
    <td width="50%" valign="top"><img src="../../figures/11_bb84_key_rate.png" alt="Secret fraction follows the Shor–Preskill bound."/><br/><sub><b>Figure 1.</b> Secret fraction follows the Shor–Preskill bound.</sub></td>
    <td width="50%" valign="top"><img src="../../figures/11_breast_cancer_models.png" alt="Quantum and classical classifiers under 5-fold cross-validation."/><br/><sub><b>Figure 2.</b> Quantum and classical classifiers under 5-fold cross-validation.</sub></td>
  </tr>
</table>

## Running this module

```bash
python scripts/run_all_notebooks.py --module 11-applications
```

Notebooks execute top to bottom with fixed seeds and write their figures to [`figures/`](../../figures). Each ends with a **Results** cell that quotes the executed output.

## Further reading

1. C. H. Bennett and G. Brassard, *Quantum cryptography: public key distribution and coin tossing*, reprinted in Theor. Comput. Sci. **560**, 7 (2014). [doi:10.1016/j.tcs.2014.05.025](https://doi.org/10.1016/j.tcs.2014.05.025)
2. P. W. Shor and J. Preskill, *Simple proof of security of the BB84 quantum key distribution protocol*, Phys. Rev. Lett. **85**, 441 (2000). [doi:10.1103/PhysRevLett.85.441](https://doi.org/10.1103/PhysRevLett.85.441)
3. P. Kl. Barkoutsos et al., *Improving variational quantum optimization using CVaR*, Quantum **4**, 256 (2020). [doi:10.22331/q-2020-04-20-256](https://doi.org/10.22331/q-2020-04-20-256)
4. N. Stamatopoulos et al., *Option pricing using quantum computers*, Quantum **4**, 291 (2020). [doi:10.22331/q-2020-07-06-291](https://doi.org/10.22331/q-2020-07-06-291)
5. V. Havlíček et al., *Supervised learning with quantum-enhanced feature spaces*, Nature **567**, 209 (2019). [doi:10.1038/s41586-019-0980-2](https://doi.org/10.1038/s41586-019-0980-2)

---

<sub>[← 10 · Projects](../10-projects/README.md) · [12 · Paper replications →](../12-paper-replications/README.md)</sub>
