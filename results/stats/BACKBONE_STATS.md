reference: mamba_spatiotemporal_resnet18   source: xeval_davis16_w4   metric: auto   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_bidir_resnet18 | +1.39 | [+0.09, +2.77] | 0.0826 | 0.0826 | 13/7 | +1.39 ± 0.73 (3) |
| mamba_dualtraj_resnet18 | +1.97 * | [+0.99, +2.99] | 0.00143 | 0.0043 | 16/4 | +1.97 ± 0.63 (3) |
| mamba_trajectory_resnet18 | +1.74 | [+0.38, +3.20] | 0.0328 | 0.0655 | 14/6 | +1.74 ± 0.43 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal_resnet18   source: xeval_davis16_w4   metric: J   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_bidir_resnet18 | +1.26 | [-0.14, +2.79] | 0.261 | 0.354 | 11/9 | +1.26 ± 0.81 (3) |
| mamba_dualtraj_resnet18 | +1.31 | [+0.29, +2.33] | 0.0296 | 0.0887 | 14/6 | +1.31 ± 0.81 (3) |
| mamba_trajectory_resnet18 | +1.34 | [-0.15, +2.95] | 0.177 | 0.354 | 12/8 | +1.34 ± 0.33 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal_resnet18   source: xeval_davis16_w4   metric: F   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_bidir_resnet18 | +1.52 * | [+0.27, +2.81] | 0.0328 | 0.0328 | 14/6 | +1.52 ± 0.72 (3) |
| mamba_dualtraj_resnet18 | +2.62 * | [+1.54, +3.79] | 8.2e-05 | 0.000246 | 17/3 | +2.62 ± 0.78 (3) |
| mamba_trajectory_resnet18 | +2.14 * | [+0.75, +3.61] | 0.0136 | 0.0272 | 16/4 | +2.14 ± 0.78 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal_resnet18   source: xeval_fbms_w4   metric: J   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_bidir_resnet18 | -1.12 | [-2.90, +0.20] | 0.393 | 0.786 | 13/17 | -1.12 ± 1.06 (3) |
| mamba_dualtraj_resnet18 | -0.23 | [-1.15, +0.66] | 0.477 | 0.786 | 11/19 | -0.23 ± 1.82 (3) |
| mamba_trajectory_resnet18 | -1.04 | [-2.13, +0.03] | 0.105 | 0.315 | 9/21 | -1.04 ± 1.66 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal_resnet18   source: xeval_segtrack_w4   metric: J   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_bidir_resnet18 | -2.45 | [-4.85, -0.40] | 0.217 | 0.65 | 6/8 | -2.45 ± 2.43 (3) |
| mamba_dualtraj_resnet18 | +0.17 | [-0.99, +1.40] | 0.952 | 0.952 | 7/7 | +0.17 ± 0.96 (3) |
| mamba_trajectory_resnet18 | -2.03 | [-4.74, +0.26] | 0.217 | 0.65 | 4/10 | -2.03 ± 1.24 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal_resnet18   source: xeval_davis16   metric: J   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_bidir_resnet18 | +1.27 | [-0.18, +2.86] | 0.294 | 0.589 | 11/9 | +1.27 ± 0.84 (3) |
| mamba_dualtraj_resnet18 | +1.03 | [-0.39, +2.51] | 0.177 | 0.531 | 13/7 | +1.03 ± 1.20 (3) |
| mamba_trajectory_resnet18 | +0.41 | [-1.02, +1.82] | 0.701 | 0.701 | 10/10 | +0.41 ± 0.84 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal_resnet18   source: xeval_davis16_clip16   metric: J   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_bidir_resnet18 | +1.28 | [-0.21, +2.90] | 0.294 | 0.589 | 12/8 | +1.28 ± 0.80 (3) |
| mamba_dualtraj_resnet18 | +0.22 | [-1.43, +1.86] | 0.701 | 0.701 | 11/9 | +0.22 ± 1.71 (3) |
| mamba_trajectory_resnet18 | -2.10 | [-3.83, -0.55] | 0.0583 | 0.175 | 8/12 | -2.10 ± 0.97 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir_resnet18   source: xeval_davis16_w4   metric: auto   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_dualtraj_resnet18 | +0.58 | [-0.68, +1.97] | 0.756 | 1 | 9/11 | +0.58 ± 0.11 (3) |
| mamba_spatiotemporal_resnet18 | -1.39 | [-2.76, -0.09] | 0.0826 | 0.248 | 7/13 | -1.39 ± 0.73 (3) |
| mamba_trajectory_resnet18 | +0.35 | [-1.22, +1.90] | 0.701 | 1 | 11/9 | +0.35 ± 0.33 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir_resnet18   source: xeval_davis16_w4   metric: J   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_dualtraj_resnet18 | +0.05 | [-1.25, +1.52] | 0.841 | 1 | 10/10 | +0.05 ± 0.23 (3) |
| mamba_spatiotemporal_resnet18 | -1.26 | [-2.81, +0.11] | 0.261 | 0.783 | 9/11 | -1.26 ± 0.81 (3) |
| mamba_trajectory_resnet18 | +0.08 | [-1.63, +1.75] | 0.985 | 1 | 10/10 | +0.08 ± 0.56 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir_resnet18   source: xeval_davis16_w4   metric: F   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_dualtraj_resnet18 | +1.10 | [-0.22, +2.55] | 0.33 | 0.66 | 11/9 | +1.10 ± 0.32 (3) |
| mamba_spatiotemporal_resnet18 | -1.52 | [-2.83, -0.31] | 0.0328 | 0.0983 | 6/14 | -1.52 ± 0.72 (3) |
| mamba_trajectory_resnet18 | +0.62 | [-0.86, +2.22] | 0.452 | 0.66 | 12/8 | +0.62 ± 0.25 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir_resnet18   source: xeval_fbms_w4   metric: J   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_dualtraj_resnet18 | +0.89 | [-0.36, +2.33] | 0.968 | 1 | 15/15 | +0.89 ± 1.00 (3) |
| mamba_spatiotemporal_resnet18 | +1.12 | [-0.21, +2.91] | 0.393 | 1 | 17/13 | +1.12 ± 1.06 (3) |
| mamba_trajectory_resnet18 | +0.08 | [-1.38, +1.70] | 0.792 | 1 | 14/16 | +0.08 ± 0.61 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir_resnet18   source: xeval_segtrack_w4   metric: J   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_dualtraj_resnet18 | +2.63 * | [+0.93, +4.96] | 0.00403 | 0.0121 | 12/2 | +2.63 ± 2.29 (3) |
| mamba_spatiotemporal_resnet18 | +2.45 | [+0.39, +4.85] | 0.217 | 0.433 | 8/6 | +2.45 ± 2.43 (3) |
| mamba_trajectory_resnet18 | +0.42 | [-1.70, +2.48] | 0.626 | 0.626 | 8/6 | +0.42 ± 1.38 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir_resnet18   source: xeval_davis16   metric: J   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_dualtraj_resnet18 | -0.23 | [-1.72, +1.19] | 0.927 | 0.927 | 9/11 | -0.23 ± 0.42 (3) |
| mamba_spatiotemporal_resnet18 | -1.27 | [-2.86, +0.15] | 0.294 | 0.649 | 9/11 | -1.27 ± 0.84 (3) |
| mamba_trajectory_resnet18 | -0.86 | [-2.07, +0.39] | 0.216 | 0.649 | 8/12 | -0.86 ± 0.58 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir_resnet18   source: xeval_davis16_clip16   metric: J   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_dualtraj_resnet18 | -1.07 | [-2.73, +0.44] | 0.33 | 0.589 | 7/13 | -1.07 ± 0.90 (3) |
| mamba_spatiotemporal_resnet18 | -1.28 | [-2.94, +0.19] | 0.294 | 0.589 | 8/12 | -1.28 ± 0.80 (3) |
| mamba_trajectory_resnet18 | -3.38 * | [-5.23, -1.63] | 0.00271 | 0.00814 | 5/15 | -3.38 ± 0.20 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
