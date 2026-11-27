reference: mamba_spatiotemporal   source: xeval_davis17_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -10.78 * | [-14.28, -7.45] | 3.15e-07 | 4.09e-06 | 3/27 | -10.78 ± 2.79 (3) |
| conv_spatiotemporal | -10.79 * | [-14.10, -7.80] | 2.05e-07 | 2.87e-06 | 2/28 | -10.79 ± 2.74 (3) |
| conv_trajectory | -4.46 | [-9.37, +0.46] | 0.0636 | 0.303 | 11/19 | -4.46 ± 1.94 (3) |
| identity_spatiotemporal | -13.20 * | [-16.76, -9.79] | 1.86e-08 | 2.79e-07 | 1/29 | -13.20 ± 2.62 (3) |
| lti_spatiotemporal | -3.18 | [-5.38, -1.24] | 0.0093 | 0.093 | 10/20 | -3.18 ± 2.10 (3) |
| lti_trajectory | +5.81 | [+1.35, +10.33] | 0.012 | 0.108 | 21/9 | +5.81 ± 3.07 (3) |
| mamba_bidir | +3.74 * | [+1.66, +5.79] | 0.00158 | 0.0174 | 23/7 | +3.74 ± 0.96 (3) |
| mamba_dualraster | -0.44 | [-1.65, +0.84] | 0.309 | 0.926 | 11/19 | -0.44 ± 1.18 (3) |
| mamba_dualtraj | +10.56 * | [+5.89, +15.29] | 0.000209 | 0.00251 | 25/5 | +10.56 ± 2.12 (3) |
| mamba_dualtube | -0.01 | [-2.13, +2.02] | 0.824 | 0.926 | 16/14 | -0.01 ± 2.87 (3) |
| mamba_hstack | -1.20 | [-2.84, +0.48] | 0.0364 | 0.242 | 7/23 | -1.20 ± 2.67 (3) |
| mamba_spatial | -2.07 | [-4.01, -0.29] | 0.0345 | 0.242 | 11/19 | -2.07 ± 1.03 (3) |
| mamba_spatiotemporal_flowin | -0.88 | [-3.55, +1.97] | 0.36 | 0.926 | 13/17 | -0.88 ± 3.24 (3) |
| mamba_trajectory | +6.50 | [+1.73, +11.23] | 0.0197 | 0.157 | 22/8 | +6.50 ± 3.94 (3) |
| mamba_tube | -2.53 | [-4.97, -0.31] | 0.0606 | 0.303 | 9/21 | -2.53 ± 2.43 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal   source: xeval_davis17_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -10.38 * | [-14.37, -6.62] | 1.22e-05 | 0.000158 | 6/24 | -10.38 ± 2.48 (3) |
| conv_spatiotemporal | -10.43 * | [-13.99, -6.94] | 1.99e-06 | 2.79e-05 | 2/28 | -10.43 ± 2.29 (3) |
| conv_trajectory | -6.36 | [-12.05, -0.94] | 0.0197 | 0.197 | 8/22 | -6.36 ± 1.66 (3) |
| identity_spatiotemporal | -13.42 * | [-17.35, -9.67] | 8.33e-07 | 1.25e-05 | 2/28 | -13.42 ± 2.20 (3) |
| lti_spatiotemporal | -2.62 | [-5.09, -0.43] | 0.0732 | 0.489 | 9/21 | -2.62 ± 1.83 (3) |
| lti_trajectory | +4.30 | [-0.29, +8.80] | 0.0699 | 0.489 | 21/9 | +4.30 ± 2.80 (3) |
| mamba_bidir | +3.45 * | [+1.25, +5.61] | 0.00322 | 0.0355 | 22/8 | +3.45 ± 0.33 (3) |
| mamba_dualraster | -0.59 | [-1.98, +0.83] | 0.229 | 0.686 | 10/20 | -0.59 ± 1.35 (3) |
| mamba_dualtraj | +8.22 * | [+3.47, +12.94] | 0.00158 | 0.019 | 22/8 | +8.22 ± 1.55 (3) |
| mamba_dualtube | -0.38 | [-2.44, +1.72] | 0.871 | 0.98 | 15/15 | -0.38 ± 2.63 (3) |
| mamba_hstack | -1.44 | [-3.21, +0.43] | 0.0248 | 0.223 | 7/23 | -1.44 ± 2.69 (3) |
| mamba_spatial | -2.27 | [-4.13, -0.39] | 0.0262 | 0.223 | 10/20 | -2.27 ± 1.38 (3) |
| mamba_spatiotemporal_flowin | -0.73 | [-3.59, +2.23] | 0.49 | 0.98 | 11/19 | -0.73 ± 2.97 (3) |
| mamba_trajectory | +3.72 | [-1.43, +8.89] | 0.146 | 0.584 | 19/11 | +3.72 ± 3.48 (3) |
| mamba_tube | -2.68 | [-5.24, -0.33] | 0.0699 | 0.489 | 10/20 | -2.68 ± 2.61 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal   source: xeval_davis17_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -11.19 * | [-14.42, -8.00] | 1.02e-07 | 1.33e-06 | 2/28 | -11.19 ± 3.14 (3) |
| conv_spatiotemporal | -11.16 * | [-14.73, -8.07] | 8.01e-08 | 1.12e-06 | 1/29 | -11.16 ± 3.30 (3) |
| conv_trajectory | -2.55 | [-7.14, +2.01] | 0.129 | 0.776 | 10/20 | -2.55 ± 2.23 (3) |
| identity_spatiotemporal | -12.98 * | [-16.58, -9.63] | 3.54e-08 | 5.31e-07 | 2/28 | -12.98 ± 3.05 (3) |
| lti_spatiotemporal | -3.74 * | [-5.73, -1.78] | 0.000313 | 0.00344 | 7/23 | -3.74 ± 2.57 (3) |
| lti_trajectory | +7.33 * | [+2.81, +11.76] | 0.00172 | 0.0137 | 23/7 | +7.33 ± 3.35 (3) |
| mamba_bidir | +4.02 * | [+1.86, +6.09] | 0.00146 | 0.0131 | 22/8 | +4.02 ± 1.60 (3) |
| mamba_dualraster | -0.29 | [-1.46, +0.93] | 0.404 | 0.809 | 11/19 | -0.29 ± 1.28 (3) |
| mamba_dualtraj | +12.91 * | [+8.14, +17.71] | 7.99e-06 | 9.59e-05 | 26/4 | +12.91 ± 2.88 (3) |
| mamba_dualtube | +0.35 | [-1.79, +2.43] | 0.584 | 0.809 | 17/13 | +0.35 ± 3.12 (3) |
| mamba_hstack | -0.96 | [-2.59, +0.78] | 0.135 | 0.776 | 10/20 | -0.96 ± 2.67 (3) |
| mamba_spatial | -1.88 | [-3.99, +0.03] | 0.158 | 0.776 | 12/18 | -1.88 ± 0.81 (3) |
| mamba_spatiotemporal_flowin | -1.03 | [-3.63, +1.79] | 0.205 | 0.776 | 12/18 | -1.03 ± 3.59 (3) |
| mamba_trajectory | +9.27 * | [+4.60, +13.86] | 0.000872 | 0.00872 | 24/6 | +9.27 ± 4.41 (3) |
| mamba_tube | -2.39 | [-4.80, -0.15] | 0.0449 | 0.314 | 9/21 | -2.39 ± 2.29 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_tube   source: xeval_davis17_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -8.25 * | [-10.98, -5.62] | 6.91e-07 | 9.67e-06 | 4/26 | -8.25 ± 1.09 (3) |
| conv_spatiotemporal | -8.26 * | [-11.43, -5.18] | 1.6e-05 | 0.000192 | 5/25 | -8.26 ± 0.92 (3) |
| conv_trajectory | -1.92 | [-6.09, +2.12] | 0.253 | 1 | 9/21 | -1.92 ± 1.03 (3) |
| identity_spatiotemporal | -10.67 * | [-13.96, -7.60] | 8.01e-08 | 1.2e-06 | 4/26 | -10.67 ± 1.09 (3) |
| lti_spatiotemporal | -0.64 | [-2.83, +1.45] | 0.746 | 1 | 15/15 | -0.64 ± 1.16 (3) |
| lti_trajectory | +8.35 * | [+4.63, +12.23] | 0.000313 | 0.00281 | 23/7 | +8.35 ± 0.65 (3) |
| mamba_bidir | +6.27 * | [+3.79, +8.74] | 3.9e-05 | 0.000429 | 25/5 | +6.27 ± 1.47 (3) |
| mamba_dualraster | +2.09 | [+0.07, +4.12] | 0.0277 | 0.194 | 20/10 | +2.09 ± 1.49 (3) |
| mamba_dualtraj | +13.10 * | [+9.01, +17.07] | 3.24e-06 | 4.21e-05 | 25/5 | +13.10 ± 0.43 (3) |
| mamba_dualtube | +2.52 | [+0.99, +4.14] | 0.00993 | 0.0795 | 20/10 | +2.52 ± 1.29 (3) |
| mamba_hstack | +1.33 | [-0.51, +3.24] | 0.221 | 1 | 18/12 | +1.33 ± 0.65 (3) |
| mamba_spatial | +0.46 | [-1.45, +2.47] | 0.855 | 1 | 17/13 | +0.46 ± 1.43 (3) |
| mamba_spatiotemporal | +2.53 | [+0.27, +4.97] | 0.0606 | 0.363 | 21/9 | +2.53 ± 2.43 (3) |
| mamba_spatiotemporal_flowin | +1.65 | [-1.01, +4.46] | 0.253 | 1 | 18/12 | +1.65 ± 0.87 (3) |
| mamba_trajectory | +9.03 * | [+5.15, +13.04] | 0.00017 | 0.0017 | 24/6 | +9.03 ± 1.92 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_tube   source: xeval_davis17_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -7.70 * | [-10.95, -4.62] | 5.59e-05 | 0.000727 | 6/24 | -7.70 ± 0.95 (3) |
| conv_spatiotemporal | -7.75 * | [-11.31, -4.31] | 0.00038 | 0.00418 | 8/22 | -7.75 ± 0.58 (3) |
| conv_trajectory | -3.68 | [-8.30, +0.97] | 0.119 | 0.595 | 9/21 | -3.68 ± 1.56 (3) |
| identity_spatiotemporal | -10.75 * | [-14.57, -7.17] | 2.35e-06 | 3.52e-05 | 3/27 | -10.75 ± 1.23 (3) |
| lti_spatiotemporal | +0.06 | [-2.18, +2.31] | 0.952 | 1 | 16/14 | +0.06 ± 0.94 (3) |
| lti_trajectory | +6.97 * | [+3.08, +10.97] | 0.00219 | 0.0219 | 23/7 | +6.97 ± 0.36 (3) |
| mamba_bidir | +6.13 * | [+3.59, +8.60] | 8.86e-05 | 0.00106 | 24/6 | +6.13 ± 2.28 (3) |
| mamba_dualraster | +2.08 | [+0.05, +4.25] | 0.0427 | 0.299 | 21/9 | +2.08 ± 1.95 (3) |
| mamba_dualtraj | +10.90 * | [+6.64, +15.08] | 4.97e-05 | 0.000696 | 25/5 | +10.90 ± 1.37 (3) |
| mamba_dualtube | +2.29 | [+0.37, +4.20] | 0.0277 | 0.222 | 19/11 | +2.29 ± 1.30 (3) |
| mamba_hstack | +1.23 | [-0.66, +3.24] | 0.309 | 0.926 | 19/11 | +1.23 ± 0.66 (3) |
| mamba_spatial | +0.41 | [-1.61, +2.63] | 1 | 1 | 14/16 | +0.41 ± 1.37 (3) |
| mamba_spatiotemporal | +2.68 | [+0.35, +5.29] | 0.0699 | 0.419 | 20/10 | +2.68 ± 2.61 (3) |
| mamba_spatiotemporal_flowin | +1.95 | [-0.86, +4.81] | 0.213 | 0.852 | 17/13 | +1.95 ± 0.39 (3) |
| mamba_trajectory | +6.40 | [+2.19, +10.53] | 0.00711 | 0.064 | 23/7 | +6.40 ± 1.50 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_tube   source: xeval_davis17_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -8.79 * | [-11.35, -6.32] | 1.3e-07 | 1.83e-06 | 2/28 | -8.79 ± 1.33 (3) |
| conv_spatiotemporal | -8.77 * | [-11.89, -5.76] | 1.68e-06 | 2.02e-05 | 6/24 | -8.77 ± 1.46 (3) |
| conv_trajectory | -0.16 | [-4.06, +3.69] | 0.584 | 1 | 11/19 | -0.16 ± 0.54 (3) |
| identity_spatiotemporal | -10.59 * | [-13.72, -7.77] | 3.54e-08 | 5.31e-07 | 3/27 | -10.59 ± 1.17 (3) |
| lti_spatiotemporal | -1.35 | [-3.55, +0.78] | 0.404 | 1 | 15/15 | -1.35 ± 1.53 (3) |
| lti_trajectory | +9.72 * | [+5.80, +13.65] | 3.9e-05 | 0.00039 | 24/6 | +9.72 ± 1.15 (3) |
| mamba_bidir | +6.42 * | [+3.83, +9.03] | 6.29e-05 | 0.000566 | 25/5 | +6.42 ± 0.70 (3) |
| mamba_dualraster | +2.10 | [-0.01, +4.22] | 0.0293 | 0.205 | 22/8 | +2.10 ± 1.04 (3) |
| mamba_dualtraj | +15.30 * | [+11.04, +19.43] | 3.15e-07 | 4.09e-06 | 28/2 | +15.30 ± 0.60 (3) |
| mamba_dualtube | +2.74 * | [+1.26, +4.24] | 0.00219 | 0.0175 | 22/8 | +2.74 ± 1.35 (3) |
| mamba_hstack | +1.43 | [-0.56, +3.41] | 0.198 | 0.99 | 19/11 | +1.43 ± 0.66 (3) |
| mamba_spatial | +0.51 | [-1.52, +2.58] | 0.626 | 1 | 18/12 | +0.51 ± 1.50 (3) |
| mamba_spatiotemporal | +2.39 | [+0.04, +4.80] | 0.0449 | 0.269 | 21/9 | +2.39 ± 2.29 (3) |
| mamba_spatiotemporal_flowin | +1.36 | [-1.34, +4.19] | 0.349 | 1 | 16/14 | +1.36 ± 1.36 (3) |
| mamba_trajectory | +11.66 * | [+7.77, +15.58] | 3.24e-06 | 3.56e-05 | 26/4 | +11.66 ± 2.38 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: conv_trajectory   source: xeval_davis17_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -6.33 | [-10.27, -2.57] | 0.00711 | 0.064 | 10/20 | -6.33 ± 0.85 (3) |
| conv_spatiotemporal | -6.34 * | [-10.30, -2.30] | 0.00348 | 0.0348 | 9/21 | -6.34 ± 0.82 (3) |
| identity_spatiotemporal | -8.74 * | [-12.17, -5.30] | 2.08e-05 | 0.00025 | 3/27 | -8.74 ± 0.68 (3) |
| lti_spatiotemporal | +1.28 | [-3.39, +5.92] | 0.685 | 0.79 | 16/14 | +1.28 ± 0.22 (3) |
| lti_trajectory | +10.27 * | [+7.52, +13.19] | 1.02e-07 | 1.43e-06 | 28/2 | +10.27 ± 1.55 (3) |
| mamba_bidir | +8.20 * | [+3.06, +12.93] | 0.00237 | 0.026 | 23/7 | +8.20 ± 1.11 (3) |
| mamba_dualraster | +4.01 | [-1.09, +8.97] | 0.0667 | 0.508 | 21/9 | +4.01 ± 1.52 (3) |
| mamba_dualtraj | +15.02 * | [+11.37, +18.69] | 6.15e-08 | 9.22e-07 | 28/2 | +15.02 ± 1.12 (3) |
| mamba_dualtube | +4.44 | [+0.10, +8.79] | 0.0699 | 0.508 | 19/11 | +4.44 ± 0.94 (3) |
| mamba_hstack | +3.26 | [-1.52, +8.18] | 0.191 | 0.79 | 18/12 | +3.26 ± 0.84 (3) |
| mamba_spatial | +2.38 | [-2.21, +7.00] | 0.289 | 0.79 | 17/13 | +2.38 ± 1.22 (3) |
| mamba_spatiotemporal | +4.46 | [-0.32, +9.46] | 0.0636 | 0.508 | 19/11 | +4.46 ± 1.94 (3) |
| mamba_spatiotemporal_flowin | +3.57 | [-1.21, +8.19] | 0.158 | 0.79 | 18/12 | +3.57 ± 1.51 (3) |
| mamba_trajectory | +10.95 * | [+7.85, +14.13] | 8.33e-07 | 1.08e-05 | 25/5 | +10.95 ± 2.00 (3) |
| mamba_tube | +1.92 | [-2.17, +5.96] | 0.253 | 0.79 | 21/9 | +1.92 ± 1.03 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: conv_trajectory   source: xeval_davis17_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -4.02 | [-8.72, +0.67] | 0.36 | 0.686 | 16/14 | -4.02 ± 0.95 (3) |
| conv_spatiotemporal | -4.07 | [-8.63, +0.71] | 0.0523 | 0.366 | 10/20 | -4.07 ± 1.01 (3) |
| identity_spatiotemporal | -7.07 * | [-11.01, -2.96] | 0.00202 | 0.0222 | 8/22 | -7.07 ± 0.58 (3) |
| lti_spatiotemporal | +3.74 | [-1.48, +9.07] | 0.299 | 0.686 | 19/11 | +3.74 ± 0.65 (3) |
| lti_trajectory | +10.65 * | [+7.38, +14.04] | 2.55e-07 | 3.83e-06 | 29/1 | +10.65 ± 1.55 (3) |
| mamba_bidir | +9.81 * | [+4.59, +15.07] | 0.00158 | 0.019 | 23/7 | +9.81 ± 1.39 (3) |
| mamba_dualraster | +5.76 | [-0.01, +11.47] | 0.0427 | 0.346 | 20/10 | +5.76 ± 1.98 (3) |
| mamba_dualtraj | +14.58 * | [+10.15, +19.16] | 9.98e-07 | 1.4e-05 | 27/3 | +14.58 ± 1.60 (3) |
| mamba_dualtube | +5.98 | [+0.96, +10.99] | 0.0384 | 0.346 | 19/11 | +5.98 ± 1.00 (3) |
| mamba_hstack | +4.92 | [-0.54, +10.39] | 0.152 | 0.608 | 16/14 | +4.92 ± 1.28 (3) |
| mamba_spatial | +4.09 | [-1.14, +9.55] | 0.229 | 0.686 | 18/12 | +4.09 ± 1.37 (3) |
| mamba_spatiotemporal | +6.36 | [+1.00, +12.15] | 0.0197 | 0.197 | 22/8 | +6.36 ± 1.66 (3) |
| mamba_spatiotemporal_flowin | +5.63 | [+0.44, +10.76] | 0.0523 | 0.366 | 19/11 | +5.63 ± 1.78 (3) |
| mamba_trajectory | +10.08 * | [+6.37, +13.88] | 1.6e-05 | 0.000208 | 24/6 | +10.08 ± 1.88 (3) |
| mamba_tube | +3.68 | [-1.00, +8.51] | 0.119 | 0.595 | 21/9 | +3.68 ± 1.56 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: conv_trajectory   source: xeval_davis17_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -8.63 * | [-12.17, -5.28] | 1.4e-05 | 0.000154 | 5/25 | -8.63 ± 0.99 (3) |
| conv_spatiotemporal | -8.60 * | [-12.52, -5.04] | 7.06e-05 | 0.000706 | 6/24 | -8.60 ± 1.14 (3) |
| identity_spatiotemporal | -10.42 * | [-13.78, -7.32] | 2.55e-07 | 3.32e-06 | 3/27 | -10.42 ± 0.86 (3) |
| lti_spatiotemporal | -1.18 | [-5.63, +3.04] | 0.7 | 1 | 14/16 | -1.18 ± 1.00 (3) |
| lti_trajectory | +9.88 * | [+6.85, +12.91] | 1.19e-06 | 1.43e-05 | 28/2 | +9.88 ± 1.55 (3) |
| mamba_bidir | +6.58 | [+1.58, +11.48] | 0.00761 | 0.0685 | 21/9 | +6.58 ± 0.85 (3) |
| mamba_dualraster | +2.26 | [-2.52, +6.85] | 0.164 | 1 | 20/10 | +2.26 ± 1.15 (3) |
| mamba_dualtraj | +15.46 * | [+12.19, +18.82] | 1.3e-08 | 1.96e-07 | 29/1 | +15.46 ± 0.95 (3) |
| mamba_dualtube | +2.91 | [-1.31, +7.13] | 0.135 | 1 | 20/10 | +2.91 ± 0.99 (3) |
| mamba_hstack | +1.60 | [-3.03, +6.20] | 0.318 | 1 | 18/12 | +1.60 ± 0.44 (3) |
| mamba_spatial | +0.68 | [-3.68, +5.07] | 0.612 | 1 | 18/12 | +0.68 ± 1.43 (3) |
| mamba_spatiotemporal | +2.55 | [-2.05, +7.16] | 0.129 | 1 | 20/10 | +2.55 ± 2.23 (3) |
| mamba_spatiotemporal_flowin | +1.52 | [-3.17, +5.92] | 0.349 | 1 | 17/13 | +1.52 ± 1.40 (3) |
| mamba_trajectory | +11.82 * | [+8.83, +14.70] | 1.02e-07 | 1.43e-06 | 27/3 | +11.82 ± 2.20 (3) |
| mamba_tube | +0.16 | [-3.73, +4.05] | 0.584 | 1 | 19/11 | +0.16 ± 0.54 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: lti_trajectory   source: xeval_davis17_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -16.60 * | [-21.11, -12.18] | 4.66e-08 | 6.52e-07 | 2/28 | -16.60 ± 1.24 (3) |
| conv_spatiotemporal | -16.61 * | [-21.01, -12.16] | 1.64e-07 | 1.97e-06 | 2/28 | -16.61 ± 1.08 (3) |
| conv_trajectory | -10.27 * | [-13.17, -7.39] | 1.02e-07 | 1.33e-06 | 2/28 | -10.27 ± 1.55 (3) |
| identity_spatiotemporal | -19.01 * | [-23.40, -14.59] | 3.54e-08 | 5.31e-07 | 1/29 | -19.01 ± 1.33 (3) |
| lti_spatiotemporal | -8.99 * | [-13.16, -4.95] | 0.000111 | 0.00122 | 7/23 | -8.99 ± 1.62 (3) |
| mamba_bidir | -2.07 | [-6.34, +2.10] | 0.529 | 1 | 14/16 | -2.07 ± 2.11 (3) |
| mamba_dualraster | -6.25 | [-11.09, -1.60] | 0.0248 | 0.0744 | 10/20 | -6.25 ± 2.09 (3) |
| mamba_dualtraj | +4.75 * | [+2.47, +7.12] | 0.000608 | 0.00548 | 23/7 | +4.75 ± 1.00 (3) |
| mamba_dualtube | -5.83 | [-9.93, -1.90] | 0.0106 | 0.0636 | 7/23 | -5.83 ± 1.43 (3) |
| mamba_hstack | -7.01 | [-11.37, -2.64] | 0.00761 | 0.0533 | 9/21 | -7.01 ± 0.84 (3) |
| mamba_spatial | -7.89 * | [-12.36, -3.45] | 0.00146 | 0.0117 | 7/23 | -7.89 ± 2.06 (3) |
| mamba_spatiotemporal | -5.81 | [-10.22, -1.29] | 0.012 | 0.0636 | 9/21 | -5.81 ± 3.07 (3) |
| mamba_spatiotemporal_flowin | -6.69 | [-11.05, -2.44] | 0.0128 | 0.0636 | 10/20 | -6.69 ± 0.45 (3) |
| mamba_trajectory | +0.68 | [-1.25, +2.71] | 0.612 | 1 | 14/16 | +0.68 ± 1.65 (3) |
| mamba_tube | -8.35 * | [-12.30, -4.69] | 0.000313 | 0.00313 | 7/23 | -8.35 ± 0.65 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: lti_trajectory   source: xeval_davis17_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -14.68 * | [-19.85, -9.59] | 2.35e-06 | 3.05e-05 | 4/26 | -14.68 ± 0.75 (3) |
| conv_spatiotemporal | -14.72 * | [-19.40, -9.96] | 3.79e-06 | 4.55e-05 | 3/27 | -14.72 ± 0.55 (3) |
| conv_trajectory | -10.65 * | [-14.05, -7.41] | 2.55e-07 | 3.83e-06 | 1/29 | -10.65 ± 1.55 (3) |
| identity_spatiotemporal | -17.72 * | [-22.65, -12.71] | 6.91e-07 | 9.67e-06 | 4/26 | -17.72 ± 1.11 (3) |
| lti_spatiotemporal | -6.91 * | [-11.17, -2.50] | 0.00348 | 0.0348 | 6/24 | -6.91 ± 1.01 (3) |
| mamba_bidir | -0.84 | [-5.27, +3.54] | 0.871 | 1 | 15/15 | -0.84 ± 2.48 (3) |
| mamba_dualraster | -4.89 | [-9.96, +0.06] | 0.0879 | 0.349 | 12/18 | -4.89 ± 2.27 (3) |
| mamba_dualtraj | +3.92 | [+1.34, +6.62] | 0.0221 | 0.177 | 19/11 | +3.92 ± 1.69 (3) |
| mamba_dualtube | -4.68 | [-8.72, -0.64] | 0.0234 | 0.177 | 9/21 | -4.68 ± 1.06 (3) |
| mamba_hstack | -5.74 | [-10.37, -1.15] | 0.0277 | 0.177 | 10/20 | -5.74 ± 0.38 (3) |
| mamba_spatial | -6.57 | [-11.30, -1.92] | 0.0113 | 0.102 | 9/21 | -6.57 ± 1.65 (3) |
| mamba_spatiotemporal | -4.30 | [-8.80, +0.20] | 0.0699 | 0.349 | 9/21 | -4.30 ± 2.80 (3) |
| mamba_spatiotemporal_flowin | -5.03 | [-9.50, -0.55] | 0.0732 | 0.349 | 12/18 | -5.03 ± 0.24 (3) |
| mamba_trajectory | -0.57 | [-2.94, +1.90] | 0.57 | 1 | 12/18 | -0.57 ± 1.14 (3) |
| mamba_tube | -6.97 * | [-11.00, -2.94] | 0.00219 | 0.0241 | 7/23 | -6.97 ± 0.36 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: lti_trajectory   source: xeval_davis17_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -18.51 * | [-22.73, -14.34] | 1.3e-08 | 1.96e-07 | 1/29 | -18.51 ± 1.75 (3) |
| conv_spatiotemporal | -18.49 * | [-23.00, -14.03] | 1.64e-07 | 2.13e-06 | 2/28 | -18.49 ± 1.79 (3) |
| conv_trajectory | -9.88 * | [-12.91, -6.78] | 1.19e-06 | 1.43e-05 | 2/28 | -9.88 ± 1.55 (3) |
| identity_spatiotemporal | -20.31 * | [-24.56, -15.94] | 1.3e-08 | 1.96e-07 | 2/28 | -20.31 ± 1.60 (3) |
| lti_spatiotemporal | -11.07 * | [-15.13, -7.06] | 6.92e-06 | 7.61e-05 | 4/26 | -11.07 ± 2.39 (3) |
| mamba_bidir | -3.31 | [-7.66, +0.78] | 0.237 | 0.237 | 12/18 | -3.31 ± 1.76 (3) |
| mamba_dualraster | -7.62 * | [-12.47, -2.76] | 0.00403 | 0.0161 | 6/24 | -7.62 ± 2.07 (3) |
| mamba_dualtraj | +5.58 * | [+3.34, +7.89] | 4.97e-05 | 0.000447 | 24/6 | +5.58 ± 0.61 (3) |
| mamba_dualtube | -6.98 * | [-11.15, -2.89] | 0.00403 | 0.0161 | 6/24 | -6.98 ± 1.81 (3) |
| mamba_hstack | -8.29 * | [-12.72, -3.92] | 0.00277 | 0.0138 | 8/22 | -8.29 ± 1.31 (3) |
| mamba_spatial | -9.21 * | [-13.53, -4.77] | 0.000137 | 0.0011 | 4/26 | -9.21 ± 2.60 (3) |
| mamba_spatiotemporal | -7.33 * | [-11.93, -2.77] | 0.00172 | 0.0103 | 7/23 | -7.33 ± 3.35 (3) |
| mamba_spatiotemporal_flowin | -8.36 * | [-12.58, -4.19] | 0.000418 | 0.00293 | 7/23 | -8.36 ± 1.04 (3) |
| mamba_trajectory | +1.94 | [+0.13, +3.80] | 0.105 | 0.21 | 17/13 | +1.94 ± 2.17 (3) |
| mamba_tube | -9.72 * | [-13.79, -5.88] | 3.9e-05 | 0.00039 | 6/24 | -9.72 ± 1.15 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_trajectory   source: xeval_davis17_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -17.28 * | [-21.85, -12.75] | 1.02e-07 | 1.33e-06 | 1/29 | -17.28 ± 1.14 (3) |
| conv_spatiotemporal | -17.29 * | [-21.93, -12.63] | 8.01e-08 | 1.12e-06 | 2/28 | -17.29 ± 1.21 (3) |
| conv_trajectory | -10.95 * | [-14.14, -7.84] | 8.33e-07 | 9.99e-06 | 5/25 | -10.95 ± 2.00 (3) |
| identity_spatiotemporal | -19.70 * | [-24.30, -15.06] | 6.15e-08 | 9.22e-07 | 3/27 | -19.70 ± 1.32 (3) |
| lti_spatiotemporal | -9.67 * | [-14.36, -4.98] | 0.000798 | 0.00718 | 7/23 | -9.67 ± 1.86 (3) |
| lti_trajectory | -0.68 | [-2.65, +1.27] | 0.612 | 0.832 | 16/14 | -0.68 ± 1.65 (3) |
| mamba_bidir | -2.76 | [-7.43, +1.91] | 0.416 | 0.832 | 13/17 | -2.76 ± 3.05 (3) |
| mamba_dualraster | -6.94 | [-11.79, -2.09] | 0.0175 | 0.0822 | 8/22 | -6.94 ± 3.31 (3) |
| mamba_dualtraj | +4.07 * | [+2.57, +5.66] | 1.22e-05 | 0.000134 | 25/5 | +4.07 ± 2.35 (3) |
| mamba_dualtube | -6.51 | [-10.56, -2.61] | 0.0106 | 0.0636 | 9/21 | -6.51 ± 1.10 (3) |
| mamba_hstack | -7.70 * | [-12.35, -3.18] | 0.00403 | 0.0282 | 8/22 | -7.70 ± 1.36 (3) |
| mamba_spatial | -8.57 * | [-13.11, -4.04] | 0.00256 | 0.0205 | 6/24 | -8.57 ± 3.11 (3) |
| mamba_spatiotemporal | -6.50 | [-11.35, -1.63] | 0.0197 | 0.0822 | 8/22 | -6.50 ± 3.94 (3) |
| mamba_spatiotemporal_flowin | -7.38 | [-12.17, -2.83] | 0.0164 | 0.0822 | 11/19 | -7.38 ± 1.20 (3) |
| mamba_tube | -9.03 * | [-13.10, -5.11] | 0.00017 | 0.0017 | 6/24 | -9.03 ± 1.92 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_trajectory   source: xeval_davis17_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -14.10 * | [-19.52, -8.57] | 7.91e-05 | 0.00087 | 6/24 | -14.10 ± 1.01 (3) |
| conv_spatiotemporal | -14.15 * | [-19.32, -8.96] | 2.69e-05 | 0.00035 | 5/25 | -14.15 ± 1.33 (3) |
| conv_trajectory | -10.08 * | [-13.90, -6.30] | 1.6e-05 | 0.000224 | 6/24 | -10.08 ± 1.88 (3) |
| identity_spatiotemporal | -17.15 * | [-22.25, -11.80] | 6.92e-06 | 0.000104 | 5/25 | -17.15 ± 1.30 (3) |
| lti_spatiotemporal | -6.34 | [-11.37, -1.26] | 0.0197 | 0.177 | 9/21 | -6.34 ± 1.70 (3) |
| lti_trajectory | +0.57 | [-1.77, +2.90] | 0.57 | 1 | 18/12 | +0.57 ± 1.14 (3) |
| mamba_bidir | -0.27 | [-5.32, +4.86] | 0.952 | 1 | 16/14 | -0.27 ± 3.18 (3) |
| mamba_dualraster | -4.32 | [-9.43, +0.88] | 0.1 | 0.602 | 11/19 | -4.32 ± 3.28 (3) |
| mamba_dualtraj | +4.49 * | [+2.56, +6.58] | 7.06e-05 | 0.000847 | 24/6 | +4.49 ± 2.71 (3) |
| mamba_dualtube | -4.11 | [-8.33, +0.02] | 0.124 | 0.621 | 11/19 | -4.11 ± 0.90 (3) |
| mamba_hstack | -5.17 | [-10.02, -0.38] | 0.0523 | 0.366 | 10/20 | -5.17 ± 0.93 (3) |
| mamba_spatial | -5.99 | [-10.76, -1.20] | 0.0293 | 0.235 | 7/23 | -5.99 ± 2.62 (3) |
| mamba_spatiotemporal | -3.72 | [-8.71, +1.36] | 0.146 | 0.621 | 11/19 | -3.72 ± 3.48 (3) |
| mamba_spatiotemporal_flowin | -4.46 | [-9.57, +0.54] | 0.171 | 0.621 | 14/16 | -4.46 ± 1.24 (3) |
| mamba_tube | -6.40 | [-10.49, -2.13] | 0.00711 | 0.0711 | 7/23 | -6.40 ± 1.50 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_trajectory   source: xeval_davis17_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -20.45 * | [-24.59, -16.38] | 3.73e-09 | 5.22e-08 | 1/29 | -20.45 ± 1.28 (3) |
| conv_spatiotemporal | -20.43 * | [-24.91, -15.96] | 9.31e-09 | 1.21e-07 | 2/28 | -20.43 ± 1.13 (3) |
| conv_trajectory | -11.82 * | [-14.76, -8.83] | 1.02e-07 | 1.23e-06 | 3/27 | -11.82 ± 2.20 (3) |
| identity_spatiotemporal | -22.24 * | [-26.40, -17.94] | 1.86e-09 | 2.79e-08 | 0/30 | -22.24 ± 1.37 (3) |
| lti_spatiotemporal | -13.00 * | [-17.49, -8.64] | 4.42e-06 | 4.42e-05 | 4/26 | -13.00 ± 2.09 (3) |
| lti_trajectory | -1.94 | [-3.81, -0.17] | 0.105 | 0.133 | 13/17 | -1.94 ± 2.17 (3) |
| mamba_bidir | -5.24 | [-9.82, -0.94] | 0.0667 | 0.133 | 11/19 | -5.24 ± 3.01 (3) |
| mamba_dualraster | -9.56 * | [-14.40, -4.80] | 0.000555 | 0.00222 | 8/22 | -9.56 ± 3.33 (3) |
| mamba_dualtraj | +3.64 * | [+2.41, +4.89] | 5.97e-06 | 5.38e-05 | 26/4 | +3.64 ± 2.02 (3) |
| mamba_dualtube | -8.91 * | [-13.03, -4.88] | 0.000345 | 0.00172 | 8/22 | -8.91 ± 1.32 (3) |
| mamba_hstack | -10.23 * | [-14.92, -5.80] | 0.000111 | 0.000774 | 7/23 | -10.23 ± 1.79 (3) |
| mamba_spatial | -11.15 * | [-15.72, -6.64] | 7.91e-05 | 0.000633 | 5/25 | -11.15 ± 3.62 (3) |
| mamba_spatiotemporal | -9.27 * | [-13.97, -4.55] | 0.000872 | 0.00262 | 6/24 | -9.27 ± 4.41 (3) |
| mamba_spatiotemporal_flowin | -10.30 * | [-14.86, -6.02] | 0.000111 | 0.000774 | 6/24 | -10.30 ± 1.16 (3) |
| mamba_tube | -11.66 * | [-15.63, -7.80] | 3.24e-06 | 3.56e-05 | 4/26 | -11.66 ± 2.38 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_dualraster   source: xeval_davis17_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -10.34 * | [-13.44, -7.37] | 5.72e-07 | 8.58e-06 | 4/26 | -10.34 ± 2.24 (3) |
| conv_spatiotemporal | -10.35 * | [-13.55, -7.13] | 9.98e-07 | 1.3e-05 | 2/28 | -10.35 ± 2.12 (3) |
| conv_trajectory | -4.01 | [-9.00, +1.13] | 0.0667 | 0.333 | 9/21 | -4.01 ± 1.52 (3) |
| identity_spatiotemporal | -12.76 * | [-16.44, -9.22] | 5.72e-07 | 8.58e-06 | 2/28 | -12.76 ± 2.12 (3) |
| lti_spatiotemporal | -2.73 | [-4.76, -0.84] | 0.0208 | 0.188 | 9/21 | -2.73 ± 1.75 (3) |
| lti_trajectory | +6.25 | [+1.62, +11.16] | 0.0248 | 0.198 | 20/10 | +6.25 ± 2.09 (3) |
| mamba_bidir | +4.18 * | [+1.98, +6.44] | 0.00172 | 0.0189 | 21/9 | +4.18 ± 0.59 (3) |
| mamba_dualtraj | +11.00 * | [+6.12, +15.98] | 0.000232 | 0.00278 | 24/6 | +11.00 ± 1.09 (3) |
| mamba_dualtube | +0.43 | [-1.40, +2.31] | 0.746 | 1 | 15/15 | +0.43 ± 2.39 (3) |
| mamba_hstack | -0.76 | [-2.11, +0.63] | 0.318 | 1 | 13/17 | -0.76 ± 1.95 (3) |
| mamba_spatial | -1.63 | [-3.13, -0.15] | 0.0523 | 0.314 | 10/20 | -1.63 ± 0.39 (3) |
| mamba_spatiotemporal | +0.44 | [-0.80, +1.66] | 0.309 | 1 | 19/11 | +0.44 ± 1.18 (3) |
| mamba_spatiotemporal_flowin | -0.44 | [-3.30, +2.52] | 0.452 | 1 | 12/18 | -0.44 ± 2.37 (3) |
| mamba_trajectory | +6.94 | [+2.25, +11.88] | 0.0175 | 0.175 | 22/8 | +6.94 ± 3.31 (3) |
| mamba_tube | -2.09 | [-4.08, -0.06] | 0.0277 | 0.198 | 10/20 | -2.09 ± 1.49 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_dualraster   source: xeval_davis17_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -9.79 * | [-13.43, -6.28] | 1.4e-05 | 0.000196 | 5/25 | -9.79 ± 2.35 (3) |
| conv_spatiotemporal | -9.83 * | [-13.48, -6.14] | 1.4e-05 | 0.000196 | 4/26 | -9.83 ± 1.95 (3) |
| conv_trajectory | -5.76 | [-11.44, -0.01] | 0.0427 | 0.384 | 10/20 | -5.76 ± 1.98 (3) |
| identity_spatiotemporal | -12.83 * | [-16.89, -8.70] | 1.68e-06 | 2.53e-05 | 3/27 | -12.83 ± 2.26 (3) |
| lti_spatiotemporal | -2.02 | [-4.34, +0.15] | 0.158 | 0.79 | 13/17 | -2.02 ± 1.66 (3) |
| lti_trajectory | +4.89 | [+0.07, +9.93] | 0.0879 | 0.616 | 18/12 | +4.89 ± 2.27 (3) |
| mamba_bidir | +4.05 * | [+1.82, +6.27] | 0.00277 | 0.0304 | 23/7 | +4.05 ± 1.17 (3) |
| mamba_dualtraj | +8.81 * | [+3.78, +13.65] | 0.00158 | 0.019 | 24/6 | +8.81 ± 0.59 (3) |
| mamba_dualtube | +0.21 | [-1.85, +2.34] | 0.808 | 1 | 15/15 | +0.21 ± 2.64 (3) |
| mamba_hstack | -0.85 | [-2.41, +0.70] | 0.465 | 1 | 15/15 | -0.85 ± 2.36 (3) |
| mamba_spatial | -1.68 | [-3.12, -0.17] | 0.0327 | 0.327 | 11/19 | -1.68 ± 0.68 (3) |
| mamba_spatiotemporal | +0.59 | [-0.86, +1.97] | 0.229 | 0.914 | 20/10 | +0.59 ± 1.35 (3) |
| mamba_spatiotemporal_flowin | -0.14 | [-3.10, +2.92] | 0.871 | 1 | 14/16 | -0.14 ± 2.34 (3) |
| mamba_trajectory | +4.32 | [-0.74, +9.45] | 0.1 | 0.616 | 19/11 | +4.32 ± 3.28 (3) |
| mamba_tube | -2.08 | [-4.23, +0.00] | 0.0427 | 0.384 | 9/21 | -2.08 ± 1.95 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_dualraster   source: xeval_davis17_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -10.89 * | [-13.94, -7.99] | 8.01e-08 | 1.2e-06 | 2/28 | -10.89 ± 2.13 (3) |
| conv_spatiotemporal | -10.87 * | [-14.08, -7.68] | 8.33e-07 | 1.08e-05 | 2/28 | -10.87 ± 2.29 (3) |
| conv_trajectory | -2.26 | [-6.92, +2.56] | 0.164 | 0.985 | 10/20 | -2.26 ± 1.15 (3) |
| identity_spatiotemporal | -12.69 * | [-16.11, -9.32] | 3.86e-07 | 5.4e-06 | 2/28 | -12.69 ± 2.00 (3) |
| lti_spatiotemporal | -3.45 * | [-5.40, -1.64] | 0.00172 | 0.0155 | 8/22 | -3.45 ± 1.88 (3) |
| lti_trajectory | +7.62 * | [+2.89, +12.46] | 0.00403 | 0.0323 | 24/6 | +7.62 ± 2.07 (3) |
| mamba_bidir | +4.31 * | [+2.01, +6.66] | 0.00134 | 0.0134 | 21/9 | +4.31 ± 0.34 (3) |
| mamba_dualtraj | +13.20 * | [+8.32, +18.29] | 3.9e-05 | 0.000468 | 24/6 | +13.20 ± 1.62 (3) |
| mamba_dualtube | +0.64 | [-1.23, +2.51] | 0.598 | 1 | 17/13 | +0.64 ± 2.13 (3) |
| mamba_hstack | -0.67 | [-1.97, +0.68] | 0.382 | 1 | 14/16 | -0.67 ± 1.54 (3) |
| mamba_spatial | -1.59 | [-3.34, +0.10] | 0.177 | 0.985 | 14/16 | -1.59 ± 0.57 (3) |
| mamba_spatiotemporal | +0.29 | [-0.93, +1.47] | 0.404 | 1 | 19/11 | +0.29 ± 1.28 (3) |
| mamba_spatiotemporal_flowin | -0.74 | [-3.52, +2.19] | 0.328 | 1 | 13/17 | -0.74 ± 2.39 (3) |
| mamba_trajectory | +9.56 * | [+4.78, +14.35] | 0.000555 | 0.0061 | 22/8 | +9.56 ± 3.33 (3) |
| mamba_tube | -2.10 | [-4.16, +0.01] | 0.0293 | 0.205 | 8/22 | -2.10 ± 1.04 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir   source: xeval_davis17_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -14.52 * | [-17.54, -11.57] | 1.86e-09 | 2.79e-08 | 0/30 | -14.52 ± 1.92 (3) |
| conv_spatiotemporal | -14.53 * | [-17.54, -11.57] | 9.31e-09 | 1.21e-07 | 1/29 | -14.53 ± 1.84 (3) |
| conv_trajectory | -8.20 * | [-12.99, -3.34] | 0.00237 | 0.0118 | 7/23 | -8.20 ± 1.11 (3) |
| identity_spatiotemporal | -16.94 * | [-20.36, -13.47] | 5.59e-09 | 7.82e-08 | 1/29 | -16.94 ± 1.77 (3) |
| lti_spatiotemporal | -6.92 * | [-8.95, -4.83] | 1.68e-06 | 2.02e-05 | 5/25 | -6.92 ± 1.31 (3) |
| lti_trajectory | +2.07 | [-2.18, +6.38] | 0.529 | 0.832 | 16/14 | +2.07 ± 2.11 (3) |
| mamba_dualraster | -4.18 * | [-6.39, -1.97] | 0.00172 | 0.0111 | 9/21 | -4.18 ± 0.59 (3) |
| mamba_dualtraj | +6.82 * | [+2.26, +11.49] | 0.012 | 0.0361 | 22/8 | +6.82 ± 1.18 (3) |
| mamba_dualtube | -3.75 * | [-5.93, -1.36] | 0.00104 | 0.00831 | 5/25 | -3.75 ± 2.03 (3) |
| mamba_hstack | -4.94 * | [-7.29, -2.51] | 0.000555 | 0.00499 | 5/25 | -4.94 ± 1.74 (3) |
| mamba_spatial | -5.81 * | [-8.08, -3.66] | 1.82e-05 | 0.000201 | 5/25 | -5.81 ± 0.21 (3) |
| mamba_spatiotemporal | -3.74 * | [-5.77, -1.65] | 0.00158 | 0.0111 | 7/23 | -3.74 ± 0.96 (3) |
| mamba_spatiotemporal_flowin | -4.62 * | [-7.53, -1.69] | 0.00322 | 0.0129 | 7/23 | -4.62 ± 2.28 (3) |
| mamba_trajectory | +2.76 | [-1.87, +7.49] | 0.416 | 0.832 | 17/13 | +2.76 ± 3.05 (3) |
| mamba_tube | -6.27 * | [-8.81, -3.86] | 3.9e-05 | 0.00039 | 5/25 | -6.27 ± 1.47 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir   source: xeval_davis17_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -13.83 * | [-17.25, -10.51] | 1.86e-08 | 2.42e-07 | 2/28 | -13.83 ± 2.17 (3) |
| conv_spatiotemporal | -13.88 * | [-17.02, -10.81] | 1.3e-08 | 1.83e-07 | 2/28 | -13.88 ± 1.97 (3) |
| conv_trajectory | -9.81 * | [-14.96, -4.47] | 0.00158 | 0.0111 | 7/23 | -9.81 ± 1.39 (3) |
| identity_spatiotemporal | -16.88 * | [-20.43, -13.38] | 9.31e-09 | 1.4e-07 | 1/29 | -16.88 ± 1.91 (3) |
| lti_spatiotemporal | -6.07 * | [-8.31, -3.66] | 6.29e-05 | 0.000754 | 4/26 | -6.07 ± 1.51 (3) |
| lti_trajectory | +0.84 | [-3.65, +5.43] | 0.871 | 1 | 15/15 | +0.84 ± 2.48 (3) |
| mamba_dualraster | -4.05 * | [-6.33, -1.85] | 0.00277 | 0.0166 | 7/23 | -4.05 ± 1.17 (3) |
| mamba_dualtraj | +4.77 | [-0.08, +9.61] | 0.0767 | 0.23 | 21/9 | +4.77 ± 1.28 (3) |
| mamba_dualtube | -3.84 * | [-6.16, -1.30] | 0.000798 | 0.00718 | 6/24 | -3.84 ± 2.34 (3) |
| mamba_hstack | -4.90 * | [-7.36, -2.30] | 0.000952 | 0.00761 | 5/25 | -4.90 ± 2.37 (3) |
| mamba_spatial | -5.72 * | [-8.18, -3.39] | 8.86e-05 | 0.000974 | 6/24 | -5.72 ± 1.08 (3) |
| mamba_spatiotemporal | -3.45 * | [-5.58, -1.24] | 0.00322 | 0.0166 | 8/22 | -3.45 ± 0.33 (3) |
| mamba_spatiotemporal_flowin | -4.18 * | [-7.10, -1.18] | 0.00761 | 0.0304 | 8/22 | -4.18 ± 2.64 (3) |
| mamba_trajectory | +0.27 | [-4.68, +5.41] | 0.952 | 1 | 14/16 | +0.27 ± 3.18 (3) |
| mamba_tube | -6.13 * | [-8.63, -3.58] | 8.86e-05 | 0.000974 | 6/24 | -6.13 ± 2.28 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir   source: xeval_davis17_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -15.21 * | [-18.51, -12.22] | 1.86e-09 | 2.79e-08 | 0/30 | -15.21 ± 1.84 (3) |
| conv_spatiotemporal | -15.18 * | [-18.46, -11.98] | 9.31e-09 | 1.21e-07 | 1/29 | -15.18 ± 1.99 (3) |
| conv_trajectory | -6.58 * | [-11.44, -1.67] | 0.00761 | 0.0228 | 9/21 | -6.58 ± 0.85 (3) |
| identity_spatiotemporal | -17.00 * | [-20.72, -13.45] | 1.86e-09 | 2.79e-08 | 0/30 | -17.00 ± 1.70 (3) |
| lti_spatiotemporal | -7.76 * | [-9.82, -5.68] | 6.15e-08 | 7.38e-07 | 3/27 | -7.76 ± 1.69 (3) |
| lti_trajectory | +3.31 | [-0.80, +7.67] | 0.237 | 0.237 | 18/12 | +3.31 ± 1.76 (3) |
| mamba_dualraster | -4.31 * | [-6.77, -2.02] | 0.00134 | 0.00938 | 9/21 | -4.31 ± 0.34 (3) |
| mamba_dualtraj | +8.88 * | [+4.32, +13.67] | 0.000798 | 0.00638 | 24/6 | +8.88 ± 1.28 (3) |
| mamba_dualtube | -3.67 * | [-5.96, -1.22] | 0.00134 | 0.00938 | 6/24 | -3.67 ± 1.84 (3) |
| mamba_hstack | -4.98 * | [-7.37, -2.59] | 0.000256 | 0.00231 | 4/26 | -4.98 ± 1.22 (3) |
| mamba_spatial | -5.90 * | [-8.15, -3.71] | 2.08e-05 | 0.000229 | 4/26 | -5.90 ± 0.84 (3) |
| mamba_spatiotemporal | -4.02 * | [-6.15, -1.96] | 0.00146 | 0.00938 | 8/22 | -4.02 ± 1.60 (3) |
| mamba_spatiotemporal_flowin | -5.06 * | [-8.06, -2.13] | 0.00172 | 0.00938 | 7/23 | -5.06 ± 2.05 (3) |
| mamba_trajectory | +5.24 | [+0.87, +9.88] | 0.0667 | 0.133 | 19/11 | +5.24 ± 3.01 (3) |
| mamba_tube | -6.42 * | [-9.11, -3.81] | 6.29e-05 | 0.000629 | 5/25 | -6.42 ± 0.70 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal_resnet18   source: xeval_davis17_w4   metric: auto   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_bidir_resnet18 | +1.17 | [+0.24, +2.16] | 0.0606 | 0.0994 | 20/10 | +1.17 ± 0.39 (3) |
| mamba_dualtraj_resnet18 | +1.92 * | [+1.08, +2.79] | 7.06e-05 | 0.000212 | 24/6 | +1.92 ± 0.38 (3) |
| mamba_trajectory_resnet18 | +1.17 | [+0.17, +2.25] | 0.0497 | 0.0994 | 19/11 | +1.17 ± 0.11 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal_resnet18   source: xeval_davis17_w4   metric: J   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_bidir_resnet18 | +1.00 | [-0.02, +2.14] | 0.191 | 0.368 | 17/13 | +1.00 ± 0.45 (3) |
| mamba_dualtraj_resnet18 | +1.60 * | [+0.63, +2.63] | 0.00186 | 0.00559 | 23/7 | +1.60 ± 0.57 (3) |
| mamba_trajectory_resnet18 | +1.00 | [-0.12, +2.21] | 0.184 | 0.368 | 17/13 | +1.00 ± 0.40 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal_resnet18   source: xeval_davis17_w4   metric: F   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_bidir_resnet18 | +1.34 * | [+0.45, +2.25] | 0.00761 | 0.0152 | 21/9 | +1.34 ± 0.40 (3) |
| mamba_dualtraj_resnet18 | +2.23 * | [+1.36, +3.19] | 2.69e-05 | 8.07e-05 | 26/4 | +2.23 ± 0.40 (3) |
| mamba_trajectory_resnet18 | +1.34 * | [+0.26, +2.47] | 0.031 | 0.031 | 21/9 | +1.34 ± 0.20 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir_resnet18   source: xeval_davis17_w4   metric: auto   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_dualtraj_resnet18 | +0.75 | [-0.27, +1.82] | 0.382 | 0.764 | 17/13 | +0.75 ± 0.12 (3) |
| mamba_spatiotemporal_resnet18 | -1.17 | [-2.16, -0.24] | 0.0606 | 0.182 | 10/20 | -1.17 ± 0.39 (3) |
| mamba_trajectory_resnet18 | +0.00 | [-1.15, +1.14] | 0.839 | 0.839 | 15/15 | +0.00 ± 0.49 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir_resnet18   source: xeval_davis17_w4   metric: J   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_dualtraj_resnet18 | +0.60 | [-0.54, +1.86] | 0.626 | 1 | 16/14 | +0.60 ± 0.14 (3) |
| mamba_spatiotemporal_resnet18 | -1.00 | [-2.14, +0.04] | 0.191 | 0.573 | 13/17 | -1.00 ± 0.45 (3) |
| mamba_trajectory_resnet18 | -0.00 | [-1.28, +1.26] | 0.7 | 1 | 13/17 | -0.00 ± 0.67 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir_resnet18   source: xeval_davis17_w4   metric: F   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_dualtraj_resnet18 | +0.89 | [-0.11, +1.96] | 0.205 | 0.411 | 18/12 | +0.89 ± 0.26 (3) |
| mamba_spatiotemporal_resnet18 | -1.34 * | [-2.25, -0.43] | 0.00761 | 0.0228 | 9/21 | -1.34 ± 0.40 (3) |
| mamba_trajectory_resnet18 | +0.01 | [-1.15, +1.18] | 0.984 | 0.984 | 16/14 | +0.01 ± 0.32 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal   source: xeval_davis17new_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -14.10 * | [-19.11, -8.94] | 0.00195 | 0.0293 | 0/10 | -14.10 ± 1.97 (3) |
| conv_spatiotemporal | -12.45 | [-18.54, -6.79] | 0.00391 | 0.0508 | 1/9 | -12.45 ± 1.09 (3) |
| conv_trajectory | -13.20 | [-20.13, -6.47] | 0.00391 | 0.0508 | 1/9 | -13.20 ± 1.55 (3) |
| identity_spatiotemporal | -15.85 * | [-22.14, -9.70] | 0.00195 | 0.0293 | 0/10 | -15.85 ± 1.43 (3) |
| lti_spatiotemporal | -5.25 | [-10.02, -1.34] | 0.0488 | 0.488 | 3/7 | -5.25 ± 1.54 (3) |
| lti_trajectory | -2.81 | [-9.59, +2.98] | 0.695 | 1 | 5/5 | -2.81 ± 1.45 (3) |
| mamba_bidir | +1.67 | [-1.77, +5.15] | 0.492 | 1 | 7/3 | +1.67 ± 1.77 (3) |
| mamba_dualraster | -0.30 | [-1.60, +0.97] | 0.922 | 1 | 5/5 | -0.30 ± 1.43 (3) |
| mamba_dualtraj | +1.03 | [-5.67, +7.65] | 0.695 | 1 | 6/4 | +1.03 ± 1.53 (3) |
| mamba_dualtube | -0.66 | [-4.36, +3.40] | 0.625 | 1 | 4/6 | -0.66 ± 1.46 (3) |
| mamba_hstack | -1.75 | [-4.94, +1.28] | 0.0645 | 0.58 | 1/9 | -1.75 ± 1.85 (3) |
| mamba_spatial | -1.98 | [-3.43, -0.51] | 0.0371 | 0.408 | 2/8 | -1.98 ± 1.11 (3) |
| mamba_spatiotemporal_flowin | -2.64 | [-5.97, +0.53] | 0.322 | 1 | 4/6 | -2.64 ± 2.01 (3) |
| mamba_trajectory | -2.53 | [-8.37, +2.94] | 0.695 | 1 | 5/5 | -2.53 ± 3.27 (3) |
| mamba_tube | -4.94 | [-9.49, -0.89] | 0.084 | 0.672 | 3/7 | -4.94 ± 2.84 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal   source: xeval_davis17new_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -11.56 | [-17.94, -4.88] | 0.0195 | 0.254 | 2/8 | -11.56 ± 1.77 (3) |
| conv_spatiotemporal | -11.49 | [-18.45, -4.40] | 0.0273 | 0.328 | 1/9 | -11.49 ± 0.69 (3) |
| conv_trajectory | -15.26 | [-24.24, -6.93] | 0.00586 | 0.0879 | 1/9 | -15.26 ± 1.67 (3) |
| identity_spatiotemporal | -15.28 | [-21.71, -8.25] | 0.00586 | 0.0879 | 1/9 | -15.28 ± 1.45 (3) |
| lti_spatiotemporal | -4.71 | [-10.60, +0.32] | 0.232 | 1 | 3/7 | -4.71 ± 0.81 (3) |
| lti_trajectory | -3.33 | [-10.43, +3.44] | 0.375 | 1 | 4/6 | -3.33 ± 1.40 (3) |
| mamba_bidir | +1.60 | [-2.00, +5.29] | 0.432 | 1 | 7/3 | +1.60 ± 1.74 (3) |
| mamba_dualraster | -0.71 | [-2.45, +1.04] | 0.492 | 1 | 4/6 | -0.71 ± 2.24 (3) |
| mamba_dualtraj | -0.80 | [-8.22, +5.97] | 0.922 | 1 | 5/5 | -0.80 ± 3.17 (3) |
| mamba_dualtube | -1.36 | [-5.56, +3.23] | 0.432 | 1 | 4/6 | -1.36 ± 0.81 (3) |
| mamba_hstack | -2.32 | [-5.97, +1.10] | 0.0645 | 0.709 | 1/9 | -2.32 ± 1.18 (3) |
| mamba_spatial | -2.54 | [-4.91, -0.29] | 0.084 | 0.84 | 3/7 | -2.54 ± 0.99 (3) |
| mamba_spatiotemporal_flowin | -2.08 | [-5.90, +1.58] | 0.557 | 1 | 4/6 | -2.08 ± 1.43 (3) |
| mamba_trajectory | -4.97 | [-11.03, +0.67] | 0.232 | 1 | 4/6 | -4.97 ± 2.60 (3) |
| mamba_tube | -5.20 | [-10.51, -0.81] | 0.105 | 0.949 | 4/6 | -5.20 ± 3.02 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal   source: xeval_davis17new_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -16.64 * | [-20.79, -12.55] | 0.00195 | 0.0293 | 0/10 | -16.64 ± 2.19 (3) |
| conv_spatiotemporal | -13.42 * | [-19.49, -8.24] | 0.00195 | 0.0293 | 0/10 | -13.42 ± 2.85 (3) |
| conv_trajectory | -11.13 * | [-17.37, -5.61] | 0.00195 | 0.0293 | 0/10 | -11.13 ± 1.75 (3) |
| identity_spatiotemporal | -16.42 * | [-23.22, -10.39] | 0.00195 | 0.0293 | 0/10 | -16.42 ± 1.59 (3) |
| lti_spatiotemporal | -5.79 * | [-9.39, -2.70] | 0.00195 | 0.0293 | 0/10 | -5.79 ± 3.15 (3) |
| lti_trajectory | -2.29 | [-8.89, +3.00] | 1 | 1 | 6/4 | -2.29 ± 1.76 (3) |
| mamba_bidir | +1.74 | [-1.71, +5.31] | 0.322 | 1 | 7/3 | +1.74 ± 2.10 (3) |
| mamba_dualraster | +0.11 | [-1.20, +1.57] | 0.922 | 1 | 3/7 | +0.11 ± 0.70 (3) |
| mamba_dualtraj | +2.85 | [-3.69, +9.22] | 0.432 | 1 | 7/3 | +2.85 ± 0.91 (3) |
| mamba_dualtube | +0.03 | [-3.44, +3.81] | 0.846 | 1 | 5/5 | +0.03 ± 2.21 (3) |
| mamba_hstack | -1.18 | [-4.00, +1.29] | 0.193 | 1 | 3/7 | -1.18 ± 2.53 (3) |
| mamba_spatial | -1.41 | [-2.53, -0.15] | 0.084 | 0.84 | 3/7 | -1.41 ± 1.43 (3) |
| mamba_spatiotemporal_flowin | -3.19 | [-6.17, -0.13] | 0.105 | 0.949 | 2/8 | -3.19 ± 2.79 (3) |
| mamba_trajectory | -0.09 | [-5.68, +5.19] | 0.846 | 1 | 7/3 | -0.09 ± 3.96 (3) |
| mamba_tube | -4.67 | [-8.83, -0.60] | 0.105 | 0.949 | 3/7 | -4.67 ± 2.67 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_tube   source: xeval_davis17new_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -9.16 * | [-14.24, -4.97] | 0.00195 | 0.0293 | 0/10 | -9.16 ± 2.81 (3) |
| conv_spatiotemporal | -7.52 | [-14.90, -0.79] | 0.232 | 1 | 3/7 | -7.52 ± 2.11 (3) |
| conv_trajectory | -8.26 | [-14.81, -2.70] | 0.0195 | 0.254 | 1/9 | -8.26 ± 1.31 (3) |
| identity_spatiotemporal | -10.91 | [-18.05, -4.44] | 0.00977 | 0.137 | 2/8 | -10.91 ± 1.92 (3) |
| lti_spatiotemporal | -0.32 | [-5.38, +4.37] | 1 | 1 | 4/6 | -0.32 ± 1.74 (3) |
| lti_trajectory | +2.12 | [-2.28, +7.46] | 0.77 | 1 | 6/4 | +2.12 ± 3.89 (3) |
| mamba_bidir | +6.60 | [+1.24, +12.19] | 0.0645 | 0.709 | 8/2 | +6.60 ± 4.60 (3) |
| mamba_dualraster | +4.64 | [+1.12, +8.50] | 0.0488 | 0.586 | 7/3 | +4.64 ± 4.27 (3) |
| mamba_dualtraj | +5.96 | [-0.12, +11.94] | 0.16 | 1 | 6/4 | +5.96 ± 3.37 (3) |
| mamba_dualtube | +4.27 | [+0.78, +7.64] | 0.0645 | 0.709 | 7/3 | +4.27 ± 1.99 (3) |
| mamba_hstack | +3.19 | [+0.45, +6.09] | 0.084 | 0.756 | 7/3 | +3.19 ± 1.01 (3) |
| mamba_spatial | +2.96 | [-0.53, +6.98] | 0.275 | 1 | 7/3 | +2.96 ± 2.11 (3) |
| mamba_spatiotemporal | +4.94 | [+0.79, +9.40] | 0.084 | 0.756 | 7/3 | +4.94 ± 2.84 (3) |
| mamba_spatiotemporal_flowin | +2.30 | [-0.16, +4.66] | 0.16 | 1 | 7/3 | +2.30 ± 2.68 (3) |
| mamba_trajectory | +2.41 | [-2.38, +6.93] | 0.375 | 1 | 6/4 | +2.41 ± 2.59 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_tube   source: xeval_davis17new_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -6.36 | [-12.29, -1.41] | 0.0488 | 0.635 | 2/8 | -6.36 ± 3.25 (3) |
| conv_spatiotemporal | -6.29 | [-13.49, +0.59] | 0.232 | 1 | 3/7 | -6.29 ± 3.65 (3) |
| conv_trajectory | -10.06 | [-17.51, -2.77] | 0.0273 | 0.41 | 1/9 | -10.06 ± 1.51 (3) |
| identity_spatiotemporal | -10.08 | [-17.29, -3.35] | 0.0371 | 0.52 | 2/8 | -10.08 ± 1.75 (3) |
| lti_spatiotemporal | +0.49 | [-4.57, +5.77] | 0.922 | 1 | 5/5 | +0.49 ± 3.53 (3) |
| lti_trajectory | +1.87 | [-3.15, +8.31] | 0.77 | 1 | 6/4 | +1.87 ± 4.34 (3) |
| mamba_bidir | +6.79 | [+0.76, +12.81] | 0.084 | 0.84 | 8/2 | +6.79 ± 4.69 (3) |
| mamba_dualraster | +4.49 | [+0.90, +8.83] | 0.0488 | 0.635 | 8/2 | +4.49 ± 5.22 (3) |
| mamba_dualtraj | +4.40 | [-1.71, +10.79] | 0.322 | 1 | 6/4 | +4.40 ± 5.05 (3) |
| mamba_dualtube | +3.84 | [-0.69, +8.26] | 0.232 | 1 | 7/3 | +3.84 ± 2.29 (3) |
| mamba_hstack | +2.88 | [-0.62, +6.41] | 0.232 | 1 | 7/3 | +2.88 ± 1.84 (3) |
| mamba_spatial | +2.66 | [-1.52, +7.47] | 0.625 | 1 | 5/5 | +2.66 ± 2.87 (3) |
| mamba_spatiotemporal | +5.20 | [+0.86, +10.46] | 0.105 | 0.949 | 6/4 | +5.20 ± 3.02 (3) |
| mamba_spatiotemporal_flowin | +3.12 | [+0.34, +5.85] | 0.0645 | 0.709 | 7/3 | +3.12 ± 3.40 (3) |
| mamba_trajectory | +0.23 | [-4.03, +4.30] | 1 | 1 | 6/4 | +0.23 ± 2.72 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_tube   source: xeval_davis17new_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -11.96 * | [-16.69, -8.22] | 0.00195 | 0.0293 | 0/10 | -11.96 ± 2.40 (3) |
| conv_spatiotemporal | -8.75 | [-16.79, -1.94] | 0.105 | 0.756 | 4/6 | -8.75 ± 1.49 (3) |
| conv_trajectory | -6.46 | [-12.97, -1.63] | 0.0195 | 0.254 | 1/9 | -6.46 ± 1.32 (3) |
| identity_spatiotemporal | -11.75 | [-19.48, -5.22] | 0.00391 | 0.0547 | 1/9 | -11.75 ± 2.11 (3) |
| lti_spatiotemporal | -1.12 | [-6.16, +3.44] | 0.922 | 1 | 6/4 | -1.12 ± 0.81 (3) |
| lti_trajectory | +2.38 | [-2.52, +7.26] | 0.492 | 1 | 6/4 | +2.38 ± 3.50 (3) |
| mamba_bidir | +6.41 | [+0.71, +12.02] | 0.084 | 0.756 | 8/2 | +6.41 ± 4.59 (3) |
| mamba_dualraster | +4.78 | [+0.78, +8.93] | 0.084 | 0.756 | 8/2 | +4.78 ± 3.32 (3) |
| mamba_dualtraj | +7.52 | [+0.88, +13.77] | 0.0371 | 0.371 | 9/1 | +7.52 ± 1.79 (3) |
| mamba_dualtube | +4.70 | [+1.91, +7.51] | 0.0273 | 0.328 | 7/3 | +4.70 ± 1.95 (3) |
| mamba_hstack | +3.49 | [+1.02, +6.32] | 0.0273 | 0.328 | 8/2 | +3.49 ± 0.52 (3) |
| mamba_spatial | +3.26 | [-0.04, +6.72] | 0.105 | 0.756 | 8/2 | +3.26 ± 1.37 (3) |
| mamba_spatiotemporal | +4.67 | [+0.58, +8.90] | 0.105 | 0.756 | 7/3 | +4.67 ± 2.67 (3) |
| mamba_spatiotemporal_flowin | +1.48 | [-0.92, +3.88] | 0.432 | 1 | 5/5 | +1.48 ± 2.23 (3) |
| mamba_trajectory | +4.59 | [-1.07, +9.90] | 0.084 | 0.756 | 8/2 | +4.59 ± 2.70 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: conv_trajectory   source: xeval_davis17new_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -0.90 | [-5.48, +3.55] | 0.77 | 1 | 4/6 | -0.90 ± 1.89 (3) |
| conv_spatiotemporal | +0.74 | [-5.68, +7.52] | 0.922 | 1 | 5/5 | +0.74 ± 0.89 (3) |
| identity_spatiotemporal | -2.65 | [-8.42, +3.04] | 0.432 | 1 | 3/7 | -2.65 ± 0.85 (3) |
| lti_spatiotemporal | +7.95 | [+1.40, +15.08] | 0.0645 | 0.258 | 8/2 | +7.95 ± 0.72 (3) |
| lti_trajectory | +10.39 | [+5.02, +16.15] | 0.00391 | 0.0547 | 9/1 | +10.39 ± 2.62 (3) |
| mamba_bidir | +14.87 | [+7.43, +22.47] | 0.00977 | 0.0977 | 9/1 | +14.87 ± 3.30 (3) |
| mamba_dualraster | +12.90 * | [+6.27, +20.21] | 0.00195 | 0.0293 | 10/0 | +12.90 ± 2.98 (3) |
| mamba_dualtraj | +14.22 | [+7.41, +21.06] | 0.00977 | 0.0977 | 9/1 | +14.22 ± 2.38 (3) |
| mamba_dualtube | +12.53 | [+6.51, +18.70] | 0.00977 | 0.0977 | 9/1 | +12.53 ± 0.94 (3) |
| mamba_hstack | +11.45 | [+4.94, +18.53] | 0.00586 | 0.0703 | 9/1 | +11.45 ± 0.42 (3) |
| mamba_spatial | +11.22 | [+4.29, +18.67] | 0.0137 | 0.0977 | 8/2 | +11.22 ± 0.90 (3) |
| mamba_spatiotemporal | +13.20 | [+6.51, +20.13] | 0.00391 | 0.0547 | 9/1 | +13.20 ± 1.55 (3) |
| mamba_spatiotemporal_flowin | +10.56 | [+4.52, +16.85] | 0.0195 | 0.117 | 8/2 | +10.56 ± 1.81 (3) |
| mamba_trajectory | +10.67 | [+5.34, +16.56] | 0.00586 | 0.0703 | 9/1 | +10.67 ± 2.43 (3) |
| mamba_tube | +8.26 | [+2.64, +14.76] | 0.0195 | 0.117 | 9/1 | +8.26 ± 1.31 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: conv_trajectory   source: xeval_davis17new_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | +3.70 | [-3.15, +10.69] | 0.375 | 1 | 7/3 | +3.70 ± 2.60 (3) |
| conv_spatiotemporal | +3.77 | [-4.23, +12.81] | 0.695 | 1 | 5/5 | +3.77 ± 2.22 (3) |
| identity_spatiotemporal | -0.01 | [-7.32, +7.75] | 0.846 | 1 | 4/6 | -0.01 ± 1.04 (3) |
| lti_spatiotemporal | +10.55 | [+3.11, +19.01] | 0.0273 | 0.195 | 9/1 | +10.55 ± 2.35 (3) |
| lti_trajectory | +11.93 * | [+6.44, +17.97] | 0.00195 | 0.0293 | 10/0 | +11.93 ± 3.06 (3) |
| mamba_bidir | +16.86 | [+8.10, +25.52] | 0.00977 | 0.127 | 9/1 | +16.86 ± 3.22 (3) |
| mamba_dualraster | +14.56 | [+5.96, +23.18] | 0.0137 | 0.164 | 8/2 | +14.56 ± 3.77 (3) |
| mamba_dualtraj | +14.46 | [+6.37, +22.36] | 0.0195 | 0.195 | 8/2 | +14.46 ± 3.64 (3) |
| mamba_dualtube | +13.90 | [+6.34, +21.29] | 0.0137 | 0.164 | 9/1 | +13.90 ± 1.15 (3) |
| mamba_hstack | +12.95 | [+4.24, +21.77] | 0.0645 | 0.322 | 7/3 | +12.95 ± 0.69 (3) |
| mamba_spatial | +12.72 | [+3.40, +21.96] | 0.0645 | 0.322 | 8/2 | +12.72 ± 1.93 (3) |
| mamba_spatiotemporal | +15.26 | [+6.71, +24.14] | 0.00586 | 0.082 | 9/1 | +15.26 ± 1.67 (3) |
| mamba_spatiotemporal_flowin | +13.18 | [+5.36, +20.74] | 0.0195 | 0.195 | 8/2 | +13.18 ± 2.54 (3) |
| mamba_trajectory | +10.30 | [+3.67, +17.43] | 0.0195 | 0.195 | 8/2 | +10.30 ± 2.69 (3) |
| mamba_tube | +10.06 | [+2.73, +17.67] | 0.0273 | 0.195 | 9/1 | +10.06 ± 1.51 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: conv_trajectory   source: xeval_davis17new_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -5.50 | [-8.42, -2.51] | 0.00977 | 0.0781 | 1/9 | -5.50 ± 1.18 (3) |
| conv_spatiotemporal | -2.28 | [-7.97, +2.94] | 0.625 | 0.625 | 4/6 | -2.28 ± 1.13 (3) |
| identity_spatiotemporal | -5.29 | [-10.51, -0.92] | 0.0645 | 0.193 | 3/7 | -5.29 ± 0.79 (3) |
| lti_spatiotemporal | +5.35 | [-0.78, +11.60] | 0.16 | 0.32 | 7/3 | +5.35 ± 1.49 (3) |
| lti_trajectory | +8.84 | [+2.10, +15.18] | 0.0371 | 0.148 | 9/1 | +8.84 ± 2.18 (3) |
| mamba_bidir | +12.87 | [+5.56, +20.62] | 0.0137 | 0.082 | 8/2 | +12.87 ± 3.38 (3) |
| mamba_dualraster | +11.25 * | [+5.68, +17.84] | 0.00195 | 0.0293 | 10/0 | +11.25 ± 2.27 (3) |
| mamba_dualtraj | +13.99 | [+7.65, +20.35] | 0.00586 | 0.0586 | 9/1 | +13.99 ± 1.17 (3) |
| mamba_dualtube | +11.17 * | [+5.74, +17.50] | 0.00195 | 0.0293 | 10/0 | +11.17 ± 0.83 (3) |
| mamba_hstack | +9.95 * | [+4.48, +16.32] | 0.00391 | 0.043 | 9/1 | +9.95 ± 1.53 (3) |
| mamba_spatial | +9.72 * | [+4.35, +16.51] | 0.00195 | 0.0293 | 10/0 | +9.72 ± 0.40 (3) |
| mamba_spatiotemporal | +11.13 * | [+5.71, +17.31] | 0.00195 | 0.0293 | 10/0 | +11.13 ± 1.75 (3) |
| mamba_spatiotemporal_flowin | +7.94 | [+2.97, +13.83] | 0.00977 | 0.0781 | 8/2 | +7.94 ± 1.35 (3) |
| mamba_trajectory | +11.05 | [+5.75, +16.80] | 0.00586 | 0.0586 | 9/1 | +11.05 ± 2.35 (3) |
| mamba_tube | +6.46 | [+1.67, +13.22] | 0.0195 | 0.0977 | 9/1 | +6.46 ± 1.32 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: lti_trajectory   source: xeval_davis17new_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -11.29 | [-17.47, -5.76] | 0.00391 | 0.0586 | 1/9 | -11.29 ± 1.71 (3) |
| conv_spatiotemporal | -9.64 | [-16.99, -2.51] | 0.0371 | 0.445 | 2/8 | -9.64 ± 1.78 (3) |
| conv_trajectory | -10.39 | [-16.17, -4.96] | 0.00391 | 0.0586 | 1/9 | -10.39 ± 2.62 (3) |
| identity_spatiotemporal | -13.04 | [-20.96, -5.41] | 0.0137 | 0.178 | 1/9 | -13.04 ± 2.02 (3) |
| lti_spatiotemporal | -2.44 | [-6.80, +2.73] | 0.16 | 1 | 3/7 | -2.44 ± 2.20 (3) |
| mamba_bidir | +4.48 | [-0.58, +10.12] | 0.193 | 1 | 7/3 | +4.48 ± 1.29 (3) |
| mamba_dualraster | +2.51 | [-3.57, +8.76] | 0.432 | 1 | 6/4 | +2.51 ± 1.38 (3) |
| mamba_dualtraj | +3.84 | [-0.90, +9.25] | 0.375 | 1 | 7/3 | +3.84 ± 2.78 (3) |
| mamba_dualtube | +2.15 | [-2.56, +7.36] | 0.77 | 1 | 4/6 | +2.15 ± 1.97 (3) |
| mamba_hstack | +1.06 | [-4.61, +6.64] | 0.77 | 1 | 5/5 | +1.06 ± 3.02 (3) |
| mamba_spatial | +0.83 | [-5.80, +7.56] | 1 | 1 | 5/5 | +0.83 ± 1.78 (3) |
| mamba_spatiotemporal | +2.81 | [-3.16, +9.34] | 0.695 | 1 | 5/5 | +2.81 ± 1.45 (3) |
| mamba_spatiotemporal_flowin | +0.18 | [-5.99, +5.25] | 0.695 | 1 | 6/4 | +0.18 ± 1.85 (3) |
| mamba_trajectory | +0.28 | [-3.33, +4.38] | 0.922 | 1 | 5/5 | +0.28 ± 3.27 (3) |
| mamba_tube | -2.12 | [-7.45, +2.32] | 0.77 | 1 | 4/6 | -2.12 ± 3.89 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: lti_trajectory   source: xeval_davis17new_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -8.23 | [-15.81, -1.71] | 0.0273 | 0.383 | 3/7 | -8.23 ± 1.95 (3) |
| conv_spatiotemporal | -8.16 | [-16.38, +0.09] | 0.105 | 1 | 2/8 | -8.16 ± 1.10 (3) |
| conv_trajectory | -11.93 * | [-18.21, -6.51] | 0.00195 | 0.0293 | 0/10 | -11.93 ± 3.06 (3) |
| identity_spatiotemporal | -11.95 | [-20.23, -3.10] | 0.0488 | 0.635 | 2/8 | -11.95 ± 2.63 (3) |
| lti_spatiotemporal | -1.38 | [-6.68, +5.34] | 0.275 | 1 | 2/8 | -1.38 ± 0.84 (3) |
| mamba_bidir | +4.93 | [-0.82, +11.88] | 0.193 | 1 | 7/3 | +4.93 ± 1.25 (3) |
| mamba_dualraster | +2.62 | [-4.57, +9.63] | 0.492 | 1 | 7/3 | +2.62 ± 1.42 (3) |
| mamba_dualtraj | +2.53 | [-3.03, +9.11] | 1 | 1 | 5/5 | +2.53 ± 3.57 (3) |
| mamba_dualtube | +1.97 | [-3.92, +8.43] | 0.695 | 1 | 6/4 | +1.97 ± 2.05 (3) |
| mamba_hstack | +1.01 | [-6.06, +8.34] | 0.846 | 1 | 6/4 | +1.01 ± 2.51 (3) |
| mamba_spatial | +0.79 | [-7.31, +8.61] | 0.846 | 1 | 6/4 | +0.79 ± 1.63 (3) |
| mamba_spatiotemporal | +3.33 | [-3.55, +10.33] | 0.375 | 1 | 6/4 | +3.33 ± 1.40 (3) |
| mamba_spatiotemporal_flowin | +1.25 | [-6.21, +7.27] | 0.275 | 1 | 8/2 | +1.25 ± 1.49 (3) |
| mamba_trajectory | -1.64 | [-6.35, +3.42] | 0.432 | 1 | 4/6 | -1.64 ± 3.12 (3) |
| mamba_tube | -1.87 | [-8.30, +3.11] | 0.77 | 1 | 4/6 | -1.87 ± 4.34 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: lti_trajectory   source: xeval_davis17new_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -14.34 | [-19.89, -8.49] | 0.00391 | 0.0586 | 1/9 | -14.34 ± 1.54 (3) |
| conv_spatiotemporal | -11.13 | [-18.92, -3.15] | 0.0371 | 0.482 | 2/8 | -11.13 ± 2.83 (3) |
| conv_trajectory | -8.84 | [-15.20, -2.10] | 0.0371 | 0.482 | 1/9 | -8.84 ± 2.18 (3) |
| identity_spatiotemporal | -14.13 | [-22.07, -6.51] | 0.00977 | 0.137 | 2/8 | -14.13 ± 1.42 (3) |
| lti_spatiotemporal | -3.50 | [-7.54, +1.08] | 0.275 | 1 | 2/8 | -3.50 ± 3.59 (3) |
| mamba_bidir | +4.03 | [-0.81, +9.13] | 0.275 | 1 | 6/4 | +4.03 ± 1.53 (3) |
| mamba_dualraster | +2.40 | [-3.01, +8.71] | 0.695 | 1 | 4/6 | +2.40 ± 1.47 (3) |
| mamba_dualtraj | +5.14 | [+0.60, +10.02] | 0.105 | 1 | 7/3 | +5.14 ± 2.29 (3) |
| mamba_dualtube | +2.32 | [-2.09, +7.13] | 0.557 | 1 | 4/6 | +2.32 ± 1.91 (3) |
| mamba_hstack | +1.11 | [-3.36, +5.84] | 0.625 | 1 | 5/5 | +1.11 ± 3.61 (3) |
| mamba_spatial | +0.88 | [-4.60, +7.37] | 0.846 | 1 | 3/7 | +0.88 ± 2.18 (3) |
| mamba_spatiotemporal | +2.29 | [-3.05, +8.72] | 1 | 1 | 4/6 | +2.29 ± 1.76 (3) |
| mamba_spatiotemporal_flowin | -0.90 | [-5.78, +4.15] | 0.625 | 1 | 4/6 | -0.90 ± 2.26 (3) |
| mamba_trajectory | +2.21 | [-1.51, +6.09] | 0.432 | 1 | 6/4 | +2.21 ± 3.42 (3) |
| mamba_tube | -2.38 | [-7.24, +2.49] | 0.492 | 1 | 4/6 | -2.38 ± 3.50 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_trajectory   source: xeval_davis17new_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -11.57 * | [-16.78, -6.56] | 0.00195 | 0.0293 | 0/10 | -11.57 ± 1.56 (3) |
| conv_spatiotemporal | -9.93 | [-17.26, -3.26] | 0.0195 | 0.234 | 1/9 | -9.93 ± 2.21 (3) |
| conv_trajectory | -10.67 | [-16.64, -5.25] | 0.00586 | 0.082 | 1/9 | -10.67 ± 2.43 (3) |
| identity_spatiotemporal | -13.32 | [-20.35, -6.54] | 0.00977 | 0.127 | 1/9 | -13.32 ± 1.89 (3) |
| lti_spatiotemporal | -2.73 | [-9.16, +2.98] | 0.375 | 1 | 4/6 | -2.73 ± 1.87 (3) |
| lti_trajectory | -0.28 | [-4.42, +3.43] | 0.922 | 1 | 5/5 | -0.28 ± 3.27 (3) |
| mamba_bidir | +4.19 | [-1.61, +9.93] | 0.131 | 1 | 7/3 | +4.19 ± 4.49 (3) |
| mamba_dualraster | +2.23 | [-2.99, +7.47] | 0.432 | 1 | 5/5 | +2.23 ± 4.39 (3) |
| mamba_dualtraj | +3.55 | [+0.98, +6.28] | 0.0371 | 0.408 | 8/2 | +3.55 ± 4.62 (3) |
| mamba_dualtube | +1.86 | [-1.25, +5.13] | 0.375 | 1 | 6/4 | +1.86 ± 1.84 (3) |
| mamba_hstack | +0.78 | [-3.22, +5.19] | 1 | 1 | 5/5 | +0.78 ± 2.66 (3) |
| mamba_spatial | +0.55 | [-5.20, +6.54] | 0.922 | 1 | 4/6 | +0.55 ± 2.19 (3) |
| mamba_spatiotemporal | +2.53 | [-2.87, +8.26] | 0.695 | 1 | 5/5 | +2.53 ± 3.27 (3) |
| mamba_spatiotemporal_flowin | -0.11 | [-4.70, +4.01] | 0.77 | 1 | 6/4 | -0.11 ± 1.42 (3) |
| mamba_tube | -2.41 | [-6.92, +2.45] | 0.375 | 1 | 4/6 | -2.41 ± 2.59 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_trajectory   source: xeval_davis17new_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -6.60 | [-12.53, -0.70] | 0.105 | 1 | 3/7 | -6.60 ± 1.20 (3) |
| conv_spatiotemporal | -6.52 | [-14.06, +0.69] | 0.16 | 1 | 3/7 | -6.52 ± 3.21 (3) |
| conv_trajectory | -10.30 | [-17.17, -3.73] | 0.0195 | 0.293 | 2/8 | -10.30 ± 2.69 (3) |
| identity_spatiotemporal | -10.31 | [-17.48, -3.13] | 0.0488 | 0.684 | 3/7 | -10.31 ± 1.67 (3) |
| lti_spatiotemporal | +0.25 | [-6.74, +6.88] | 0.846 | 1 | 5/5 | +0.25 ± 2.38 (3) |
| lti_trajectory | +1.64 | [-3.26, +6.28] | 0.432 | 1 | 6/4 | +1.64 ± 3.12 (3) |
| mamba_bidir | +6.56 | [+0.39, +12.54] | 0.084 | 1 | 8/2 | +6.56 ± 4.13 (3) |
| mamba_dualraster | +4.26 | [-0.75, +9.58] | 0.232 | 1 | 7/3 | +4.26 ± 4.49 (3) |
| mamba_dualtraj | +4.16 | [+0.82, +7.68] | 0.0645 | 0.838 | 8/2 | +4.16 ± 5.73 (3) |
| mamba_dualtube | +3.61 | [+0.23, +6.78] | 0.105 | 1 | 7/3 | +3.61 ± 2.01 (3) |
| mamba_hstack | +2.65 | [-1.65, +7.45] | 0.375 | 1 | 6/4 | +2.65 ± 2.14 (3) |
| mamba_spatial | +2.42 | [-3.65, +8.69] | 0.695 | 1 | 4/6 | +2.42 ± 1.66 (3) |
| mamba_spatiotemporal | +4.97 | [-0.51, +11.11] | 0.232 | 1 | 6/4 | +4.97 ± 2.60 (3) |
| mamba_spatiotemporal_flowin | +2.89 | [-1.61, +6.88] | 0.322 | 1 | 7/3 | +2.89 ± 1.64 (3) |
| mamba_tube | -0.23 | [-4.28, +3.92] | 1 | 1 | 4/6 | -0.23 ± 2.72 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_trajectory   source: xeval_davis17new_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -16.55 * | [-21.86, -11.79] | 0.00195 | 0.0293 | 0/10 | -16.55 ± 1.94 (3) |
| conv_spatiotemporal | -13.33 | [-20.33, -6.67] | 0.00977 | 0.117 | 2/8 | -13.33 ± 1.30 (3) |
| conv_trajectory | -11.05 | [-16.79, -5.83] | 0.00586 | 0.0762 | 1/9 | -11.05 ± 2.35 (3) |
| identity_spatiotemporal | -16.34 * | [-23.51, -9.62] | 0.00195 | 0.0293 | 0/10 | -16.34 ± 2.41 (3) |
| lti_spatiotemporal | -5.70 | [-11.68, -0.34] | 0.131 | 1 | 2/8 | -5.70 ± 1.98 (3) |
| lti_trajectory | -2.21 | [-6.04, +1.42] | 0.432 | 1 | 4/6 | -2.21 ± 3.42 (3) |
| mamba_bidir | +1.82 | [-3.90, +7.40] | 0.625 | 1 | 5/5 | +1.82 ± 4.95 (3) |
| mamba_dualraster | +0.20 | [-5.26, +5.53] | 0.846 | 1 | 5/5 | +0.20 ± 4.29 (3) |
| mamba_dualtraj | +2.94 | [+1.10, +4.92] | 0.0273 | 0.301 | 8/2 | +2.94 ± 3.51 (3) |
| mamba_dualtube | +0.12 | [-3.59, +4.09] | 1 | 1 | 5/5 | +0.12 ± 1.76 (3) |
| mamba_hstack | -1.10 | [-5.21, +3.47] | 0.557 | 1 | 4/6 | -1.10 ± 3.20 (3) |
| mamba_spatial | -1.33 | [-6.94, +4.67] | 0.625 | 1 | 3/7 | -1.33 ± 2.75 (3) |
| mamba_spatiotemporal | +0.09 | [-5.18, +5.81] | 0.846 | 1 | 3/7 | +0.09 ± 3.96 (3) |
| mamba_spatiotemporal_flowin | -3.11 | [-8.06, +1.47] | 0.322 | 1 | 4/6 | -3.11 ± 1.22 (3) |
| mamba_tube | -4.59 | [-9.71, +0.99] | 0.084 | 0.84 | 2/8 | -4.59 ± 2.70 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_dualraster   source: xeval_davis17new_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -13.80 * | [-18.14, -9.54] | 0.00195 | 0.0293 | 0/10 | -13.80 ± 2.87 (3) |
| conv_spatiotemporal | -12.16 * | [-17.83, -6.99] | 0.00195 | 0.0293 | 0/10 | -12.16 ± 2.41 (3) |
| conv_trajectory | -12.90 * | [-19.84, -6.30] | 0.00195 | 0.0293 | 0/10 | -12.90 ± 2.98 (3) |
| identity_spatiotemporal | -15.55 * | [-21.51, -9.89] | 0.00195 | 0.0293 | 0/10 | -15.55 ± 2.74 (3) |
| lti_spatiotemporal | -4.95 | [-9.19, -1.06] | 0.0645 | 0.645 | 3/7 | -4.95 ± 2.88 (3) |
| lti_trajectory | -2.51 | [-8.73, +3.55] | 0.432 | 1 | 4/6 | -2.51 ± 1.38 (3) |
| mamba_bidir | +1.96 | [-1.49, +6.11] | 0.625 | 1 | 5/5 | +1.96 ± 0.45 (3) |
| mamba_dualtraj | +1.32 | [-5.07, +7.90] | 0.846 | 1 | 5/5 | +1.32 ± 1.92 (3) |
| mamba_dualtube | -0.37 | [-4.02, +3.86] | 0.625 | 1 | 3/7 | -0.37 ± 2.74 (3) |
| mamba_hstack | -1.45 | [-4.01, +1.24] | 0.193 | 1 | 3/7 | -1.45 ± 3.28 (3) |
| mamba_spatial | -1.68 | [-3.00, -0.24] | 0.084 | 0.756 | 2/8 | -1.68 ± 2.42 (3) |
| mamba_spatiotemporal | +0.30 | [-0.94, +1.60] | 0.922 | 1 | 5/5 | +0.30 ± 1.43 (3) |
| mamba_spatiotemporal_flowin | -2.34 | [-4.88, +0.46] | 0.105 | 0.844 | 2/8 | -2.34 ± 2.99 (3) |
| mamba_trajectory | -2.23 | [-7.45, +2.96] | 0.432 | 1 | 5/5 | -2.23 ± 4.39 (3) |
| mamba_tube | -4.64 | [-8.46, -1.10] | 0.0488 | 0.537 | 3/7 | -4.64 ± 4.27 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_dualraster   source: xeval_davis17new_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -10.86 | [-16.11, -5.35] | 0.0195 | 0.234 | 2/8 | -10.86 ± 3.36 (3) |
| conv_spatiotemporal | -10.78 | [-16.74, -4.81] | 0.00977 | 0.137 | 1/9 | -10.78 ± 1.57 (3) |
| conv_trajectory | -14.56 | [-23.20, -6.13] | 0.0137 | 0.178 | 2/8 | -14.56 ± 3.77 (3) |
| identity_spatiotemporal | -14.57 | [-20.29, -8.87] | 0.00391 | 0.0586 | 1/9 | -14.57 ± 3.68 (3) |
| lti_spatiotemporal | -4.01 | [-9.35, +0.78] | 0.232 | 1 | 3/7 | -4.01 ± 2.12 (3) |
| lti_trajectory | -2.62 | [-9.58, +4.51] | 0.492 | 1 | 3/7 | -2.62 ± 1.42 (3) |
| mamba_bidir | +2.30 | [-1.10, +6.41] | 0.375 | 1 | 6/4 | +2.30 ± 0.56 (3) |
| mamba_dualtraj | -0.09 | [-6.62, +6.86] | 0.846 | 1 | 5/5 | -0.09 ± 2.71 (3) |
| mamba_dualtube | -0.65 | [-4.74, +3.80] | 0.695 | 1 | 4/6 | -0.65 ± 3.04 (3) |
| mamba_hstack | -1.61 | [-4.68, +1.41] | 0.193 | 1 | 4/6 | -1.61 ± 3.41 (3) |
| mamba_spatial | -1.83 | [-3.58, +0.01] | 0.131 | 1 | 3/7 | -1.83 ± 2.89 (3) |
| mamba_spatiotemporal | +0.71 | [-1.04, +2.40] | 0.492 | 1 | 6/4 | +0.71 ± 2.24 (3) |
| mamba_spatiotemporal_flowin | -1.37 | [-4.06, +1.19] | 0.375 | 1 | 3/7 | -1.37 ± 2.89 (3) |
| mamba_trajectory | -4.26 | [-9.57, +0.96] | 0.232 | 1 | 3/7 | -4.26 ± 4.49 (3) |
| mamba_tube | -4.49 | [-8.71, -0.85] | 0.0488 | 0.537 | 2/8 | -4.49 ± 5.22 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_dualraster   source: xeval_davis17new_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -16.75 * | [-21.00, -12.65] | 0.00195 | 0.0293 | 0/10 | -16.75 ± 2.40 (3) |
| conv_spatiotemporal | -13.53 * | [-19.29, -8.62] | 0.00195 | 0.0293 | 0/10 | -13.53 ± 3.31 (3) |
| conv_trajectory | -11.25 * | [-17.69, -5.64] | 0.00195 | 0.0293 | 0/10 | -11.25 ± 2.27 (3) |
| identity_spatiotemporal | -16.53 * | [-23.43, -10.63] | 0.00195 | 0.0293 | 0/10 | -16.53 ± 1.89 (3) |
| lti_spatiotemporal | -5.90 | [-9.61, -2.56] | 0.00586 | 0.0645 | 1/9 | -5.90 ± 3.73 (3) |
| lti_trajectory | -2.40 | [-8.68, +3.00] | 0.695 | 1 | 6/4 | -2.40 ± 1.47 (3) |
| mamba_bidir | +1.63 | [-2.19, +5.83] | 0.695 | 1 | 5/5 | +1.63 ± 1.42 (3) |
| mamba_dualtraj | +2.74 | [-3.69, +9.25] | 0.557 | 1 | 5/5 | +2.74 ± 1.60 (3) |
| mamba_dualtube | -0.08 | [-3.86, +4.12] | 0.77 | 1 | 5/5 | -0.08 ± 2.54 (3) |
| mamba_hstack | -1.29 | [-3.95, +1.31] | 0.232 | 1 | 4/6 | -1.29 ± 3.21 (3) |
| mamba_spatial | -1.53 | [-3.41, +0.25] | 0.375 | 1 | 5/5 | -1.53 ± 2.01 (3) |
| mamba_spatiotemporal | -0.11 | [-1.59, +1.21] | 0.922 | 1 | 7/3 | -0.11 ± 0.70 (3) |
| mamba_spatiotemporal_flowin | -3.30 | [-6.10, -0.26] | 0.105 | 0.949 | 2/8 | -3.30 ± 3.08 (3) |
| mamba_trajectory | -0.20 | [-5.55, +5.25] | 0.846 | 1 | 5/5 | -0.20 ± 4.29 (3) |
| mamba_tube | -4.78 | [-8.99, -0.78] | 0.084 | 0.84 | 2/8 | -4.78 ± 3.32 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir   source: xeval_davis17new_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -15.77 * | [-22.08, -9.53] | 0.00195 | 0.0293 | 0/10 | -15.77 ± 2.94 (3) |
| conv_spatiotemporal | -14.12 * | [-20.23, -8.45] | 0.00195 | 0.0293 | 0/10 | -14.12 ± 2.64 (3) |
| conv_trajectory | -14.87 | [-22.50, -7.28] | 0.00977 | 0.117 | 1/9 | -14.87 ± 3.30 (3) |
| identity_spatiotemporal | -17.52 * | [-24.49, -11.01] | 0.00195 | 0.0293 | 0/10 | -17.52 ± 2.96 (3) |
| lti_spatiotemporal | -6.92 | [-10.04, -3.19] | 0.00977 | 0.117 | 2/8 | -6.92 ± 3.12 (3) |
| lti_trajectory | -4.48 | [-10.10, +0.58] | 0.193 | 1 | 3/7 | -4.48 ± 1.29 (3) |
| mamba_dualraster | -1.96 | [-6.19, +1.49] | 0.625 | 1 | 5/5 | -1.96 ± 0.45 (3) |
| mamba_dualtraj | -0.64 | [-6.47, +6.11] | 0.77 | 1 | 5/5 | -0.64 ± 2.37 (3) |
| mamba_dualtube | -2.33 | [-6.26, +2.73] | 0.131 | 1 | 2/8 | -2.33 ± 2.94 (3) |
| mamba_hstack | -3.42 | [-7.53, +0.89] | 0.16 | 1 | 2/8 | -3.42 ± 3.62 (3) |
| mamba_spatial | -3.65 | [-8.15, +0.21] | 0.16 | 1 | 3/7 | -3.65 ± 2.65 (3) |
| mamba_spatiotemporal | -1.67 | [-5.18, +1.71] | 0.492 | 1 | 3/7 | -1.67 ± 1.77 (3) |
| mamba_spatiotemporal_flowin | -4.30 | [-9.62, +0.56] | 0.193 | 1 | 3/7 | -4.30 ± 3.07 (3) |
| mamba_trajectory | -4.19 | [-9.92, +1.86] | 0.131 | 1 | 3/7 | -4.19 ± 4.49 (3) |
| mamba_tube | -6.60 | [-12.21, -1.21] | 0.0645 | 0.645 | 2/8 | -6.60 ± 4.60 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir   source: xeval_davis17new_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -13.16 | [-20.20, -6.05] | 0.00977 | 0.127 | 2/8 | -13.16 ± 3.05 (3) |
| conv_spatiotemporal | -13.08 | [-18.98, -7.23] | 0.00391 | 0.0547 | 1/9 | -13.08 ± 1.05 (3) |
| conv_trajectory | -16.86 | [-25.52, -8.19] | 0.00977 | 0.127 | 1/9 | -16.86 ± 3.22 (3) |
| identity_spatiotemporal | -16.87 * | [-22.79, -10.78] | 0.00195 | 0.0293 | 0/10 | -16.87 ± 3.19 (3) |
| lti_spatiotemporal | -6.31 | [-10.78, -1.47] | 0.0371 | 0.408 | 2/8 | -6.31 ± 1.76 (3) |
| lti_trajectory | -4.93 | [-11.75, +0.95] | 0.193 | 1 | 3/7 | -4.93 ± 1.25 (3) |
| mamba_dualraster | -2.30 | [-6.43, +1.09] | 0.375 | 1 | 4/6 | -2.30 ± 0.56 (3) |
| mamba_dualtraj | -2.40 | [-8.87, +4.52] | 0.492 | 1 | 5/5 | -2.40 ± 2.43 (3) |
| mamba_dualtube | -2.96 | [-7.51, +2.53] | 0.131 | 1 | 2/8 | -2.96 ± 2.54 (3) |
| mamba_hstack | -3.91 | [-8.93, +1.41] | 0.131 | 1 | 2/8 | -3.91 ± 2.88 (3) |
| mamba_spatial | -4.14 | [-9.33, +0.21] | 0.232 | 1 | 3/7 | -4.14 ± 2.49 (3) |
| mamba_spatiotemporal | -1.60 | [-5.33, +1.99] | 0.432 | 1 | 3/7 | -1.60 ± 1.74 (3) |
| mamba_spatiotemporal_flowin | -3.67 | [-9.27, +1.31] | 0.322 | 1 | 4/6 | -3.67 ± 2.59 (3) |
| mamba_trajectory | -6.56 | [-12.60, -0.44] | 0.084 | 0.84 | 2/8 | -6.56 ± 4.13 (3) |
| mamba_tube | -6.79 | [-12.83, -0.86] | 0.084 | 0.84 | 2/8 | -6.79 ± 4.69 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir   source: xeval_davis17new_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -18.37 * | [-25.18, -12.36] | 0.00195 | 0.0293 | 0/10 | -18.37 ± 3.03 (3) |
| conv_spatiotemporal | -15.16 * | [-22.35, -8.78] | 0.00195 | 0.0293 | 0/10 | -15.16 ± 4.24 (3) |
| conv_trajectory | -12.87 | [-20.56, -5.65] | 0.0137 | 0.15 | 2/8 | -12.87 ± 3.38 (3) |
| identity_spatiotemporal | -18.16 * | [-25.96, -10.78] | 0.00195 | 0.0293 | 0/10 | -18.16 ± 2.75 (3) |
| lti_spatiotemporal | -7.53 * | [-10.36, -4.61] | 0.00391 | 0.0469 | 1/9 | -7.53 ± 4.86 (3) |
| lti_trajectory | -4.03 | [-9.04, +0.75] | 0.275 | 1 | 4/6 | -4.03 ± 1.53 (3) |
| mamba_dualraster | -1.63 | [-5.81, +2.18] | 0.695 | 1 | 5/5 | -1.63 ± 1.42 (3) |
| mamba_dualtraj | +1.11 | [-4.92, +7.56] | 0.77 | 1 | 7/3 | +1.11 ± 2.97 (3) |
| mamba_dualtube | -1.71 | [-5.70, +3.12] | 0.232 | 1 | 3/7 | -1.71 ± 3.35 (3) |
| mamba_hstack | -2.92 | [-6.66, +0.91] | 0.131 | 1 | 2/8 | -2.92 ± 4.55 (3) |
| mamba_spatial | -3.15 | [-6.97, +0.65] | 0.275 | 1 | 3/7 | -3.15 ± 3.23 (3) |
| mamba_spatiotemporal | -1.74 | [-5.39, +1.73] | 0.322 | 1 | 3/7 | -1.74 ± 2.10 (3) |
| mamba_spatiotemporal_flowin | -4.93 | [-10.13, -0.11] | 0.105 | 0.949 | 3/7 | -4.93 ± 3.76 (3) |
| mamba_trajectory | -1.82 | [-7.39, +3.77] | 0.625 | 1 | 5/5 | -1.82 ± 4.95 (3) |
| mamba_tube | -6.41 | [-11.89, -0.79] | 0.084 | 0.84 | 2/8 | -6.41 ± 4.59 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal_resnet18   source: xeval_davis17new_w4   metric: auto   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_bidir_resnet18 | +0.73 | [-0.25, +1.73] | 0.375 | 0.75 | 6/4 | +0.73 ± 0.28 (3) |
| mamba_dualtraj_resnet18 | +1.81 | [+0.39, +3.45] | 0.0488 | 0.146 | 8/2 | +1.81 ± 0.31 (3) |
| mamba_trajectory_resnet18 | +0.03 | [-1.16, +1.14] | 1 | 1 | 5/5 | +0.03 ± 1.17 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal_resnet18   source: xeval_davis17new_w4   metric: J   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_bidir_resnet18 | +0.49 | [-0.78, +1.76] | 0.492 | 0.984 | 6/4 | +0.49 ± 0.27 (3) |
| mamba_dualtraj_resnet18 | +2.16 | [+0.19, +4.52] | 0.0371 | 0.111 | 9/1 | +2.16 ± 0.61 (3) |
| mamba_trajectory_resnet18 | +0.32 | [-1.28, +1.91] | 0.77 | 0.984 | 5/5 | +0.32 ± 1.20 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal_resnet18   source: xeval_davis17new_w4   metric: F   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_bidir_resnet18 | +0.97 | [+0.11, +1.84] | 0.131 | 0.262 | 7/3 | +0.97 ± 0.28 (3) |
| mamba_dualtraj_resnet18 | +1.45 | [+0.14, +3.07] | 0.0488 | 0.146 | 9/1 | +1.45 ± 0.60 (3) |
| mamba_trajectory_resnet18 | -0.25 | [-1.60, +0.91] | 0.922 | 0.922 | 5/5 | -0.25 ± 1.15 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir_resnet18   source: xeval_davis17new_w4   metric: auto   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_dualtraj_resnet18 | +1.08 | [-0.44, +2.78] | 0.193 | 0.58 | 8/2 | +1.08 ± 0.29 (3) |
| mamba_spatiotemporal_resnet18 | -0.73 | [-1.77, +0.26] | 0.375 | 0.75 | 4/6 | -0.73 ± 0.28 (3) |
| mamba_trajectory_resnet18 | -0.70 | [-2.09, +0.82] | 0.375 | 0.75 | 4/6 | -0.70 ± 0.93 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir_resnet18   source: xeval_davis17new_w4   metric: J   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_dualtraj_resnet18 | +1.67 | [-0.18, +4.18] | 0.232 | 0.697 | 6/4 | +1.67 ± 0.79 (3) |
| mamba_spatiotemporal_resnet18 | -0.49 | [-1.79, +0.82] | 0.492 | 0.75 | 4/6 | -0.49 ± 0.27 (3) |
| mamba_trajectory_resnet18 | -0.18 | [-1.71, +1.75] | 0.375 | 0.75 | 3/7 | -0.18 ± 0.95 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir_resnet18   source: xeval_davis17new_w4   metric: F   (Δ in points ×100)   Holm family: 3 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_dualtraj_resnet18 | +0.48 | [-0.88, +1.75] | 0.275 | 0.465 | 7/3 | +0.48 ± 0.32 (3) |
| mamba_spatiotemporal_resnet18 | -0.97 | [-1.89, -0.11] | 0.131 | 0.393 | 3/7 | -0.97 ± 0.28 (3) |
| mamba_trajectory_resnet18 | -1.23 | [-2.75, +0.17] | 0.232 | 0.465 | 4/6 | -1.23 ± 0.90 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
