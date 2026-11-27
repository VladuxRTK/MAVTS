reference: mamba_spatiotemporal   source: xeval_davis16_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -9.13 * | [-13.61, -5.06] | 0.00021 | 0.00252 | 3/17 | -9.13 ± 3.22 (3) |
| conv_spatiotemporal | -9.95 * | [-13.90, -6.40] | 8.2e-05 | 0.00107 | 1/19 | -9.95 ± 3.72 (3) |
| conv_trajectory | -0.08 | [-5.73, +5.31] | 0.898 | 1 | 10/10 | -0.08 ± 2.72 (3) |
| identity_spatiotemporal | -11.87 * | [-16.19, -8.04] | 9.54e-06 | 0.000143 | 1/19 | -11.87 ± 3.38 (3) |
| lti_spatiotemporal | -2.15 | [-4.31, -0.12] | 0.0826 | 0.66 | 7/13 | -2.15 ± 2.57 (3) |
| lti_trajectory | +10.14 * | [+5.24, +15.17] | 0.00121 | 0.0133 | 16/4 | +10.14 ± 3.98 (3) |
| mamba_bidir | +4.78 * | [+2.34, +7.14] | 0.00199 | 0.0199 | 16/4 | +4.78 ± 1.53 (3) |
| mamba_dualraster | -0.51 | [-2.13, +1.26] | 0.368 | 1 | 6/14 | -0.51 ± 1.53 (3) |
| mamba_dualtraj | +15.35 * | [+10.21, +20.35] | 1.91e-05 | 0.000267 | 19/1 | +15.35 ± 3.92 (3) |
| mamba_dualtube | +0.31 | [-2.18, +2.56] | 0.409 | 1 | 12/8 | +0.31 ± 3.69 (3) |
| mamba_hstack | -0.94 | [-2.83, +1.13] | 0.202 | 1 | 6/14 | -0.94 ± 4.07 (3) |
| mamba_spatial | -2.13 | [-4.95, +0.55] | 0.216 | 1 | 9/11 | -2.13 ± 1.43 (3) |
| mamba_spatiotemporal_flowin | +0.01 | [-3.62, +3.82] | 0.729 | 1 | 9/11 | +0.01 ± 4.00 (3) |
| mamba_trajectory | +11.03 * | [+5.19, +16.62] | 0.00199 | 0.0199 | 17/3 | +11.03 ± 4.49 (3) |
| mamba_tube | -1.32 | [-4.10, +1.18] | 0.388 | 1 | 6/14 | -1.32 ± 4.08 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal   source: xeval_davis16_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -9.79 * | [-14.80, -5.25] | 0.000483 | 0.00579 | 4/16 | -9.79 ± 2.84 (3) |
| conv_spatiotemporal | -9.89 * | [-13.84, -6.25] | 4.77e-05 | 0.000715 | 1/19 | -9.89 ± 3.60 (3) |
| conv_trajectory | -1.90 | [-8.48, +4.27] | 0.43 | 1 | 7/13 | -1.90 ± 2.62 (3) |
| identity_spatiotemporal | -12.49 * | [-17.26, -7.99] | 6.29e-05 | 0.000881 | 1/19 | -12.49 ± 2.98 (3) |
| lti_spatiotemporal | -1.57 | [-3.64, +0.55] | 0.177 | 1 | 6/14 | -1.57 ± 2.40 (3) |
| lti_trajectory | +8.12 | [+3.08, +13.38] | 0.00639 | 0.0639 | 17/3 | +8.12 ± 3.85 (3) |
| mamba_bidir | +4.39 * | [+1.67, +6.94] | 0.00315 | 0.0347 | 15/5 | +4.39 ± 1.06 (3) |
| mamba_dualraster | -0.53 | [-2.39, +1.51] | 0.388 | 1 | 6/14 | -0.53 ± 1.38 (3) |
| mamba_dualtraj | +12.74 * | [+7.65, +17.69] | 0.00021 | 0.00273 | 17/3 | +12.74 ± 3.41 (3) |
| mamba_dualtube | +0.11 | [-2.10, +2.21] | 0.546 | 1 | 11/9 | +0.11 ± 3.76 (3) |
| mamba_hstack | -1.01 | [-2.85, +1.00] | 0.165 | 1 | 6/14 | -1.01 ± 4.08 (3) |
| mamba_spatial | -2.14 | [-4.64, +0.40] | 0.123 | 0.985 | 7/13 | -2.14 ± 1.82 (3) |
| mamba_spatiotemporal_flowin | -0.05 | [-3.89, +3.88] | 0.701 | 1 | 7/13 | -0.05 ± 3.76 (3) |
| mamba_trajectory | +8.09 | [+1.71, +14.21] | 0.0215 | 0.193 | 15/5 | +8.09 ± 4.10 (3) |
| mamba_tube | -1.41 | [-4.14, +1.09] | 0.498 | 1 | 6/14 | -1.41 ± 4.59 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal   source: xeval_davis16_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -8.47 * | [-12.47, -4.88] | 0.000105 | 0.00126 | 2/18 | -8.47 ± 3.63 (3) |
| conv_spatiotemporal | -10.02 * | [-14.16, -6.25] | 3.62e-05 | 0.000471 | 1/19 | -10.02 ± 3.85 (3) |
| conv_trajectory | +1.74 | [-3.40, +7.08] | 0.869 | 1 | 10/10 | +1.74 ± 2.83 (3) |
| identity_spatiotemporal | -11.26 * | [-15.18, -7.51] | 2.67e-05 | 0.000374 | 2/18 | -11.26 ± 3.82 (3) |
| lti_spatiotemporal | -2.72 | [-5.02, -0.49] | 0.0441 | 0.352 | 7/13 | -2.72 ± 2.75 (3) |
| lti_trajectory | +12.17 * | [+7.34, +17.11] | 0.000134 | 0.00134 | 17/3 | +12.17 ± 4.14 (3) |
| mamba_bidir | +5.17 * | [+2.68, +7.63] | 0.00199 | 0.0179 | 15/5 | +5.17 ± 2.06 (3) |
| mamba_dualraster | -0.49 | [-2.10, +1.21] | 0.368 | 1 | 8/12 | -0.49 ± 1.78 (3) |
| mamba_dualtraj | +17.96 * | [+12.93, +23.11] | 3.81e-06 | 5.72e-05 | 19/1 | +17.96 ± 4.45 (3) |
| mamba_dualtube | +0.52 | [-2.24, +3.06] | 0.368 | 1 | 12/8 | +0.52 ± 3.64 (3) |
| mamba_hstack | -0.86 | [-2.87, +1.38] | 0.312 | 1 | 7/13 | -0.86 ± 4.07 (3) |
| mamba_spatial | -2.12 | [-5.30, +0.69] | 0.596 | 1 | 9/11 | -2.12 ± 1.06 (3) |
| mamba_spatiotemporal_flowin | +0.07 | [-3.34, +3.91] | 0.729 | 1 | 10/10 | +0.07 ± 4.26 (3) |
| mamba_trajectory | +13.98 * | [+8.63, +19.29] | 0.000105 | 0.00126 | 17/3 | +13.98 ± 4.89 (3) |
| mamba_tube | -1.24 | [-4.06, +1.38] | 0.177 | 1 | 6/14 | -1.24 ± 3.59 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal   source: xeval_fbms_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -7.99 * | [-11.39, -4.69] | 3.45e-05 | 0.000414 | 4/26 | -7.99 ± 1.27 (3) |
| conv_spatiotemporal | -11.43 * | [-15.17, -7.88] | 1.02e-07 | 1.54e-06 | 2/28 | -11.43 ± 1.34 (3) |
| conv_trajectory | -9.79 * | [-13.62, -5.98] | 2.37e-05 | 0.000308 | 5/25 | -9.79 ± 2.12 (3) |
| identity_spatiotemporal | -14.96 * | [-19.13, -10.87] | 1.3e-07 | 1.83e-06 | 1/29 | -14.96 ± 2.07 (3) |
| lti_spatiotemporal | -2.42 | [-4.47, -0.49] | 0.0137 | 0.123 | 10/20 | -2.42 ± 1.18 (3) |
| lti_trajectory | -0.54 | [-3.92, +2.83] | 0.903 | 1 | 15/15 | -0.54 ± 0.45 (3) |
| mamba_bidir | +3.94 * | [+1.73, +6.15] | 0.00322 | 0.0355 | 22/8 | +3.94 ± 0.54 (3) |
| mamba_dualraster | -0.12 | [-1.26, +1.10] | 0.543 | 1 | 11/19 | -0.12 ± 0.31 (3) |
| mamba_dualtraj | +1.49 | [-1.65, +4.72] | 0.57 | 1 | 17/13 | +1.49 ± 0.48 (3) |
| mamba_dualtube | +0.86 | [-0.67, +2.35] | 0.271 | 1 | 16/14 | +0.86 ± 1.01 (3) |
| mamba_hstack | +1.80 | [+0.26, +3.16] | 0.00538 | 0.0538 | 20/10 | +1.80 ± 1.84 (3) |
| mamba_spatial | +0.45 | [-1.57, +2.43] | 0.452 | 1 | 19/11 | +0.45 ± 1.91 (3) |
| mamba_spatiotemporal_flowin | +0.79 | [-0.96, +2.41] | 0.271 | 1 | 19/11 | +0.79 ± 1.33 (3) |
| mamba_trajectory | +2.14 | [-1.70, +6.42] | 0.808 | 1 | 13/17 | +2.14 ± 2.12 (3) |
| mamba_tube | -1.77 | [-3.87, +0.26] | 0.0767 | 0.614 | 12/18 | -1.77 ± 1.36 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal   source: xeval_segtrack_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -9.22 * | [-14.55, -4.09] | 0.00305 | 0.0427 | 3/11 | -9.22 ± 2.35 (3) |
| conv_spatiotemporal | -12.41 * | [-18.18, -6.90] | 0.000244 | 0.00366 | 1/13 | -12.41 ± 3.63 (3) |
| conv_trajectory | -7.43 | [-15.35, +0.51] | 0.153 | 1 | 6/8 | -7.43 ± 2.54 (3) |
| identity_spatiotemporal | -12.56 | [-19.51, -5.97] | 0.00403 | 0.0524 | 2/12 | -12.56 ± 2.64 (3) |
| lti_spatiotemporal | -3.04 | [-7.10, -0.03] | 0.241 | 1 | 7/7 | -3.04 ± 0.97 (3) |
| lti_trajectory | +5.42 | [+0.87, +10.28] | 0.0906 | 0.906 | 9/5 | +5.42 ± 3.61 (3) |
| mamba_bidir | +5.38 | [+2.77, +8.38] | 0.00525 | 0.063 | 10/4 | +5.38 ± 2.20 (3) |
| mamba_dualraster | -0.37 | [-2.29, +1.29] | 0.903 | 1 | 8/6 | -0.37 ± 3.32 (3) |
| mamba_dualtraj | +6.35 | [+0.95, +12.83] | 0.0676 | 0.744 | 10/4 | +6.35 ± 3.68 (3) |
| mamba_dualtube | -0.79 | [-3.40, +1.24] | 0.855 | 1 | 7/7 | -0.79 ± 3.88 (3) |
| mamba_hstack | +0.00 | [-5.14, +4.87] | 1 | 1 | 6/8 | +0.00 ± 2.91 (3) |
| mamba_spatial | +0.91 | [-2.32, +4.06] | 0.583 | 1 | 8/6 | +0.91 ± 2.59 (3) |
| mamba_spatiotemporal_flowin | -2.67 | [-6.48, +0.64] | 0.296 | 1 | 7/7 | -2.67 ± 3.08 (3) |
| mamba_trajectory | +5.92 | [+0.36, +12.18] | 0.153 | 1 | 8/6 | +5.92 ± 4.51 (3) |
| mamba_tube | -2.83 | [-5.86, -0.04] | 0.0906 | 0.906 | 4/10 | -2.83 ± 1.26 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_tube   source: xeval_davis16_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -7.81 * | [-11.00, -4.65] | 0.000261 | 0.00287 | 4/16 | -7.81 ± 2.72 (3) |
| conv_spatiotemporal | -8.63 * | [-11.53, -5.72] | 3.62e-05 | 0.000471 | 2/18 | -8.63 ± 2.32 (3) |
| conv_trajectory | +1.24 | [-3.38, +6.22] | 0.927 | 1 | 8/12 | +1.24 ± 2.15 (3) |
| identity_spatiotemporal | -10.55 * | [-13.88, -7.42] | 5.72e-06 | 8.58e-05 | 1/19 | -10.55 ± 2.50 (3) |
| lti_spatiotemporal | -0.83 | [-2.93, +1.26] | 0.729 | 1 | 11/9 | -0.83 ± 2.62 (3) |
| lti_trajectory | +11.47 * | [+6.87, +16.12] | 0.00021 | 0.00252 | 17/3 | +11.47 ± 1.69 (3) |
| mamba_bidir | +6.10 * | [+3.67, +8.51] | 0.000261 | 0.00287 | 17/3 | +6.10 ± 3.46 (3) |
| mamba_dualraster | +0.81 | [-1.37, +2.89] | 0.202 | 1 | 13/7 | +0.81 ± 2.64 (3) |
| mamba_dualtraj | +16.67 * | [+11.96, +21.29] | 1.34e-05 | 0.000187 | 19/1 | +16.67 ± 1.17 (3) |
| mamba_dualtube | +1.63 | [+0.18, +3.12] | 0.0897 | 0.718 | 13/7 | +1.63 ± 2.77 (3) |
| mamba_hstack | +0.39 | [-1.94, +2.72] | 0.841 | 1 | 11/9 | +0.39 ± 1.49 (3) |
| mamba_spatial | -0.81 | [-2.85, +1.17] | 0.546 | 1 | 10/10 | -0.81 ± 2.68 (3) |
| mamba_spatiotemporal | +1.32 | [-1.20, +4.08] | 0.388 | 1 | 14/6 | +1.32 ± 4.08 (3) |
| mamba_spatiotemporal_flowin | +1.33 | [-2.43, +5.38] | 0.648 | 1 | 11/9 | +1.33 ± 1.43 (3) |
| mamba_trajectory | +12.35 * | [+7.45, +17.08] | 0.000261 | 0.00287 | 18/2 | +12.35 ± 2.51 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_tube   source: xeval_davis16_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -8.38 * | [-12.36, -4.58] | 0.000586 | 0.00761 | 4/16 | -8.38 ± 2.95 (3) |
| conv_spatiotemporal | -8.48 * | [-12.21, -4.94] | 0.000586 | 0.00761 | 5/15 | -8.48 ± 2.62 (3) |
| conv_trajectory | -0.50 | [-6.05, +4.94] | 0.784 | 1 | 8/12 | -0.50 ± 2.85 (3) |
| identity_spatiotemporal | -11.08 * | [-15.61, -6.84] | 2.67e-05 | 0.000401 | 1/19 | -11.08 ± 2.73 (3) |
| lti_spatiotemporal | -0.17 | [-2.39, +2.01] | 0.927 | 1 | 11/9 | -0.17 ± 3.04 (3) |
| lti_trajectory | +9.53 * | [+4.72, +14.33] | 0.000851 | 0.00936 | 17/3 | +9.53 ± 2.54 (3) |
| mamba_bidir | +5.80 * | [+3.37, +7.92] | 0.000851 | 0.00936 | 16/4 | +5.80 ± 4.44 (3) |
| mamba_dualraster | +0.87 | [-1.46, +3.13] | 0.245 | 1 | 13/7 | +0.87 ± 3.21 (3) |
| mamba_dualtraj | +14.15 * | [+8.82, +18.76] | 0.00021 | 0.00294 | 19/1 | +14.15 ± 1.68 (3) |
| mamba_dualtube | +1.51 | [-0.25, +3.14] | 0.0826 | 0.66 | 12/8 | +1.51 ± 3.09 (3) |
| mamba_hstack | +0.39 | [-1.78, +2.70] | 0.927 | 1 | 12/8 | +0.39 ± 1.90 (3) |
| mamba_spatial | -0.73 | [-2.75, +1.17] | 0.622 | 1 | 9/11 | -0.73 ± 2.83 (3) |
| mamba_spatiotemporal | +1.41 | [-1.12, +4.18] | 0.498 | 1 | 14/6 | +1.41 ± 4.59 (3) |
| mamba_spatiotemporal_flowin | +1.36 | [-2.56, +5.37] | 0.701 | 1 | 10/10 | +1.36 ± 1.62 (3) |
| mamba_trajectory | +9.49 * | [+3.79, +14.89] | 0.00315 | 0.0284 | 17/3 | +9.49 ± 2.57 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_tube   source: xeval_davis16_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -7.24 * | [-10.13, -4.40] | 0.000105 | 0.00105 | 2/18 | -7.24 ± 2.59 (3) |
| conv_spatiotemporal | -8.78 * | [-11.38, -6.15] | 1.91e-05 | 0.00021 | 2/18 | -8.78 ± 2.08 (3) |
| conv_trajectory | +2.98 | [-1.24, +7.58] | 0.43 | 1 | 10/10 | +2.98 ± 1.45 (3) |
| identity_spatiotemporal | -10.02 * | [-12.63, -7.38] | 9.54e-06 | 0.000134 | 2/18 | -10.02 ± 2.43 (3) |
| lti_spatiotemporal | -1.49 | [-3.72, +0.67] | 0.33 | 1 | 9/11 | -1.49 ± 2.22 (3) |
| lti_trajectory | +13.41 * | [+8.93, +18.14] | 9.54e-06 | 0.000134 | 18/2 | +13.41 ± 1.09 (3) |
| mamba_bidir | +6.41 * | [+3.79, +9.36] | 0.000261 | 0.00235 | 17/3 | +6.41 ± 2.51 (3) |
| mamba_dualraster | +0.74 | [-1.63, +2.87] | 0.177 | 1 | 14/6 | +0.74 ± 2.09 (3) |
| mamba_dualtraj | +19.19 * | [+14.83, +23.58] | 3.81e-06 | 5.72e-05 | 19/1 | +19.19 ± 1.30 (3) |
| mamba_dualtube | +1.75 | [+0.19, +3.35] | 0.04 | 0.32 | 15/5 | +1.75 ± 2.46 (3) |
| mamba_hstack | +0.38 | [-2.14, +2.88] | 0.784 | 1 | 11/9 | +0.38 ± 1.20 (3) |
| mamba_spatial | -0.89 | [-3.19, +1.47] | 0.522 | 1 | 10/10 | -0.89 ± 2.54 (3) |
| mamba_spatiotemporal | +1.24 | [-1.51, +4.11] | 0.177 | 1 | 14/6 | +1.24 ± 3.59 (3) |
| mamba_spatiotemporal_flowin | +1.31 | [-2.51, +5.41] | 0.596 | 1 | 11/9 | +1.31 ± 1.49 (3) |
| mamba_trajectory | +15.21 * | [+10.79, +19.61] | 1.34e-05 | 0.00016 | 18/2 | +15.21 ± 2.62 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_tube   source: xeval_fbms_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -6.22 * | [-9.30, -3.22] | 0.000232 | 0.00255 | 6/24 | -6.22 ± 2.03 (3) |
| conv_spatiotemporal | -9.66 * | [-13.22, -6.36] | 3.24e-06 | 4.53e-05 | 5/25 | -9.66 ± 0.06 (3) |
| conv_trajectory | -8.02 * | [-11.49, -4.60] | 7.91e-05 | 0.00103 | 5/25 | -8.02 ± 2.18 (3) |
| identity_spatiotemporal | -13.19 * | [-17.17, -9.15] | 1.42e-06 | 2.13e-05 | 4/26 | -13.19 ± 2.63 (3) |
| lti_spatiotemporal | -0.65 | [-2.47, +1.24] | 0.529 | 1 | 16/14 | -0.65 ± 1.37 (3) |
| lti_trajectory | +1.23 | [-1.79, +4.38] | 0.7 | 1 | 18/12 | +1.23 ± 1.36 (3) |
| mamba_bidir | +5.71 * | [+3.27, +8.19] | 0.000153 | 0.00183 | 24/6 | +5.71 ± 1.10 (3) |
| mamba_dualraster | +1.65 | [-0.73, +4.02] | 0.309 | 0.926 | 16/14 | +1.65 ± 1.50 (3) |
| mamba_dualtraj | +3.26 | [+0.54, +5.90] | 0.0221 | 0.155 | 21/9 | +3.26 ± 1.35 (3) |
| mamba_dualtube | +2.63 | [+0.89, +4.49] | 0.0093 | 0.0837 | 19/11 | +2.63 ± 1.85 (3) |
| mamba_hstack | +3.57 * | [+1.48, +5.84] | 0.000608 | 0.00608 | 24/6 | +3.57 ± 2.59 (3) |
| mamba_spatial | +2.23 | [-0.08, +4.32] | 0.0327 | 0.164 | 20/10 | +2.23 ± 3.05 (3) |
| mamba_spatiotemporal | +1.77 | [-0.25, +3.88] | 0.0767 | 0.307 | 18/12 | +1.77 ± 1.36 (3) |
| mamba_spatiotemporal_flowin | +2.56 | [+0.64, +4.85] | 0.0221 | 0.155 | 19/11 | +2.56 ± 0.50 (3) |
| mamba_trajectory | +3.91 | [+0.75, +7.13] | 0.00993 | 0.0837 | 22/8 | +3.91 ± 1.47 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_tube   source: xeval_segtrack_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -6.39 | [-12.17, -1.72] | 0.0295 | 0.266 | 4/10 | -6.39 ± 1.60 (3) |
| conv_spatiotemporal | -9.57 | [-16.37, -3.36] | 0.00854 | 0.094 | 3/11 | -9.57 ± 2.51 (3) |
| conv_trajectory | -4.60 | [-12.12, +2.53] | 0.426 | 1 | 6/8 | -4.60 ± 1.33 (3) |
| identity_spatiotemporal | -9.73 | [-17.03, -3.03] | 0.0134 | 0.134 | 2/12 | -9.73 ± 1.41 (3) |
| lti_spatiotemporal | -0.20 | [-4.23, +3.31] | 0.463 | 1 | 10/4 | -0.20 ± 1.80 (3) |
| lti_trajectory | +8.25 * | [+4.15, +12.98] | 0.000854 | 0.0128 | 13/1 | +8.25 ± 2.35 (3) |
| mamba_bidir | +8.22 * | [+3.91, +13.22] | 0.00122 | 0.0171 | 12/2 | +8.22 ± 1.09 (3) |
| mamba_dualraster | +2.47 | [-1.03, +6.06] | 0.135 | 0.812 | 10/4 | +2.47 ± 2.21 (3) |
| mamba_dualtraj | +9.19 * | [+3.62, +16.46] | 0.00232 | 0.0278 | 13/1 | +9.19 ± 2.45 (3) |
| mamba_dualtube | +2.04 | [-0.76, +5.23] | 0.426 | 1 | 7/7 | +2.04 ± 2.63 (3) |
| mamba_hstack | +2.84 | [-0.81, +6.70] | 0.173 | 0.863 | 9/5 | +2.84 ± 2.86 (3) |
| mamba_spatial | +3.75 | [+0.95, +6.80] | 0.0353 | 0.282 | 10/4 | +3.75 ± 1.66 (3) |
| mamba_spatiotemporal | +2.83 | [+0.01, +5.81] | 0.0906 | 0.634 | 10/4 | +2.83 ± 1.26 (3) |
| mamba_spatiotemporal_flowin | +0.17 | [-3.01, +3.10] | 0.715 | 1 | 8/6 | +0.17 ± 2.14 (3) |
| mamba_trajectory | +8.75 * | [+3.75, +15.59] | 0.00122 | 0.0171 | 12/2 | +8.75 ± 3.26 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: conv_trajectory   source: xeval_davis16_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -9.05 * | [-14.19, -4.28] | 0.00486 | 0.0486 | 6/14 | -9.05 ± 0.82 (3) |
| conv_spatiotemporal | -9.87 * | [-14.24, -5.96] | 0.000105 | 0.00126 | 4/16 | -9.87 ± 1.04 (3) |
| identity_spatiotemporal | -11.79 * | [-15.42, -8.38] | 1.91e-06 | 2.86e-05 | 0/20 | -11.79 ± 0.80 (3) |
| lti_spatiotemporal | -2.07 | [-7.67, +3.37] | 0.522 | 1 | 8/12 | -2.07 ± 0.47 (3) |
| lti_trajectory | +10.23 * | [+6.96, +13.44] | 1.91e-05 | 0.000248 | 19/1 | +10.23 ± 1.29 (3) |
| mamba_bidir | +4.86 | [-1.03, +10.42] | 0.0759 | 0.683 | 14/6 | +4.86 ± 1.53 (3) |
| mamba_dualraster | -0.43 | [-6.26, +5.23] | 0.841 | 1 | 11/9 | -0.43 ± 1.28 (3) |
| mamba_dualtraj | +15.43 * | [+11.14, +19.77] | 5.72e-06 | 8.01e-05 | 19/1 | +15.43 ± 1.39 (3) |
| mamba_dualtube | +0.39 | [-4.76, +5.48] | 0.956 | 1 | 10/10 | +0.39 ± 1.19 (3) |
| mamba_hstack | -0.86 | [-6.48, +4.77] | 0.927 | 1 | 9/11 | -0.86 ± 1.43 (3) |
| mamba_spatial | -2.05 | [-7.12, +2.60] | 0.622 | 1 | 9/11 | -2.05 ± 1.84 (3) |
| mamba_spatiotemporal | +0.08 | [-5.45, +5.55] | 0.898 | 1 | 10/10 | +0.08 ± 2.72 (3) |
| mamba_spatiotemporal_flowin | +0.09 | [-5.68, +5.78] | 1 | 1 | 10/10 | +0.09 ± 1.37 (3) |
| mamba_trajectory | +11.11 * | [+7.26, +14.79] | 0.000134 | 0.00147 | 16/4 | +11.11 ± 1.79 (3) |
| mamba_tube | -1.24 | [-6.13, +3.45] | 0.927 | 1 | 12/8 | -1.24 ± 2.15 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: conv_trajectory   source: xeval_davis16_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -7.89 | [-13.34, -2.78] | 0.0826 | 0.743 | 9/11 | -7.89 ± 0.30 (3) |
| conv_spatiotemporal | -7.99 | [-12.77, -3.44] | 0.0073 | 0.0803 | 5/15 | -7.99 ± 0.98 (3) |
| identity_spatiotemporal | -10.59 * | [-14.67, -6.64] | 0.000134 | 0.00174 | 4/16 | -10.59 ± 0.37 (3) |
| lti_spatiotemporal | +0.33 | [-5.94, +6.68] | 0.898 | 1 | 10/10 | +0.33 ± 0.24 (3) |
| lti_trajectory | +10.02 * | [+6.01, +14.18] | 0.000105 | 0.00147 | 19/1 | +10.02 ± 1.24 (3) |
| mamba_bidir | +6.29 | [+0.02, +12.13] | 0.0696 | 0.696 | 14/6 | +6.29 ± 1.94 (3) |
| mamba_dualraster | +1.37 | [-5.20, +8.08] | 0.522 | 1 | 12/8 | +1.37 ± 1.60 (3) |
| mamba_dualtraj | +14.64 * | [+9.38, +20.20] | 4.77e-05 | 0.000715 | 19/1 | +14.64 ± 1.19 (3) |
| mamba_dualtube | +2.01 | [-3.74, +7.82] | 0.596 | 1 | 10/10 | +2.01 ± 1.21 (3) |
| mamba_hstack | +0.89 | [-5.33, +7.35] | 0.812 | 1 | 9/11 | +0.89 ± 1.57 (3) |
| mamba_spatial | -0.24 | [-5.98, +5.71] | 0.927 | 1 | 10/10 | -0.24 ± 1.90 (3) |
| mamba_spatiotemporal | +1.90 | [-4.24, +8.22] | 0.43 | 1 | 13/7 | +1.90 ± 2.62 (3) |
| mamba_spatiotemporal_flowin | +1.85 | [-4.22, +7.76] | 0.571 | 1 | 11/9 | +1.85 ± 1.42 (3) |
| mamba_trajectory | +9.99 * | [+5.46, +14.75] | 0.000708 | 0.00849 | 16/4 | +9.99 ± 1.49 (3) |
| mamba_tube | +0.50 | [-5.00, +5.92] | 0.784 | 1 | 12/8 | +0.50 ± 2.85 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: conv_trajectory   source: xeval_davis16_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -10.21 * | [-15.33, -5.49] | 0.000851 | 0.00851 | 4/16 | -10.21 ± 1.36 (3) |
| conv_spatiotemporal | -11.76 * | [-16.37, -7.73] | 1.34e-05 | 0.00016 | 2/18 | -11.76 ± 1.17 (3) |
| identity_spatiotemporal | -13.00 * | [-16.95, -9.38] | 1.91e-06 | 2.86e-05 | 0/20 | -13.00 ± 1.34 (3) |
| lti_spatiotemporal | -4.46 | [-9.75, +0.39] | 0.133 | 1 | 7/13 | -4.46 ± 0.77 (3) |
| lti_trajectory | +10.43 * | [+7.39, +13.56] | 9.54e-06 | 0.000124 | 19/1 | +10.43 ± 1.40 (3) |
| mamba_bidir | +3.43 | [-2.62, +9.15] | 0.165 | 1 | 13/7 | +3.43 ± 1.15 (3) |
| mamba_dualraster | -2.23 | [-7.75, +2.95] | 0.729 | 1 | 10/10 | -2.23 ± 1.05 (3) |
| mamba_dualtraj | +16.22 * | [+12.45, +19.95] | 1.91e-06 | 2.86e-05 | 20/0 | +16.22 ± 1.70 (3) |
| mamba_dualtube | -1.22 | [-6.08, +3.39] | 0.812 | 1 | 10/10 | -1.22 ± 1.27 (3) |
| mamba_hstack | -2.60 | [-8.06, +2.63] | 0.498 | 1 | 9/11 | -2.60 ± 1.29 (3) |
| mamba_spatial | -3.86 | [-8.64, +0.56] | 0.202 | 1 | 8/12 | -3.86 ± 1.93 (3) |
| mamba_spatiotemporal | -1.74 | [-7.14, +3.41] | 0.869 | 1 | 10/10 | -1.74 ± 2.83 (3) |
| mamba_spatiotemporal_flowin | -1.67 | [-7.52, +4.02] | 0.648 | 1 | 9/11 | -1.67 ± 1.44 (3) |
| mamba_trajectory | +12.24 * | [+8.71, +15.66] | 1.34e-05 | 0.00016 | 18/2 | +12.24 ± 2.15 (3) |
| mamba_tube | -2.98 | [-7.45, +1.16] | 0.43 | 1 | 10/10 | -2.98 ± 1.45 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: conv_trajectory   source: xeval_fbms_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | +1.80 | [-1.80, +5.10] | 0.221 | 0.441 | 16/14 | +1.80 ± 1.15 (3) |
| conv_spatiotemporal | -1.64 | [-5.55, +1.71] | 0.887 | 0.887 | 16/14 | -1.64 ± 2.12 (3) |
| identity_spatiotemporal | -5.17 | [-9.69, -1.07] | 0.0384 | 0.115 | 11/19 | -5.17 ± 0.88 (3) |
| lti_spatiotemporal | +7.37 * | [+3.76, +10.78] | 4.97e-05 | 0.000248 | 26/4 | +7.37 ± 0.98 (3) |
| lti_trajectory | +9.25 * | [+6.54, +12.10] | 9.98e-07 | 1.2e-05 | 28/2 | +9.25 ± 1.67 (3) |
| mamba_bidir | +13.73 * | [+9.76, +17.96] | 1.3e-07 | 1.83e-06 | 28/2 | +13.73 ± 1.64 (3) |
| mamba_dualraster | +9.67 * | [+5.91, +13.74] | 1.6e-05 | 0.000112 | 24/6 | +9.67 ± 1.88 (3) |
| mamba_dualtraj | +11.28 * | [+7.97, +14.60] | 5.72e-07 | 7.43e-06 | 28/2 | +11.28 ± 2.56 (3) |
| mamba_dualtube | +10.65 * | [+6.88, +14.49] | 7.99e-06 | 7.2e-05 | 25/5 | +10.65 ± 1.31 (3) |
| mamba_hstack | +11.59 * | [+7.67, +15.78] | 3.24e-06 | 3.24e-05 | 25/5 | +11.59 ± 1.16 (3) |
| mamba_spatial | +10.25 * | [+6.51, +14.17] | 9.22e-06 | 7.38e-05 | 25/5 | +10.25 ± 2.12 (3) |
| mamba_spatiotemporal | +9.79 * | [+5.94, +13.71] | 2.37e-05 | 0.000142 | 25/5 | +9.79 ± 2.12 (3) |
| mamba_spatiotemporal_flowin | +10.58 * | [+7.03, +14.42] | 1.42e-06 | 1.56e-05 | 26/4 | +10.58 ± 1.68 (3) |
| mamba_trajectory | +11.93 * | [+8.23, +15.95] | 8.01e-08 | 1.2e-06 | 29/1 | +11.93 ± 1.12 (3) |
| mamba_tube | +8.02 * | [+4.57, +11.58] | 7.91e-05 | 0.000316 | 25/5 | +8.02 ± 2.18 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: conv_trajectory   source: xeval_segtrack_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -1.79 | [-8.52, +5.08] | 0.626 | 1 | 5/9 | -1.79 ± 2.12 (3) |
| conv_spatiotemporal | -4.97 | [-11.68, +1.63] | 0.217 | 1 | 5/9 | -4.97 ± 1.23 (3) |
| identity_spatiotemporal | -5.13 | [-12.93, +1.98] | 0.296 | 1 | 4/10 | -5.13 ± 0.91 (3) |
| lti_spatiotemporal | +4.40 | [-2.11, +11.72] | 0.391 | 1 | 7/7 | +4.40 ± 3.12 (3) |
| lti_trajectory | +12.85 | [+4.94, +21.43] | 0.0166 | 0.249 | 10/4 | +12.85 ± 1.26 (3) |
| mamba_bidir | +12.82 | [+4.18, +21.28] | 0.0676 | 0.812 | 8/6 | +12.82 ± 1.28 (3) |
| mamba_dualraster | +7.07 | [-0.76, +14.55] | 0.153 | 1 | 8/6 | +7.07 ± 1.88 (3) |
| mamba_dualtraj | +13.79 | [+3.85, +24.76] | 0.0295 | 0.384 | 10/4 | +13.79 ± 1.62 (3) |
| mamba_dualtube | +6.64 | [-1.11, +14.18] | 0.153 | 1 | 9/5 | +6.64 ± 1.67 (3) |
| mamba_hstack | +7.44 | [-0.35, +15.37] | 0.119 | 1 | 8/6 | +7.44 ± 2.89 (3) |
| mamba_spatial | +8.35 | [-0.22, +16.97] | 0.173 | 1 | 8/6 | +8.35 ± 1.88 (3) |
| mamba_spatiotemporal | +7.43 | [-0.96, +15.53] | 0.153 | 1 | 8/6 | +7.43 ± 2.54 (3) |
| mamba_spatiotemporal_flowin | +4.77 | [-1.36, +11.64] | 0.241 | 1 | 8/6 | +4.77 ± 1.18 (3) |
| mamba_trajectory | +13.35 | [+3.90, +23.51] | 0.0245 | 0.344 | 11/3 | +13.35 ± 2.25 (3) |
| mamba_tube | +4.60 | [-2.60, +12.16] | 0.426 | 1 | 8/6 | +4.60 ± 1.33 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: lti_trajectory   source: xeval_davis16_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -19.27 * | [-24.91, -13.68] | 9.54e-06 | 0.000124 | 1/19 | -19.27 ± 1.33 (3) |
| conv_spatiotemporal | -20.10 * | [-25.02, -15.34] | 1.91e-06 | 2.86e-05 | 0/20 | -20.10 ± 0.72 (3) |
| conv_trajectory | -10.23 * | [-13.54, -7.07] | 1.91e-05 | 0.000229 | 1/19 | -10.23 ± 1.29 (3) |
| identity_spatiotemporal | -22.02 * | [-26.78, -17.02] | 1.91e-06 | 2.86e-05 | 0/20 | -22.02 ± 1.05 (3) |
| lti_spatiotemporal | -12.29 * | [-17.38, -7.20] | 0.00021 | 0.0021 | 4/16 | -12.29 ± 1.63 (3) |
| mamba_bidir | -5.36 | [-10.73, -0.31] | 0.0696 | 0.139 | 7/13 | -5.36 ± 2.80 (3) |
| mamba_dualraster | -10.66 * | [-16.12, -5.14] | 0.00233 | 0.00698 | 4/16 | -10.66 ± 2.48 (3) |
| mamba_dualtraj | +5.20 * | [+2.84, +7.57] | 0.000586 | 0.00468 | 16/4 | +5.20 ± 0.52 (3) |
| mamba_dualtube | -9.83 * | [-14.39, -5.39] | 0.000708 | 0.00495 | 3/17 | -9.83 ± 1.18 (3) |
| mamba_hstack | -11.08 * | [-16.26, -6.04] | 0.000851 | 0.0051 | 4/16 | -11.08 ± 0.24 (3) |
| mamba_spatial | -12.28 * | [-16.97, -7.48] | 8.2e-05 | 0.000902 | 2/18 | -12.28 ± 2.91 (3) |
| mamba_spatiotemporal | -10.14 * | [-15.02, -5.27] | 0.00121 | 0.00605 | 4/16 | -10.14 ± 3.98 (3) |
| mamba_spatiotemporal_flowin | -10.13 * | [-15.29, -4.97] | 0.00169 | 0.00676 | 4/16 | -10.13 ± 0.26 (3) |
| mamba_trajectory | +0.89 | [-1.31, +3.15] | 0.596 | 0.596 | 9/11 | +0.89 ± 0.86 (3) |
| mamba_tube | -11.47 * | [-16.23, -6.91] | 0.00021 | 0.0021 | 3/17 | -11.47 ± 1.69 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: lti_trajectory   source: xeval_davis16_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -17.91 * | [-24.19, -11.39] | 6.29e-05 | 0.000818 | 1/19 | -17.91 ± 1.05 (3) |
| conv_spatiotemporal | -18.01 * | [-23.33, -12.79] | 9.54e-06 | 0.000143 | 1/19 | -18.01 ± 0.27 (3) |
| conv_trajectory | -10.02 * | [-14.28, -6.05] | 0.000105 | 0.00126 | 1/19 | -10.02 ± 1.24 (3) |
| identity_spatiotemporal | -20.61 * | [-26.09, -14.89] | 9.54e-06 | 0.000143 | 2/18 | -20.61 ± 0.87 (3) |
| lti_spatiotemporal | -9.70 * | [-15.11, -4.36] | 0.00486 | 0.034 | 4/16 | -9.70 ± 1.46 (3) |
| mamba_bidir | -3.73 | [-9.09, +1.74] | 0.261 | 0.522 | 8/12 | -3.73 ± 3.14 (3) |
| mamba_dualraster | -8.65 | [-14.50, -2.61] | 0.0136 | 0.0545 | 5/15 | -8.65 ± 2.75 (3) |
| mamba_dualtraj | +4.62 * | [+2.17, +7.16] | 0.00422 | 0.0338 | 14/6 | +4.62 ± 1.11 (3) |
| mamba_dualtube | -8.01 * | [-12.50, -3.54] | 0.00315 | 0.0284 | 3/17 | -8.01 ± 0.56 (3) |
| mamba_hstack | -9.13 * | [-14.43, -3.95] | 0.00558 | 0.034 | 4/16 | -9.13 ± 0.67 (3) |
| mamba_spatial | -10.26 * | [-15.38, -5.17] | 0.000708 | 0.00778 | 2/18 | -10.26 ± 2.89 (3) |
| mamba_spatiotemporal | -8.12 * | [-13.25, -3.09] | 0.00639 | 0.034 | 3/17 | -8.12 ± 3.85 (3) |
| mamba_spatiotemporal_flowin | -8.17 | [-13.56, -2.71] | 0.0153 | 0.0545 | 4/16 | -8.17 ± 0.95 (3) |
| mamba_trajectory | -0.03 | [-2.66, +2.61] | 0.898 | 0.898 | 8/12 | -0.03 ± 0.25 (3) |
| mamba_tube | -9.53 * | [-14.27, -4.54] | 0.000851 | 0.00851 | 3/17 | -9.53 ± 2.54 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: lti_trajectory   source: xeval_davis16_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -20.64 * | [-25.81, -15.37] | 1.91e-06 | 2.86e-05 | 0/20 | -20.64 ± 1.94 (3) |
| conv_spatiotemporal | -22.19 * | [-27.10, -17.56] | 1.91e-06 | 2.86e-05 | 0/20 | -22.19 ± 1.29 (3) |
| conv_trajectory | -10.43 * | [-13.67, -7.27] | 9.54e-06 | 0.000114 | 1/19 | -10.43 ± 1.40 (3) |
| identity_spatiotemporal | -23.42 * | [-27.77, -18.86] | 1.91e-06 | 2.86e-05 | 0/20 | -23.42 ± 1.69 (3) |
| lti_spatiotemporal | -14.89 * | [-19.79, -10.09] | 9.54e-06 | 0.000114 | 2/18 | -14.89 ± 1.98 (3) |
| mamba_bidir | -6.99 | [-12.33, -2.04] | 0.0296 | 0.0592 | 6/14 | -6.99 ± 2.54 (3) |
| mamba_dualraster | -12.66 * | [-18.10, -7.30] | 0.000261 | 0.00107 | 2/18 | -12.66 ± 2.41 (3) |
| mamba_dualtraj | +5.79 * | [+3.36, +8.37] | 0.000134 | 0.00107 | 17/3 | +5.79 ± 0.31 (3) |
| mamba_dualtube | -11.65 * | [-16.30, -7.09] | 0.000134 | 0.00107 | 2/18 | -11.65 ± 1.80 (3) |
| mamba_hstack | -13.03 * | [-18.16, -7.86] | 0.000168 | 0.00107 | 2/18 | -13.03 ± 0.19 (3) |
| mamba_spatial | -14.29 * | [-19.07, -9.82] | 9.54e-06 | 0.000114 | 1/19 | -14.29 ± 3.15 (3) |
| mamba_spatiotemporal | -12.17 * | [-17.00, -7.41] | 0.000134 | 0.00107 | 3/17 | -12.17 ± 4.14 (3) |
| mamba_spatiotemporal_flowin | -12.10 * | [-17.17, -7.20] | 0.000134 | 0.00107 | 3/17 | -12.10 ± 0.43 (3) |
| mamba_trajectory | +1.81 | [-0.14, +3.91] | 0.165 | 0.165 | 11/9 | +1.81 ± 1.56 (3) |
| mamba_tube | -13.41 * | [-18.13, -8.94] | 9.54e-06 | 0.000114 | 2/18 | -13.41 ± 1.09 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: lti_trajectory   source: xeval_fbms_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -7.46 * | [-11.93, -3.15] | 0.00104 | 0.0125 | 7/23 | -7.46 ± 0.87 (3) |
| conv_spatiotemporal | -10.89 * | [-15.29, -6.94] | 3.24e-06 | 4.53e-05 | 2/28 | -10.89 ± 1.32 (3) |
| conv_trajectory | -9.25 * | [-12.13, -6.50] | 9.98e-07 | 1.5e-05 | 2/28 | -9.25 ± 1.67 (3) |
| identity_spatiotemporal | -14.43 * | [-19.58, -9.50] | 3.79e-06 | 4.93e-05 | 3/27 | -14.43 ± 1.65 (3) |
| lti_spatiotemporal | -1.89 | [-5.31, +1.16] | 0.452 | 1 | 12/18 | -1.89 ± 0.75 (3) |
| mamba_bidir | +4.48 | [+0.99, +8.00] | 0.0577 | 0.635 | 18/12 | +4.48 ± 0.27 (3) |
| mamba_dualraster | +0.42 | [-2.76, +3.81] | 0.968 | 1 | 13/17 | +0.42 ± 0.24 (3) |
| mamba_dualtraj | +2.02 | [-0.28, +4.45] | 0.129 | 1 | 20/10 | +2.02 ± 0.92 (3) |
| mamba_dualtube | +1.40 | [-2.15, +5.05] | 0.49 | 1 | 15/15 | +1.40 ± 0.61 (3) |
| mamba_hstack | +2.34 | [-1.28, +6.09] | 0.339 | 1 | 15/15 | +2.34 ± 1.45 (3) |
| mamba_spatial | +0.99 | [-2.88, +4.93] | 0.761 | 1 | 15/15 | +0.99 ± 1.71 (3) |
| mamba_spatiotemporal | +0.54 | [-2.78, +3.97] | 0.903 | 1 | 15/15 | +0.54 ± 0.45 (3) |
| mamba_spatiotemporal_flowin | +1.32 | [-2.20, +4.89] | 0.349 | 1 | 18/12 | +1.32 ± 1.16 (3) |
| mamba_trajectory | +2.68 | [-0.49, +6.12] | 0.213 | 1 | 17/13 | +2.68 ± 1.78 (3) |
| mamba_tube | -1.23 | [-4.43, +1.70] | 0.7 | 1 | 12/18 | -1.23 ± 1.36 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: lti_trajectory   source: xeval_segtrack_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -14.64 * | [-23.95, -6.79] | 0.00061 | 0.00793 | 1/13 | -14.64 ± 2.29 (3) |
| conv_spatiotemporal | -17.83 * | [-27.19, -9.58] | 0.000244 | 0.00366 | 1/13 | -17.83 ± 1.49 (3) |
| conv_trajectory | -12.85 | [-21.47, -5.18] | 0.0166 | 0.149 | 4/10 | -12.85 ± 1.26 (3) |
| identity_spatiotemporal | -17.98 * | [-27.58, -9.27] | 0.000244 | 0.00366 | 1/13 | -17.98 ± 1.04 (3) |
| lti_spatiotemporal | -8.46 | [-15.87, -2.09] | 0.00854 | 0.0854 | 2/12 | -8.46 ± 3.98 (3) |
| mamba_bidir | -0.04 | [-4.94, +4.71] | 0.808 | 1 | 8/6 | -0.04 ± 1.65 (3) |
| mamba_dualraster | -5.79 | [-12.05, -0.14] | 0.104 | 0.728 | 4/10 | -5.79 ± 1.31 (3) |
| mamba_dualtraj | +0.93 | [-2.73, +4.95] | 0.626 | 1 | 8/6 | +0.93 ± 0.56 (3) |
| mamba_dualtube | -6.21 | [-12.38, -1.02] | 0.153 | 0.765 | 5/9 | -6.21 ± 0.44 (3) |
| mamba_hstack | -5.42 | [-10.93, +0.12] | 0.104 | 0.728 | 4/10 | -5.42 ± 4.07 (3) |
| mamba_spatial | -4.51 | [-9.45, +0.07] | 0.296 | 1 | 5/9 | -4.51 ± 1.88 (3) |
| mamba_spatiotemporal | -5.42 | [-10.23, -0.96] | 0.0906 | 0.725 | 5/9 | -5.42 ± 3.61 (3) |
| mamba_spatiotemporal_flowin | -8.09 * | [-14.96, -2.54] | 0.00305 | 0.0336 | 2/12 | -8.09 ± 2.04 (3) |
| mamba_trajectory | +0.50 | [-3.13, +4.17] | 0.761 | 1 | 8/6 | +0.50 ± 0.99 (3) |
| mamba_tube | -8.25 * | [-12.90, -4.10] | 0.000854 | 0.0103 | 1/13 | -8.25 ± 2.35 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_trajectory   source: xeval_davis16_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -20.16 * | [-25.87, -13.97] | 2.67e-05 | 0.000347 | 1/19 | -20.16 ± 1.38 (3) |
| conv_spatiotemporal | -20.99 * | [-26.31, -15.49] | 3.81e-06 | 5.72e-05 | 1/19 | -20.99 ± 0.77 (3) |
| conv_trajectory | -11.11 * | [-14.76, -7.24] | 0.000134 | 0.0016 | 4/16 | -11.11 ± 1.79 (3) |
| identity_spatiotemporal | -22.90 * | [-28.16, -17.23] | 9.54e-06 | 0.000134 | 2/18 | -22.90 ± 1.14 (3) |
| lti_spatiotemporal | -13.18 * | [-18.92, -7.38] | 0.000708 | 0.00495 | 3/17 | -13.18 ± 1.94 (3) |
| lti_trajectory | -0.89 | [-3.15, +1.27] | 0.596 | 0.596 | 11/9 | -0.89 ± 0.86 (3) |
| mamba_bidir | -6.25 | [-12.24, -0.42] | 0.0826 | 0.165 | 6/14 | -6.25 ± 3.13 (3) |
| mamba_dualraster | -11.55 * | [-17.29, -5.53] | 0.00169 | 0.00845 | 3/17 | -11.55 ± 3.07 (3) |
| mamba_dualtraj | +4.32 * | [+2.44, +6.38] | 0.000261 | 0.00261 | 17/3 | +4.32 ± 1.35 (3) |
| mamba_dualtube | -10.72 * | [-15.60, -5.97] | 0.000586 | 0.00468 | 3/17 | -10.72 ± 0.97 (3) |
| mamba_hstack | -11.97 * | [-17.46, -6.36] | 0.00102 | 0.0061 | 3/17 | -11.97 ± 1.02 (3) |
| mamba_spatial | -13.16 * | [-18.11, -7.94] | 0.00021 | 0.00231 | 2/18 | -13.16 ± 3.59 (3) |
| mamba_spatiotemporal | -11.03 * | [-16.67, -5.24] | 0.00199 | 0.00845 | 3/17 | -11.03 ± 4.49 (3) |
| mamba_spatiotemporal_flowin | -11.02 * | [-17.07, -5.07] | 0.00639 | 0.0192 | 5/15 | -11.02 ± 1.09 (3) |
| mamba_tube | -12.35 * | [-17.19, -7.43] | 0.000261 | 0.00261 | 2/18 | -12.35 ± 2.51 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_trajectory   source: xeval_davis16_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -17.87 * | [-24.63, -10.77] | 0.000322 | 0.00419 | 3/17 | -17.87 ± 1.29 (3) |
| conv_spatiotemporal | -17.97 * | [-23.95, -11.75] | 8.2e-05 | 0.00123 | 2/18 | -17.97 ± 0.51 (3) |
| conv_trajectory | -9.99 * | [-14.68, -5.36] | 0.000708 | 0.00778 | 4/16 | -9.99 ± 1.49 (3) |
| identity_spatiotemporal | -20.58 * | [-26.86, -13.74] | 0.000105 | 0.00147 | 2/18 | -20.58 ± 1.12 (3) |
| lti_spatiotemporal | -9.66 | [-15.49, -3.25] | 0.00639 | 0.0511 | 4/16 | -9.66 ± 1.71 (3) |
| lti_trajectory | +0.03 | [-2.64, +2.69] | 0.898 | 0.898 | 12/8 | +0.03 ± 0.25 (3) |
| mamba_bidir | -3.70 | [-9.94, +2.91] | 0.261 | 0.522 | 8/12 | -3.70 ± 3.39 (3) |
| mamba_dualraster | -8.62 | [-15.03, -2.20] | 0.0172 | 0.0859 | 4/16 | -8.62 ± 3.00 (3) |
| mamba_dualtraj | +4.65 * | [+2.42, +7.21] | 0.000483 | 0.00579 | 16/4 | +4.65 ± 1.27 (3) |
| mamba_dualtube | -7.98 | [-13.11, -2.66] | 0.00944 | 0.066 | 4/16 | -7.98 ± 0.65 (3) |
| mamba_hstack | -9.10 | [-15.10, -2.89] | 0.0107 | 0.066 | 4/16 | -9.10 ± 0.67 (3) |
| mamba_spatial | -10.23 * | [-15.58, -4.46] | 0.00365 | 0.0329 | 3/17 | -10.23 ± 3.12 (3) |
| mamba_spatiotemporal | -8.09 | [-14.13, -1.71] | 0.0215 | 0.0859 | 5/15 | -8.09 ± 4.10 (3) |
| mamba_spatiotemporal_flowin | -8.14 | [-14.71, -1.38] | 0.04 | 0.12 | 7/13 | -8.14 ± 1.05 (3) |
| mamba_tube | -9.49 * | [-14.82, -3.84] | 0.00315 | 0.0315 | 3/17 | -9.49 ± 2.57 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_trajectory   source: xeval_davis16_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -22.45 * | [-27.70, -17.07] | 3.81e-06 | 4.96e-05 | 1/19 | -22.45 ± 1.48 (3) |
| conv_spatiotemporal | -24.00 * | [-28.92, -19.03] | 1.91e-06 | 2.86e-05 | 0/20 | -24.00 ± 1.04 (3) |
| conv_trajectory | -12.24 * | [-15.61, -8.68] | 1.34e-05 | 0.00016 | 2/18 | -12.24 ± 2.15 (3) |
| identity_spatiotemporal | -25.23 * | [-29.94, -20.15] | 1.91e-06 | 2.86e-05 | 0/20 | -25.23 ± 1.18 (3) |
| lti_spatiotemporal | -16.70 * | [-22.06, -11.34] | 1.91e-05 | 0.000172 | 2/18 | -16.70 ± 2.18 (3) |
| lti_trajectory | -1.81 | [-3.85, +0.14] | 0.165 | 0.165 | 9/11 | -1.81 ± 1.56 (3) |
| mamba_bidir | -8.80 * | [-14.52, -3.29] | 0.0121 | 0.0242 | 6/14 | -8.80 ± 2.90 (3) |
| mamba_dualraster | -14.47 * | [-20.06, -8.77] | 0.000105 | 0.000629 | 3/17 | -14.47 ± 3.14 (3) |
| mamba_dualtraj | +3.98 * | [+2.39, +5.54] | 0.000168 | 0.000629 | 18/2 | +3.98 ± 1.49 (3) |
| mamba_dualtube | -13.46 * | [-18.24, -8.75] | 4.77e-05 | 0.000381 | 3/17 | -13.46 ± 1.38 (3) |
| mamba_hstack | -14.84 * | [-20.06, -9.50] | 6.29e-05 | 0.000441 | 3/17 | -14.84 ± 1.42 (3) |
| mamba_spatial | -16.10 * | [-20.90, -11.36] | 1.34e-05 | 0.00016 | 2/18 | -16.10 ± 4.07 (3) |
| mamba_spatiotemporal | -13.98 * | [-19.30, -8.75] | 0.000105 | 0.000629 | 3/17 | -13.98 ± 4.89 (3) |
| mamba_spatiotemporal_flowin | -13.91 * | [-19.66, -8.40] | 0.000105 | 0.000629 | 2/18 | -13.91 ± 1.14 (3) |
| mamba_tube | -15.21 * | [-19.80, -10.73] | 1.34e-05 | 0.00016 | 2/18 | -15.21 ± 2.62 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_trajectory   source: xeval_fbms_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -10.13 * | [-15.34, -5.09] | 0.00073 | 0.00876 | 5/25 | -10.13 ± 1.80 (3) |
| conv_spatiotemporal | -13.57 * | [-18.77, -8.61] | 6.92e-06 | 8.99e-05 | 4/26 | -13.57 ± 1.42 (3) |
| conv_trajectory | -11.93 * | [-15.97, -8.28] | 8.01e-08 | 1.2e-06 | 1/29 | -11.93 ± 1.12 (3) |
| identity_spatiotemporal | -17.10 * | [-22.95, -11.49] | 5.97e-06 | 8.36e-05 | 4/26 | -17.10 ± 1.93 (3) |
| lti_spatiotemporal | -4.56 | [-8.62, -0.75] | 0.0262 | 0.262 | 10/20 | -4.56 ± 1.11 (3) |
| lti_trajectory | -2.68 | [-6.14, +0.46] | 0.213 | 1 | 13/17 | -2.68 ± 1.78 (3) |
| mamba_bidir | +1.80 | [-3.04, +6.15] | 0.465 | 1 | 18/12 | +1.80 ± 1.59 (3) |
| mamba_dualraster | -2.26 | [-6.70, +1.77] | 0.428 | 1 | 12/18 | -2.26 ± 2.03 (3) |
| mamba_dualtraj | -0.65 | [-3.02, +1.71] | 0.626 | 1 | 14/16 | -0.65 ± 2.41 (3) |
| mamba_dualtube | -1.28 | [-5.46, +2.68] | 0.67 | 1 | 13/17 | -1.28 ± 1.80 (3) |
| mamba_hstack | -0.34 | [-4.47, +3.61] | 0.968 | 1 | 17/13 | -0.34 ± 2.10 (3) |
| mamba_spatial | -1.68 | [-6.28, +2.62] | 0.641 | 1 | 13/17 | -1.68 ± 2.95 (3) |
| mamba_spatiotemporal | -2.14 | [-6.49, +1.69] | 0.808 | 1 | 17/13 | -2.14 ± 2.12 (3) |
| mamba_spatiotemporal_flowin | -1.35 | [-5.20, +2.40] | 0.516 | 1 | 13/17 | -1.35 ± 1.02 (3) |
| mamba_tube | -3.91 | [-7.10, -0.80] | 0.00993 | 0.109 | 8/22 | -3.91 ± 1.47 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_trajectory   source: xeval_segtrack_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -15.14 * | [-25.54, -6.29] | 0.00232 | 0.0278 | 2/12 | -15.14 ± 2.83 (3) |
| conv_spatiotemporal | -18.33 * | [-29.08, -9.21] | 0.00061 | 0.00854 | 2/12 | -18.33 ± 2.23 (3) |
| conv_trajectory | -13.35 | [-23.53, -3.85] | 0.0245 | 0.245 | 3/11 | -13.35 ± 2.25 (3) |
| identity_spatiotemporal | -18.48 * | [-29.27, -8.99] | 0.000244 | 0.00366 | 1/13 | -18.48 ± 1.87 (3) |
| lti_spatiotemporal | -8.95 | [-18.68, -1.33] | 0.0494 | 0.445 | 5/9 | -8.95 ± 4.78 (3) |
| lti_trajectory | -0.50 | [-4.07, +3.20] | 0.761 | 1 | 6/8 | -0.50 ± 0.99 (3) |
| mamba_bidir | -0.54 | [-6.18, +4.94] | 0.855 | 1 | 8/6 | -0.54 ± 2.40 (3) |
| mamba_dualraster | -6.29 | [-13.85, +0.33] | 0.268 | 1 | 5/9 | -6.29 ± 1.60 (3) |
| mamba_dualtraj | +0.43 | [-2.03, +2.80] | 0.583 | 1 | 8/6 | +0.43 ± 0.86 (3) |
| mamba_dualtube | -6.71 | [-14.73, -0.15] | 0.135 | 1 | 5/9 | -6.71 ± 0.63 (3) |
| mamba_hstack | -5.92 | [-12.26, +0.24] | 0.135 | 1 | 5/9 | -5.92 ± 5.02 (3) |
| mamba_spatial | -5.00 | [-11.18, -0.08] | 0.217 | 1 | 6/8 | -5.00 ± 2.41 (3) |
| mamba_spatiotemporal | -5.92 | [-12.16, -0.38] | 0.153 | 1 | 6/8 | -5.92 ± 4.51 (3) |
| mamba_spatiotemporal_flowin | -8.59 | [-17.58, -1.60] | 0.0203 | 0.223 | 3/11 | -8.59 ± 2.92 (3) |
| mamba_tube | -8.75 * | [-15.50, -3.71] | 0.00122 | 0.0159 | 2/12 | -8.75 ± 3.26 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_dualraster   source: xeval_davis16_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -8.62 * | [-12.41, -4.89] | 0.000395 | 0.00474 | 4/16 | -8.62 ± 1.96 (3) |
| conv_spatiotemporal | -9.44 * | [-13.34, -5.54] | 0.000322 | 0.00419 | 2/18 | -9.44 ± 2.32 (3) |
| conv_trajectory | +0.43 | [-5.34, +6.24] | 0.841 | 1 | 9/11 | +0.43 ± 1.28 (3) |
| identity_spatiotemporal | -11.36 * | [-15.69, -7.04] | 0.000168 | 0.00235 | 2/18 | -11.36 ± 2.04 (3) |
| lti_spatiotemporal | -1.64 | [-3.64, +0.35] | 0.231 | 1 | 6/14 | -1.64 ± 1.30 (3) |
| lti_trajectory | +10.66 * | [+5.20, +16.18] | 0.00233 | 0.0209 | 16/4 | +10.66 ± 2.48 (3) |
| mamba_bidir | +5.30 * | [+2.67, +7.98] | 0.00143 | 0.0158 | 16/4 | +5.30 ± 1.05 (3) |
| mamba_dualtraj | +15.86 * | [+10.41, +21.25] | 0.000105 | 0.00157 | 19/1 | +15.86 ± 2.40 (3) |
| mamba_dualtube | +0.82 | [-1.17, +2.78] | 0.312 | 1 | 12/8 | +0.82 ± 2.41 (3) |
| mamba_hstack | -0.42 | [-1.98, +1.11] | 0.622 | 1 | 10/10 | -0.42 ± 2.56 (3) |
| mamba_spatial | -1.62 | [-3.71, +0.54] | 0.189 | 1 | 8/12 | -1.62 ± 0.66 (3) |
| mamba_spatiotemporal | +0.51 | [-1.32, +2.20] | 0.368 | 1 | 14/6 | +0.51 ± 1.53 (3) |
| mamba_spatiotemporal_flowin | +0.52 | [-3.44, +4.72] | 0.985 | 1 | 10/10 | +0.52 ± 2.48 (3) |
| mamba_trajectory | +11.55 * | [+5.57, +17.41] | 0.00169 | 0.0169 | 17/3 | +11.55 ± 3.07 (3) |
| mamba_tube | -0.81 | [-2.96, +1.49] | 0.202 | 1 | 7/13 | -0.81 ± 2.64 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_dualraster   source: xeval_davis16_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -9.25 * | [-13.90, -4.64] | 0.000851 | 0.0111 | 3/17 | -9.25 ± 1.89 (3) |
| conv_spatiotemporal | -9.35 * | [-13.88, -4.86] | 0.00102 | 0.0122 | 3/17 | -9.35 ± 2.52 (3) |
| conv_trajectory | -1.37 | [-7.94, +5.29] | 0.522 | 1 | 8/12 | -1.37 ± 1.60 (3) |
| identity_spatiotemporal | -11.96 * | [-17.43, -6.58] | 0.00021 | 0.00315 | 2/18 | -11.96 ± 1.94 (3) |
| lti_spatiotemporal | -1.04 | [-3.20, +1.02] | 0.409 | 1 | 10/10 | -1.04 ± 1.47 (3) |
| lti_trajectory | +8.65 | [+2.77, +14.42] | 0.0136 | 0.136 | 15/5 | +8.65 ± 2.75 (3) |
| mamba_bidir | +4.92 | [+2.12, +7.66] | 0.00486 | 0.0535 | 17/3 | +4.92 ± 1.46 (3) |
| mamba_dualtraj | +13.27 * | [+7.63, +18.83] | 0.000261 | 0.00366 | 19/1 | +13.27 ± 2.10 (3) |
| mamba_dualtube | +0.64 | [-1.61, +2.79] | 0.368 | 1 | 11/9 | +0.64 ± 2.81 (3) |
| mamba_hstack | -0.48 | [-2.22, +1.23] | 0.756 | 1 | 11/9 | -0.48 ± 2.83 (3) |
| mamba_spatial | -1.61 | [-3.61, +0.45] | 0.133 | 1 | 8/12 | -1.61 ± 0.62 (3) |
| mamba_spatiotemporal | +0.53 | [-1.49, +2.41] | 0.388 | 1 | 14/6 | +0.53 ± 1.38 (3) |
| mamba_spatiotemporal_flowin | +0.48 | [-3.82, +4.74] | 0.784 | 1 | 11/9 | +0.48 ± 2.47 (3) |
| mamba_trajectory | +8.62 | [+2.23, +14.76] | 0.0172 | 0.155 | 16/4 | +8.62 ± 3.00 (3) |
| mamba_tube | -0.87 | [-3.16, +1.49] | 0.245 | 1 | 7/13 | -0.87 ± 3.21 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_dualraster   source: xeval_davis16_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -7.98 * | [-11.34, -4.82] | 0.000105 | 0.00147 | 2/18 | -7.98 ± 2.03 (3) |
| conv_spatiotemporal | -9.53 * | [-13.28, -5.74] | 0.000261 | 0.00287 | 2/18 | -9.53 ± 2.11 (3) |
| conv_trajectory | +2.23 | [-2.97, +7.79] | 0.729 | 1 | 10/10 | +2.23 ± 1.05 (3) |
| identity_spatiotemporal | -10.76 * | [-14.36, -6.98] | 0.000134 | 0.0016 | 2/18 | -10.76 ± 2.15 (3) |
| lti_spatiotemporal | -2.23 | [-4.22, -0.27] | 0.0759 | 0.607 | 7/13 | -2.23 ± 1.13 (3) |
| lti_trajectory | +12.66 * | [+7.39, +18.01] | 0.000261 | 0.00287 | 18/2 | +12.66 ± 2.41 (3) |
| mamba_bidir | +5.67 * | [+3.00, +8.48] | 0.000483 | 0.00434 | 16/4 | +5.67 ± 0.71 (3) |
| mamba_dualtraj | +18.45 * | [+12.96, +23.96] | 9.54e-06 | 0.000143 | 19/1 | +18.45 ± 2.71 (3) |
| mamba_dualtube | +1.01 | [-0.94, +2.95] | 0.33 | 1 | 12/8 | +1.01 ± 2.00 (3) |
| mamba_hstack | -0.37 | [-1.90, +1.13] | 0.648 | 1 | 10/10 | -0.37 ± 2.32 (3) |
| mamba_spatial | -1.63 | [-4.10, +0.75] | 0.261 | 1 | 9/11 | -1.63 ± 0.96 (3) |
| mamba_spatiotemporal | +0.49 | [-1.23, +2.13] | 0.368 | 1 | 12/8 | +0.49 ± 1.78 (3) |
| mamba_spatiotemporal_flowin | +0.56 | [-3.26, +4.57] | 0.956 | 1 | 10/10 | +0.56 ± 2.49 (3) |
| mamba_trajectory | +14.47 * | [+8.93, +20.10] | 0.000105 | 0.00147 | 17/3 | +14.47 ± 3.14 (3) |
| mamba_tube | -0.74 | [-2.88, +1.57] | 0.177 | 1 | 6/14 | -0.74 ± 2.09 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_dualraster   source: xeval_fbms_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -7.87 * | [-11.35, -4.44] | 1.82e-05 | 0.000219 | 4/26 | -7.87 ± 0.97 (3) |
| conv_spatiotemporal | -11.31 * | [-15.31, -7.68] | 9.98e-07 | 1.4e-05 | 3/27 | -11.31 ± 1.47 (3) |
| conv_trajectory | -9.67 * | [-13.63, -5.88] | 1.6e-05 | 0.000208 | 6/24 | -9.67 ± 1.88 (3) |
| identity_spatiotemporal | -14.84 * | [-19.26, -10.48] | 4.71e-07 | 7.07e-06 | 2/28 | -14.84 ± 1.77 (3) |
| lti_spatiotemporal | -2.30 | [-4.77, +0.06] | 0.184 | 1 | 12/18 | -2.30 ± 0.99 (3) |
| lti_trajectory | -0.42 | [-3.86, +2.90] | 0.968 | 1 | 17/13 | -0.42 ± 0.24 (3) |
| mamba_bidir | +4.06 * | [+2.17, +6.07] | 0.000153 | 0.00168 | 24/6 | +4.06 ± 0.47 (3) |
| mamba_dualtraj | +1.61 | [-1.47, +4.78] | 0.349 | 1 | 16/14 | +1.61 ± 0.79 (3) |
| mamba_dualtube | +0.98 | [-0.66, +2.62] | 0.28 | 1 | 19/11 | +0.98 ± 0.71 (3) |
| mamba_hstack | +1.92 | [+0.30, +3.55] | 0.0497 | 0.497 | 19/11 | +1.92 ± 1.53 (3) |
| mamba_spatial | +0.57 | [-1.54, +2.71] | 0.584 | 1 | 17/13 | +0.57 ± 1.64 (3) |
| mamba_spatiotemporal | +0.12 | [-1.07, +1.27] | 0.543 | 1 | 19/11 | +0.12 ± 0.31 (3) |
| mamba_spatiotemporal_flowin | +0.91 | [-0.90, +2.50] | 0.124 | 1 | 21/9 | +0.91 ± 1.36 (3) |
| mamba_trajectory | +2.26 | [-1.78, +6.48] | 0.428 | 1 | 18/12 | +2.26 ± 2.03 (3) |
| mamba_tube | -1.65 | [-4.04, +0.69] | 0.309 | 1 | 14/16 | -1.65 ± 1.50 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_dualraster   source: xeval_segtrack_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -8.85 | [-13.37, -4.43] | 0.00671 | 0.0873 | 4/10 | -8.85 ± 1.27 (3) |
| conv_spatiotemporal | -12.04 * | [-17.38, -6.86] | 0.000854 | 0.0128 | 2/12 | -12.04 ± 2.68 (3) |
| conv_trajectory | -7.07 | [-14.68, +0.66] | 0.153 | 1 | 6/8 | -7.07 ± 1.88 (3) |
| identity_spatiotemporal | -12.19 | [-18.60, -6.20] | 0.00403 | 0.0564 | 3/11 | -12.19 ± 0.99 (3) |
| lti_spatiotemporal | -2.67 | [-5.50, -0.23] | 0.104 | 1 | 5/9 | -2.67 ± 3.37 (3) |
| lti_trajectory | +5.79 | [+0.22, +12.13] | 0.104 | 1 | 10/4 | +5.79 ± 1.31 (3) |
| mamba_bidir | +5.75 | [+2.59, +9.31] | 0.00671 | 0.0873 | 10/4 | +5.75 ± 1.13 (3) |
| mamba_dualtraj | +6.72 | [+0.10, +14.37] | 0.104 | 1 | 10/4 | +6.72 ± 0.85 (3) |
| mamba_dualtube | -0.42 | [-2.90, +1.76] | 0.903 | 1 | 8/6 | -0.42 ± 1.14 (3) |
| mamba_hstack | +0.37 | [-5.19, +5.32] | 0.761 | 1 | 8/6 | +0.37 ± 4.70 (3) |
| mamba_spatial | +1.28 | [-2.78, +5.55] | 0.67 | 1 | 8/6 | +1.28 ± 0.85 (3) |
| mamba_spatiotemporal | +0.37 | [-1.33, +2.23] | 0.903 | 1 | 6/8 | +0.37 ± 3.32 (3) |
| mamba_spatiotemporal_flowin | -2.30 | [-5.50, +0.49] | 0.241 | 1 | 5/9 | -2.30 ± 3.00 (3) |
| mamba_trajectory | +6.29 | [-0.26, +13.89] | 0.268 | 1 | 9/5 | +6.29 ± 1.60 (3) |
| mamba_tube | -2.47 | [-6.00, +1.14] | 0.135 | 1 | 4/10 | -2.47 ± 2.21 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir   source: xeval_davis16_w4   metric: auto   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -13.91 * | [-17.22, -10.75] | 1.91e-06 | 2.86e-05 | 0/20 | -13.91 ± 1.77 (3) |
| conv_spatiotemporal | -14.74 * | [-18.01, -11.36] | 5.72e-06 | 8.01e-05 | 1/19 | -14.74 ± 2.36 (3) |
| conv_trajectory | -4.86 | [-10.41, +1.00] | 0.0759 | 0.209 | 6/14 | -4.86 ± 1.53 (3) |
| identity_spatiotemporal | -16.65 * | [-20.34, -12.82] | 5.72e-06 | 8.01e-05 | 1/19 | -16.65 ± 1.98 (3) |
| lti_spatiotemporal | -6.93 * | [-9.47, -4.44] | 0.000134 | 0.00147 | 3/17 | -6.93 ± 1.20 (3) |
| lti_trajectory | +5.36 | [+0.25, +10.76] | 0.0696 | 0.209 | 13/7 | +5.36 ± 2.80 (3) |
| mamba_dualraster | -5.30 * | [-7.88, -2.66] | 0.00143 | 0.0115 | 4/16 | -5.30 ± 1.05 (3) |
| mamba_dualtraj | +10.57 * | [+5.08, +16.31] | 0.00121 | 0.0109 | 17/3 | +10.57 ± 2.90 (3) |
| mamba_dualtube | -4.47 * | [-6.86, -1.85] | 0.00315 | 0.0158 | 3/17 | -4.47 ± 2.25 (3) |
| mamba_hstack | -5.72 * | [-8.41, -2.87] | 0.00143 | 0.0115 | 3/17 | -5.72 ± 2.95 (3) |
| mamba_spatial | -6.91 * | [-9.34, -4.51] | 1.91e-05 | 0.000229 | 2/18 | -6.91 ± 1.61 (3) |
| mamba_spatiotemporal | -4.78 * | [-7.10, -2.20] | 0.00199 | 0.0119 | 4/16 | -4.78 ± 1.53 (3) |
| mamba_spatiotemporal_flowin | -4.77 | [-8.20, -1.21] | 0.0172 | 0.0687 | 4/16 | -4.77 ± 2.89 (3) |
| mamba_trajectory | +6.25 | [+0.34, +12.10] | 0.0826 | 0.209 | 14/6 | +6.25 ± 3.13 (3) |
| mamba_tube | -6.10 * | [-8.52, -3.66] | 0.000261 | 0.00261 | 3/17 | -6.10 ± 3.46 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir   source: xeval_davis16_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -14.18 * | [-17.88, -10.77] | 1.91e-06 | 2.86e-05 | 0/20 | -14.18 ± 2.10 (3) |
| conv_spatiotemporal | -14.28 * | [-18.01, -10.68] | 5.72e-06 | 8.01e-05 | 1/19 | -14.28 ± 2.88 (3) |
| conv_trajectory | -6.29 | [-12.17, -0.31] | 0.0696 | 0.209 | 6/14 | -6.29 ± 1.94 (3) |
| identity_spatiotemporal | -16.88 * | [-21.06, -12.63] | 5.72e-06 | 8.01e-05 | 1/19 | -16.88 ± 2.29 (3) |
| lti_spatiotemporal | -5.97 * | [-8.55, -3.30] | 0.000586 | 0.00644 | 2/18 | -5.97 ± 1.70 (3) |
| lti_trajectory | +3.73 | [-1.75, +9.14] | 0.261 | 0.522 | 12/8 | +3.73 ± 3.14 (3) |
| mamba_dualraster | -4.92 * | [-7.61, -2.19] | 0.00486 | 0.0292 | 3/17 | -4.92 ± 1.46 (3) |
| mamba_dualtraj | +8.35 * | [+2.30, +14.02] | 0.00944 | 0.0472 | 16/4 | +8.35 ± 2.99 (3) |
| mamba_dualtube | -4.28 * | [-6.83, -1.51] | 0.00315 | 0.0252 | 4/16 | -4.28 ± 2.94 (3) |
| mamba_hstack | -5.40 * | [-8.00, -2.57] | 0.00169 | 0.0152 | 3/17 | -5.40 ± 3.51 (3) |
| mamba_spatial | -6.53 * | [-9.23, -3.94] | 8.2e-05 | 0.000984 | 3/17 | -6.53 ± 2.07 (3) |
| mamba_spatiotemporal | -4.39 * | [-7.00, -1.63] | 0.00315 | 0.0252 | 5/15 | -4.39 ± 1.06 (3) |
| mamba_spatiotemporal_flowin | -4.44 | [-7.94, -0.88] | 0.0172 | 0.0687 | 4/16 | -4.44 ± 3.29 (3) |
| mamba_trajectory | +3.70 | [-2.93, +9.88] | 0.261 | 0.522 | 12/8 | +3.70 ± 3.39 (3) |
| mamba_tube | -5.80 * | [-7.96, -3.43] | 0.000851 | 0.00851 | 4/16 | -5.80 ± 4.44 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir   source: xeval_davis16_w4   metric: F   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -13.65 * | [-16.87, -10.53] | 1.91e-06 | 2.86e-05 | 0/20 | -13.65 ± 1.57 (3) |
| conv_spatiotemporal | -15.19 * | [-18.71, -11.62] | 5.72e-06 | 7.44e-05 | 1/19 | -15.19 ± 1.87 (3) |
| conv_trajectory | -3.43 | [-9.20, +2.63] | 0.165 | 0.165 | 7/13 | -3.43 ± 1.15 (3) |
| identity_spatiotemporal | -16.43 * | [-20.21, -12.55] | 1.91e-06 | 2.86e-05 | 0/20 | -16.43 ± 1.77 (3) |
| lti_spatiotemporal | -7.90 * | [-10.72, -5.27] | 1.34e-05 | 0.00016 | 2/18 | -7.90 ± 0.72 (3) |
| lti_trajectory | +6.99 | [+2.11, +12.29] | 0.0296 | 0.0592 | 14/6 | +6.99 ± 2.54 (3) |
| mamba_dualraster | -5.67 * | [-8.49, -3.01] | 0.000483 | 0.00386 | 4/16 | -5.67 ± 0.71 (3) |
| mamba_dualtraj | +12.78 * | [+7.53, +18.60] | 0.000168 | 0.00168 | 17/3 | +12.78 ± 2.83 (3) |
| mamba_dualtube | -4.66 * | [-7.40, -1.85] | 0.00233 | 0.0119 | 3/17 | -4.66 ± 1.59 (3) |
| mamba_hstack | -6.03 * | [-9.03, -3.05] | 0.000851 | 0.00595 | 2/18 | -6.03 ± 2.41 (3) |
| mamba_spatial | -7.30 * | [-9.84, -4.84] | 1.34e-05 | 0.00016 | 1/19 | -7.30 ± 1.54 (3) |
| mamba_spatiotemporal | -5.17 * | [-7.71, -2.68] | 0.00199 | 0.0119 | 5/15 | -5.17 ± 2.06 (3) |
| mamba_spatiotemporal_flowin | -5.10 * | [-8.84, -1.36] | 0.0107 | 0.0428 | 4/16 | -5.10 ± 2.50 (3) |
| mamba_trajectory | +8.80 * | [+3.57, +14.38] | 0.0121 | 0.0428 | 14/6 | +8.80 ± 2.90 (3) |
| mamba_tube | -6.41 * | [-9.34, -3.70] | 0.000261 | 0.00235 | 3/17 | -6.41 ± 2.51 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir   source: xeval_fbms_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -11.93 * | [-15.35, -8.54] | 8.01e-08 | 1.04e-06 | 2/28 | -11.93 ± 1.02 (3) |
| conv_spatiotemporal | -15.37 * | [-19.67, -11.36] | 9.31e-09 | 1.4e-07 | 1/29 | -15.37 ± 1.06 (3) |
| conv_trajectory | -13.73 * | [-17.87, -9.68] | 1.3e-07 | 1.56e-06 | 2/28 | -13.73 ± 1.64 (3) |
| identity_spatiotemporal | -18.90 * | [-23.41, -14.61] | 9.31e-09 | 1.4e-07 | 1/29 | -18.90 ± 1.76 (3) |
| lti_spatiotemporal | -6.36 * | [-9.14, -3.72] | 7.06e-05 | 0.000776 | 6/24 | -6.36 ± 0.67 (3) |
| lti_trajectory | -4.48 | [-8.19, -1.00] | 0.0577 | 0.173 | 12/18 | -4.48 ± 0.27 (3) |
| mamba_dualraster | -4.06 * | [-6.05, -2.17] | 0.000153 | 0.00153 | 6/24 | -4.06 ± 0.47 (3) |
| mamba_dualtraj | -2.45 | [-6.10, +1.10] | 0.371 | 0.741 | 16/14 | -2.45 ± 0.92 (3) |
| mamba_dualtube | -3.08 * | [-5.20, -1.06] | 0.00538 | 0.0323 | 8/22 | -3.08 ± 0.79 (3) |
| mamba_hstack | -2.14 | [-4.19, +0.04] | 0.0106 | 0.053 | 6/24 | -2.14 ± 1.61 (3) |
| mamba_spatial | -3.48 * | [-5.53, -1.49] | 0.00256 | 0.0205 | 9/21 | -3.48 ± 1.96 (3) |
| mamba_spatiotemporal | -3.94 * | [-6.17, -1.73] | 0.00322 | 0.0226 | 8/22 | -3.94 ± 0.54 (3) |
| mamba_spatiotemporal_flowin | -3.15 | [-5.68, -0.62] | 0.0277 | 0.111 | 10/20 | -3.15 ± 0.89 (3) |
| mamba_trajectory | -1.80 | [-6.21, +2.83] | 0.465 | 0.741 | 12/18 | -1.80 ± 1.59 (3) |
| mamba_tube | -5.71 * | [-8.19, -3.21] | 0.000153 | 0.00153 | 6/24 | -5.71 ± 1.10 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_bidir   source: xeval_segtrack_w4   metric: J   (Δ in points ×100)   Holm family: 15 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -14.60 * | [-21.27, -8.73] | 0.000244 | 0.00366 | 1/13 | -14.60 ± 0.84 (3) |
| conv_spatiotemporal | -17.79 * | [-24.45, -11.43] | 0.000244 | 0.00366 | 1/13 | -17.79 ± 2.45 (3) |
| conv_trajectory | -12.82 | [-21.38, -4.28] | 0.0676 | 0.271 | 6/8 | -12.82 ± 1.28 (3) |
| identity_spatiotemporal | -17.94 * | [-24.85, -11.35] | 0.000244 | 0.00366 | 1/13 | -17.94 ± 0.62 (3) |
| lti_spatiotemporal | -8.42 * | [-14.40, -3.67] | 0.00232 | 0.0255 | 3/11 | -8.42 ± 2.38 (3) |
| lti_trajectory | +0.04 | [-4.63, +5.09] | 0.808 | 1 | 6/8 | +0.04 ± 1.65 (3) |
| mamba_dualraster | -5.75 * | [-9.26, -2.65] | 0.00671 | 0.0472 | 4/10 | -5.75 ± 1.13 (3) |
| mamba_dualtraj | +0.97 | [-3.82, +6.29] | 1 | 1 | 7/7 | +0.97 ± 1.55 (3) |
| mamba_dualtube | -6.17 * | [-10.84, -2.60] | 0.00232 | 0.0255 | 2/12 | -6.17 ± 1.79 (3) |
| mamba_hstack | -5.38 | [-11.29, -0.76] | 0.0107 | 0.0645 | 2/12 | -5.38 ± 3.77 (3) |
| mamba_spatial | -4.47 | [-8.36, -0.91] | 0.0295 | 0.148 | 3/11 | -4.47 ± 0.66 (3) |
| mamba_spatiotemporal | -5.38 * | [-8.34, -2.69] | 0.00525 | 0.0472 | 4/10 | -5.38 ± 2.20 (3) |
| mamba_spatiotemporal_flowin | -8.05 * | [-13.96, -3.33] | 0.00525 | 0.0472 | 3/11 | -8.05 ± 2.45 (3) |
| mamba_trajectory | +0.54 | [-4.88, +6.26] | 0.855 | 1 | 6/8 | +0.54 ± 2.40 (3) |
| mamba_tube | -8.22 * | [-13.00, -3.87] | 0.00122 | 0.0146 | 2/12 | -8.22 ± 1.09 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal_varT   source: xeval_davis16_w4   metric: auto   (Δ in points ×100)   Holm family: 5 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_dualtraj | +19.40 * | [+14.39, +24.09] | 9.54e-06 | 4.77e-05 | 19/1 | +19.40 ± 2.89 (3) |
| mamba_dualtraj_varT | +14.77 * | [+10.45, +18.58] | 1.91e-05 | 7.63e-05 | 18/2 | +14.77 ± 1.35 (3) |
| mamba_spatiotemporal | +4.05 * | [+2.21, +6.10] | 0.000261 | 0.000315 | 17/3 | +4.05 ± 1.26 (3) |
| mamba_trajectory | +15.09 * | [+9.57, +20.50] | 0.000134 | 0.000315 | 17/3 | +15.09 ± 3.27 (3) |
| mamba_trajectory_varT | +13.37 * | [+8.14, +18.46] | 0.000105 | 0.000315 | 17/3 | +13.37 ± 2.85 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal_varT   source: xeval_davis16   metric: auto   (Δ in points ×100)   Holm family: 5 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_dualtraj | +15.42 * | [+10.46, +20.49] | 1.91e-05 | 9.54e-05 | 18/2 | +15.42 ± 3.57 (3) |
| mamba_dualtraj_varT | +14.77 * | [+9.81, +19.11] | 4.77e-05 | 0.000191 | 18/2 | +14.77 ± 1.04 (3) |
| mamba_spatiotemporal | +4.20 * | [+2.29, +6.32] | 0.000395 | 0.00118 | 17/3 | +4.20 ± 1.17 (3) |
| mamba_trajectory | +5.51 | [+0.02, +11.55] | 0.0759 | 0.0759 | 14/6 | +5.51 ± 2.11 (3) |
| mamba_trajectory_varT | +10.90 * | [+6.21, +15.35] | 0.000586 | 0.00118 | 17/3 | +10.90 ± 2.90 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal_varT   source: xeval_davis16_clip16   metric: auto   (Δ in points ×100)   Holm family: 5 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| mamba_dualtraj | +4.52 | [-0.38, +9.71] | 0.189 | 0.246 | 11/9 | +4.52 ± 7.77 (3) |
| mamba_dualtraj_varT | +6.15 | [+0.78, +11.20] | 0.04 | 0.12 | 15/5 | +6.15 ± 5.89 (3) |
| mamba_spatiotemporal | +4.32 * | [+2.38, +6.48] | 0.000261 | 0.00105 | 17/3 | +4.32 ± 1.04 (3) |
| mamba_trajectory | -16.13 * | [-21.96, -10.18] | 0.000105 | 0.000525 | 2/18 | -16.13 ± 3.72 (3) |
| mamba_trajectory_varT | +3.30 | [-0.84, +7.27] | 0.123 | 0.246 | 14/6 | +3.30 ± 1.84 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
