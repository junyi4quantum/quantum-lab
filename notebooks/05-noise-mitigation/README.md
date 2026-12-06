<sub>[quantum-lab](../../README.md) / notebooks / 05-noise-mitigation</sub>

# 05 · Noise and error mitigation

> Characterising noise and removing its bias without error correction.

Kraus channels and decoherence, T₁/T₂ characterisation, readout-error mitigation with assignment matrices, zero-noise extrapolation by unitary folding, standard and interleaved randomized benchmarking, the Lindblad master equation, and two-qubit process tomography. The techniques here are reused on real hardware in [07 · Hardware](../07-hardware/README.md).

| | |
|:--|:--|
| **Concepts** | Kraus operators · amplitude and phase damping · T₁ / T₂ · assignment matrices · unitary folding · Richardson extrapolation · randomized benchmarking · Lindblad master equation · quantum trajectories · process tomography · χ matrix · process / average gate fidelity |
| **Prerequisites** | [01 · Foundations](../01-foundations/README.md). |

## Notebooks

| # | Notebook | What it does | Key result | Open in |
|:-:|:--|:--|:--|:-:|
| **01** | [**Noise channels & decoherence**](01_noise_channels_and_decoherence.ipynb)<br/><sub>Qiskit Aer</sub> | Channels as deformations of the Bloch ball; T₁/T₂ fits; device calibration statistics. | T1 / T2 fits recover 120.5 / 81.9 µs (true 120 / 80); Heron calibration statistics | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/01_noise_channels_and_decoherence.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/01_noise_channels_and_decoherence.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **02** | [**Readout-error mitigation**](02_readout_error_mitigation.ipynb)<br/><sub>Qiskit</sub> | Assignment-matrix inversion and tensored mitigation for GHZ populations. | GHZ-8 population 0.716 → 0.985 after correction | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/02_readout_error_mitigation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/02_readout_error_mitigation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **03** | [**Zero-noise extrapolation**](03_zero_noise_extrapolation.ipynb)<br/><sub>Qiskit</sub> | Global folding, extrapolation models, and the bias–variance trade-off. | mean bias −0.037 → −0.005 at equal spread | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/03_zero_noise_extrapolation.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/03_zero_noise_extrapolation.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **04** | [**Randomized benchmarking**](04_randomized_benchmarking.ipynb)<br/><sub>Qiskit</sub> | Clifford RB decay fits and interleaved RB for a single gate. | interleaved RB: r_SX = 4.9e-4 vs. injected 5.0e-4 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/04_randomized_benchmarking.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/04_randomized_benchmarking.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **05** | [**Lindblad open-system dynamics**](05_lindblad_open_systems.ipynb)<br/><sub>QuTiP + Qiskit Aer</sub> | Master equation for T₁/T₂; Liouvillian propagator vs Aer's thermal-relaxation channel; driven steady state; quantum jumps; entanglement sudden death. | propagator ≡ Aer channel (process fidelity 1.0000000000); sudden death at 68.9 / 31.4 µs as predicted | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/05_lindblad_open_systems.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/05_lindblad_open_systems.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |
| **06** | [**Process tomography & χ matrix**](06_process_fidelity_chi_matrix.ipynb)<br/><sub>Qiskit Aer</sub> | Two-qubit QPT of a noisy CNOT, χ matrix and Pauli error spectrum, estimator bias, SPAM. | F<sub>pro</sub> 0.9629 vs exact 0.9622; positivity projection biases F down by up to 0.08 | <a href="https://colab.research.google.com/github/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/06_process_fidelity_chi_matrix.ipynb"><img src="https://img.shields.io/badge/Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Open in Colab"/></a> <a href="https://kaggle.com/kernels/welcome?src=https://github.com/junyi4quantum/quantum-lab/blob/main/notebooks/05-noise-mitigation/06_process_fidelity_chi_matrix.ipynb"><img src="https://img.shields.io/badge/Kaggle-20BEFF?logo=kaggle&logoColor=white" alt="Open in Kaggle"/></a> |

## Selected figures

<table>
  <tr>
    <td width="50%" valign="top"><img src="../../figures/05_readout_mitigation_ghz.png" alt="GHZ-8 population before and after readout mitigation."/><br/><sub><b>Figure 1.</b> GHZ-8 population before and after readout mitigation.</sub></td>
    <td width="50%" valign="top"><img src="../../figures/05_zne_extrapolation.png" alt="Zero-noise extrapolation by unitary folding."/><br/><sub><b>Figure 2.</b> Zero-noise extrapolation by unitary folding.</sub></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><img src="../../figures/05_lindblad_esd.png" alt="Concurrence under independent amplitude damping."/><br/><sub><b>Figure 3.</b> Entanglement sudden death under amplitude damping, against the analytic result.</sub></td>
    <td width="50%" valign="top"><img src="../../figures/05_chi_matrix_cnot.png" alt="Process matrix of the ideal and noisy CNOT."/><br/><sub><b>Figure 4.</b> χ matrix of the ideal CNOT and of its tomographic reconstruction.</sub></td>
  </tr>
</table>

## Running this module

```bash
python scripts/run_all_notebooks.py --module 05-noise-mitigation
```

Notebooks execute top to bottom with fixed seeds and write their figures to [`figures/`](../../figures). Each ends with a **Results** cell that quotes the executed output.

## Further reading

1. K. Temme, S. Bravyi and J. M. Gambetta, *Error mitigation for short-depth quantum circuits*, Phys. Rev. Lett. **119**, 180509 (2017). [doi:10.1103/PhysRevLett.119.180509](https://doi.org/10.1103/PhysRevLett.119.180509)
2. A. Kandala et al., *Error mitigation extends the computational reach of a noisy quantum processor*, Nature **567**, 491 (2019).
3. E. Magesan, J. M. Gambetta and J. Emerson, *Scalable and robust randomized benchmarking of quantum processes*, Phys. Rev. Lett. **106**, 180504 (2011).
4. E. Magesan et al., *Efficient measurement of quantum gate error by interleaved randomized benchmarking*, Phys. Rev. Lett. **109**, 080505 (2012).
5. G. Lindblad, *On the generators of quantum dynamical semigroups*, Commun. Math. Phys. **48**, 119 (1976). [doi:10.1007/BF01608499](https://doi.org/10.1007/BF01608499)
6. T. Yu and J. H. Eberly, *Finite-time disentanglement via spontaneous emission*, Phys. Rev. Lett. **93**, 140404 (2004). [doi:10.1103/PhysRevLett.93.140404](https://doi.org/10.1103/PhysRevLett.93.140404)
7. I. L. Chuang and M. A. Nielsen, *Prescription for experimental determination of the dynamics of a quantum black box*, J. Mod. Opt. **44**, 2455 (1997). [doi:10.1080/09500349708231894](https://doi.org/10.1080/09500349708231894)
8. J. A. Smolin, J. M. Gambetta and G. Smith, *Efficient method for computing the maximum-likelihood quantum state from measurements with additive Gaussian noise*, Phys. Rev. Lett. **108**, 070502 (2012). [doi:10.1103/PhysRevLett.108.070502](https://doi.org/10.1103/PhysRevLett.108.070502)

---

<sub>[← 04 · Quantum machine learning](../04-qml/README.md) · [06 · Quantum error correction →](../06-error-correction/README.md)</sub>
