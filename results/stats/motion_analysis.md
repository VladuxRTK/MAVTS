# Gain vs motion (reference mamba_spatiotemporal, main window W=4)

Motion in % of image width per frame, averaged over annotated frames. Exploratory: Spearman rho, 95% bootstrap CI over sequences.

| dataset | n | median obj_rel | median camera | median size % |
|---|---|---|---|---|
| DAVIS | 20 | 1.52 | 1.51 | 8.6 |
| FBMS | 30 | 0.53 | 0.51 | 10.2 |

| variant | feature | DAVIS rho [CI] | FBMS rho [CI] | pooled rho [CI] |
|---|---|---|---|---|
| mamba_trajectory | obj_rel | -0.11 [-0.48, +0.30] | +0.22 [-0.16, +0.57] | +0.25 [-0.02, +0.51] |
| mamba_trajectory | camera | -0.25 [-0.63, +0.28] | +0.31 [-0.07, +0.63] | +0.17 [-0.13, +0.46] |
| mamba_trajectory | size | -0.33 [-0.70, +0.17] | -0.57 [-0.74, -0.29] | -0.49 [-0.68, -0.22] |
| mamba_dualtraj | obj_rel | -0.04 [-0.44, +0.36] | +0.10 [-0.29, +0.49] | +0.34 [+0.08, +0.57] |
| mamba_dualtraj | camera | -0.15 [-0.58, +0.36] | +0.22 [-0.16, +0.56] | +0.25 [-0.06, +0.53] |
| mamba_dualtraj | size | -0.32 [-0.73, +0.23] | -0.55 [-0.79, -0.21] | -0.48 [-0.71, -0.18] |
| mamba_bidir | obj_rel | +0.05 [-0.45, +0.52] | -0.05 [-0.44, +0.34] | +0.02 [-0.26, +0.32] |
| mamba_bidir | camera | +0.01 [-0.40, +0.47] | +0.05 [-0.37, +0.43] | +0.01 [-0.27, +0.32] |
| mamba_bidir | size | +0.09 [-0.36, +0.53] | +0.29 [-0.08, +0.60] | +0.21 [-0.08, +0.48] |
