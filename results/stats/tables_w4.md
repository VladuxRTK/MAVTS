| variant | seeds | params | J_mean | F_mean | JF_mean | J_recall | J_decay | flicker_err | T_self | FPS | mem (MB) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| attention_spatiotemporal | 3 | 784K | 42.9 ± 1.0 | 35.0 ± 1.2 | 38.9 ± 1.0 | 42.4 ± 2.1 | 1.2 ± 1.2 | 14.4 ± 0.3 | 74.3 ± 0.2 | 419.1 | 1278 |
| conv_spatiotemporal | 3 | 784K | 42.8 ± 0.4 | 33.4 ± 0.5 | 38.1 ± 0.4 | 42.0 ± 2.1 | 0.9 ± 1.1 | 15.0 ± 0.2 | 70.3 ± 0.4 | 374.1 | 1278 |
| conv_trajectory | 3 | 784K | 50.8 ± 1.1 | 45.2 ± 1.2 | 48.0 ± 1.1 | 54.2 ± 2.8 | 1.8 ± 0.9 | 15.4 ± 0.5 | 67.9 ± 1.0 | 125.0 | 1285 |
| identity_spatiotemporal | 3 | 624K | 40.2 ± 0.7 | 32.2 ± 0.9 | 36.2 ± 0.8 | 34.4 ± 1.2 | 0.9 ± 1.0 | 14.6 ± 0.5 | 70.5 ± 1.3 | 625.0 | 1277 |
| lti_spatiotemporal | 3 | 778K | 51.1 ± 1.3 | 40.7 ± 1.5 | 45.9 ± 1.4 | 54.2 ± 4.3 | -2.0 ± 1.0 | 11.9 ± 0.2 | 73.2 ± 0.3 | 317.2 | 1278 |
| lti_trajectory | 3 | 778K | 60.8 ± 0.4 | 55.6 ± 0.8 | 58.2 ± 0.3 | 72.1 ± 1.1 | 3.0 ± 3.7 | 11.6 ± 0.2 | 71.7 ± 0.2 | 114.2 | 1284 |
| mamba_bidir | 3 | 943K | 57.1 ± 3.0 | 48.6 ± 2.2 | 52.8 ± 2.6 | 64.0 ± 4.5 | 0.6 ± 1.0 | 10.9 ± 1.0 | 73.0 ± 0.8 | 216.7 | 1279 |
| mamba_dualraster | 3 | 943K | 52.1 ± 2.5 | 43.0 ± 2.3 | 47.6 ± 2.4 | 58.4 ± 3.5 | -0.9 ± 0.4 | 12.1 ± 0.9 | 72.6 ± 1.3 | 219.1 | 1279 |
| mamba_dualtraj | 3 | 943K | 65.4 ± 0.8 | 61.4 ± 0.9 | 63.4 ± 0.8 | 77.7 ± 2.0 | 2.1 ± 2.7 | 11.2 ± 0.6 | 71.8 ± 0.7 | 98.3 | 1285 |
| mamba_dualtraj_varT | 3 | 943K | 61.1 ± 1.8 | 56.5 ± 3.1 | 58.8 ± 2.4 | 71.1 ± 3.1 | 1.2 ± 2.0 | 10.9 ± 0.4 | 72.7 ± 0.5 | – | – |
| mamba_dualtube | 3 | 943K | 52.8 ± 0.8 | 44.0 ± 1.0 | 48.4 ± 0.9 | 58.6 ± 2.6 | -0.3 ± 1.5 | 11.7 ± 0.5 | 72.7 ± 0.3 | 212.1 | 1279 |
| mamba_hstack | 3 | 784K | 51.7 ± 0.5 | 42.6 ± 0.6 | 47.1 ± 0.5 | 55.2 ± 1.7 | -1.9 ± 1.6 | 11.8 ± 0.1 | 73.1 ± 1.3 | 295.7 | 1278 |
| mamba_spatial | 3 | 784K | 50.5 ± 2.6 | 41.3 ± 3.2 | 45.9 ± 2.9 | 54.8 ± 2.8 | -0.9 ± 1.9 | 12.2 ± 0.6 | 73.1 ± 1.2 | 387.5 | 1278 |
| mamba_spatiotemporal | 3 | 784K | 52.7 ± 3.6 | 43.5 ± 4.1 | 48.1 ± 3.8 | 56.9 ± 5.7 | -0.1 ± 2.6 | 11.7 ± 0.6 | 73.1 ± 0.7 | 311.8 | 1278 |
| mamba_spatiotemporal_flowin | 3 | 784K | 52.6 ± 0.6 | 43.5 ± 0.5 | 48.1 ± 0.5 | 55.7 ± 1.9 | -1.1 ± 0.9 | 11.3 ± 0.8 | 74.2 ± 0.4 | 116.5 | 1284 |
| mamba_spatiotemporal_varT | 3 | 784K | 48.8 ± 3.2 | 39.3 ± 2.2 | 44.0 ± 2.7 | 49.6 ± 6.1 | -3.1 ± 4.0 | 11.6 ± 0.2 | 74.1 ± 0.3 | – | – |
| mamba_trajectory | 3 | 784K | 60.8 ± 0.6 | 57.4 ± 1.0 | 59.1 ± 0.8 | 72.9 ± 1.2 | -0.6 ± 2.6 | 12.1 ± 0.5 | 70.8 ± 0.5 | 113.2 | 1284 |
| mamba_trajectory_varT | 3 | 784K | 59.2 ± 1.3 | 55.5 ± 0.4 | 57.4 ± 0.8 | 69.8 ± 2.6 | -0.5 ± 0.7 | 12.5 ± 0.9 | 71.1 ± 1.3 | – | – |
| mamba_tube | 3 | 784K | 51.3 ± 2.3 | 42.2 ± 1.7 | 46.7 ± 1.9 | 56.3 ± 2.8 | 0.9 ± 0.7 | 12.5 ± 1.1 | 72.4 ± 1.1 | 296.6 | 1278 |

\begin{tabular}{l r c c c c c c c c c }
\toprule
Variant & Params & $\mathcal{J}$\,$\uparrow$ & $\mathcal{F}$\,$\uparrow$ & $\mathcal{J}\&\mathcal{F}$\,$\uparrow$ & $\mathcal{J}_R$\,$\uparrow$ & $\mathcal{J}_D$\,$\downarrow$ & Flicker err\,$\downarrow$ & $T_{self}$ & FPS & Mem (MB) \\
\midrule
attention-spatiotemporal & 784K & 42.9 $\pm$ 1.0 & 35.0 $\pm$ 1.2 & 38.9 $\pm$ 1.0 & 42.4 $\pm$ 2.1 & 1.2 $\pm$ 1.2 & 14.4 $\pm$ 0.3 & 74.3 $\pm$ 0.2 & 419.1 & 1278 \\
conv-spatiotemporal & 784K & 42.8 $\pm$ 0.4 & 33.4 $\pm$ 0.5 & 38.1 $\pm$ 0.4 & 42.0 $\pm$ 2.1 & 0.9 $\pm$ 1.1 & 15.0 $\pm$ 0.2 & 70.3 $\pm$ 0.4 & 374.1 & 1278 \\
conv-trajectory & 784K & 50.8 $\pm$ 1.1 & 45.2 $\pm$ 1.2 & 48.0 $\pm$ 1.1 & 54.2 $\pm$ 2.8 & 1.8 $\pm$ 0.9 & 15.4 $\pm$ 0.5 & 67.9 $\pm$ 1.0 & 125.0 & 1285 \\
identity-spatiotemporal & 624K & 40.2 $\pm$ 0.7 & 32.2 $\pm$ 0.9 & 36.2 $\pm$ 0.8 & 34.4 $\pm$ 1.2 & 0.9 $\pm$ 1.0 & 14.6 $\pm$ 0.5 & 70.5 $\pm$ 1.3 & 625.0 & 1277 \\
lti-spatiotemporal & 778K & 51.1 $\pm$ 1.3 & 40.7 $\pm$ 1.5 & 45.9 $\pm$ 1.4 & 54.2 $\pm$ 4.3 & -2.0 $\pm$ 1.0 & 11.9 $\pm$ 0.2 & 73.2 $\pm$ 0.3 & 317.2 & 1278 \\
lti-trajectory & 778K & 60.8 $\pm$ 0.4 & 55.6 $\pm$ 0.8 & 58.2 $\pm$ 0.3 & 72.1 $\pm$ 1.1 & 3.0 $\pm$ 3.7 & 11.6 $\pm$ 0.2 & 71.7 $\pm$ 0.2 & 114.2 & 1284 \\
mamba-bidir & 943K & 57.1 $\pm$ 3.0 & 48.6 $\pm$ 2.2 & 52.8 $\pm$ 2.6 & 64.0 $\pm$ 4.5 & 0.6 $\pm$ 1.0 & 10.9 $\pm$ 1.0 & 73.0 $\pm$ 0.8 & 216.7 & 1279 \\
mamba-dualraster & 943K & 52.1 $\pm$ 2.5 & 43.0 $\pm$ 2.3 & 47.6 $\pm$ 2.4 & 58.4 $\pm$ 3.5 & -0.9 $\pm$ 0.4 & 12.1 $\pm$ 0.9 & 72.6 $\pm$ 1.3 & 219.1 & 1279 \\
mamba-dualtraj & 943K & 65.4 $\pm$ 0.8 & 61.4 $\pm$ 0.9 & 63.4 $\pm$ 0.8 & 77.7 $\pm$ 2.0 & 2.1 $\pm$ 2.7 & 11.2 $\pm$ 0.6 & 71.8 $\pm$ 0.7 & 98.3 & 1285 \\
mamba-dualtraj-varT & 943K & 61.1 $\pm$ 1.8 & 56.5 $\pm$ 3.1 & 58.8 $\pm$ 2.4 & 71.1 $\pm$ 3.1 & 1.2 $\pm$ 2.0 & 10.9 $\pm$ 0.4 & 72.7 $\pm$ 0.5 & – & – \\
mamba-dualtube & 943K & 52.8 $\pm$ 0.8 & 44.0 $\pm$ 1.0 & 48.4 $\pm$ 0.9 & 58.6 $\pm$ 2.6 & -0.3 $\pm$ 1.5 & 11.7 $\pm$ 0.5 & 72.7 $\pm$ 0.3 & 212.1 & 1279 \\
mamba-hstack & 784K & 51.7 $\pm$ 0.5 & 42.6 $\pm$ 0.6 & 47.1 $\pm$ 0.5 & 55.2 $\pm$ 1.7 & -1.9 $\pm$ 1.6 & 11.8 $\pm$ 0.1 & 73.1 $\pm$ 1.3 & 295.7 & 1278 \\
mamba-spatial & 784K & 50.5 $\pm$ 2.6 & 41.3 $\pm$ 3.2 & 45.9 $\pm$ 2.9 & 54.8 $\pm$ 2.8 & -0.9 $\pm$ 1.9 & 12.2 $\pm$ 0.6 & 73.1 $\pm$ 1.2 & 387.5 & 1278 \\
mamba-spatiotemporal & 784K & 52.7 $\pm$ 3.6 & 43.5 $\pm$ 4.1 & 48.1 $\pm$ 3.8 & 56.9 $\pm$ 5.7 & -0.1 $\pm$ 2.6 & 11.7 $\pm$ 0.6 & 73.1 $\pm$ 0.7 & 311.8 & 1278 \\
mamba-spatiotemporal-flowin & 784K & 52.6 $\pm$ 0.6 & 43.5 $\pm$ 0.5 & 48.1 $\pm$ 0.5 & 55.7 $\pm$ 1.9 & -1.1 $\pm$ 0.9 & 11.3 $\pm$ 0.8 & 74.2 $\pm$ 0.4 & 116.5 & 1284 \\
mamba-spatiotemporal-varT & 784K & 48.8 $\pm$ 3.2 & 39.3 $\pm$ 2.2 & 44.0 $\pm$ 2.7 & 49.6 $\pm$ 6.1 & -3.1 $\pm$ 4.0 & 11.6 $\pm$ 0.2 & 74.1 $\pm$ 0.3 & – & – \\
mamba-trajectory & 784K & 60.8 $\pm$ 0.6 & 57.4 $\pm$ 1.0 & 59.1 $\pm$ 0.8 & 72.9 $\pm$ 1.2 & -0.6 $\pm$ 2.6 & 12.1 $\pm$ 0.5 & 70.8 $\pm$ 0.5 & 113.2 & 1284 \\
mamba-trajectory-varT & 784K & 59.2 $\pm$ 1.3 & 55.5 $\pm$ 0.4 & 57.4 $\pm$ 0.8 & 69.8 $\pm$ 2.6 & -0.5 $\pm$ 0.7 & 12.5 $\pm$ 0.9 & 71.1 $\pm$ 1.3 & – & – \\
mamba-tube & 784K & 51.3 $\pm$ 2.3 & 42.2 $\pm$ 1.7 & 46.7 $\pm$ 1.9 & 56.3 $\pm$ 2.8 & 0.9 $\pm$ 0.7 & 12.5 $\pm$ 1.1 & 72.4 $\pm$ 1.1 & 296.6 & 1278 \\
\bottomrule
\end{tabular}

(values ×100; std = sample std over seeds; split = DAVIS16 val; checkpoint = last ; source = xeval_davis16_w4)
(FPS of flow-based variants includes optical flow; '*' = flow time NOT included -- rerun benchmark)

### Cross-dataset (×100, mean ± std over seeds)

| variant | davis16 J&F | davis16_w4 J&F | fbms J | fbms_w4 J | segtrack J | segtrack_w4 J |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | 40.0 ± 0.5 | 38.9 ± 1.0 | 43.1 ± 0.7 | 42.5 ± 0.7 | 33.5 ± 1.9 | 32.6 ± 1.5 |
| conv_spatiotemporal | 37.9 ± 0.5 | 38.1 ± 0.4 | 38.2 ± 1.2 | 39.1 ± 1.3 | 30.7 ± 2.2 | 29.4 ± 1.9 |
| conv_trajectory | 38.1 ± 2.0 | 48.0 ± 1.1 | 38.7 ± 1.5 | 40.7 ± 1.5 | 33.7 ± 1.3 | 34.4 ± 1.0 |
| identity_spatiotemporal | 36.3 ± 0.8 | 36.2 ± 0.8 | 35.7 ± 1.5 | 35.5 ± 1.5 | 29.4 ± 0.3 | 29.2 ± 0.3 |
| lti_spatiotemporal | 46.0 ± 1.5 | 45.9 ± 1.4 | 48.1 ± 0.6 | 48.1 ± 0.5 | 38.8 ± 3.2 | 38.8 ± 3.2 |
| lti_trajectory | 50.8 ± 1.7 | 58.2 ± 0.3 | 47.5 ± 0.8 | 50.0 ± 0.2 | 44.6 ± 0.7 | 47.2 ± 0.8 |
| mamba_bidir | 53.0 ± 2.7 | 52.8 ± 2.6 | 54.4 ± 0.2 | 54.4 ± 0.3 | 47.2 ± 0.9 | 47.2 ± 0.8 |
| mamba_dualraster | 47.7 ± 2.4 | 47.6 ± 2.4 | 50.2 ± 0.4 | 50.4 ± 0.5 | 41.2 ± 1.0 | 41.4 ± 0.9 |
| mamba_dualtraj | 59.4 ± 3.8 | 63.4 ± 0.8 | 49.3 ± 3.0 | 52.0 ± 1.1 | 45.0 ± 0.5 | 48.2 ± 0.8 |
| mamba_dualtraj_varT | 58.8 ± 1.9 | 58.8 ± 2.4 | 50.2 ± 2.1 | 51.7 ± 0.4 | 50.6 ± 1.2 | 51.4 ± 0.4 |
| mamba_dualtube | 47.0 ± 1.3 | 48.4 ± 0.9 | 45.5 ± 2.0 | 51.4 ± 0.5 | 39.3 ± 0.7 | 41.0 ± 1.0 |
| mamba_hstack | 43.3 ± 2.5 | 47.1 ± 0.5 | 47.1 ± 3.0 | 52.3 ± 1.3 | 39.6 ± 6.5 | 41.8 ± 3.9 |
| mamba_spatial | 46.1 ± 2.9 | 45.9 ± 2.9 | 50.9 ± 1.7 | 50.9 ± 1.7 | 42.7 ± 1.1 | 42.7 ± 1.1 |
| mamba_spatiotemporal | 48.2 ± 3.8 | 48.1 ± 3.8 | 50.4 ± 0.8 | 50.5 ± 0.7 | 41.7 ± 3.2 | 41.8 ± 2.9 |
| mamba_spatiotemporal_flowin | 48.6 ± 0.6 | 48.1 ± 0.5 | 51.3 ± 1.2 | 51.3 ± 1.1 | 39.1 ± 2.0 | 39.1 ± 2.1 |
| mamba_spatiotemporal_varT | 44.0 ± 2.8 | 44.0 ± 2.7 | 48.7 ± 1.4 | 48.8 ± 1.4 | 39.2 ± 1.3 | 39.3 ± 1.4 |
| mamba_trajectory | 49.5 ± 1.2 | 59.1 ± 0.8 | 44.1 ± 3.2 | 52.6 ± 1.6 | 41.1 ± 3.1 | 47.7 ± 1.6 |
| mamba_trajectory_varT | 54.9 ± 0.9 | 57.4 ± 0.8 | 49.5 ± 1.3 | 50.0 ± 2.2 | 48.9 ± 2.0 | 48.7 ± 1.5 |
| mamba_tube | 40.2 ± 2.0 | 46.7 ± 1.9 | 40.2 ± 2.4 | 48.7 ± 1.3 | 33.4 ± 3.5 | 39.0 ± 1.7 |

\begin{tabular}{l c c c c c c }
\toprule
Variant & davis16 J\&F & davis16-w4 J\&F & fbms J & fbms-w4 J & segtrack J & segtrack-w4 J \\
\midrule
attention-spatiotemporal & 40.0 $\pm$ 0.5 & 38.9 $\pm$ 1.0 & 43.1 $\pm$ 0.7 & 42.5 $\pm$ 0.7 & 33.5 $\pm$ 1.9 & 32.6 $\pm$ 1.5 \\
conv-spatiotemporal & 37.9 $\pm$ 0.5 & 38.1 $\pm$ 0.4 & 38.2 $\pm$ 1.2 & 39.1 $\pm$ 1.3 & 30.7 $\pm$ 2.2 & 29.4 $\pm$ 1.9 \\
conv-trajectory & 38.1 $\pm$ 2.0 & 48.0 $\pm$ 1.1 & 38.7 $\pm$ 1.5 & 40.7 $\pm$ 1.5 & 33.7 $\pm$ 1.3 & 34.4 $\pm$ 1.0 \\
identity-spatiotemporal & 36.3 $\pm$ 0.8 & 36.2 $\pm$ 0.8 & 35.7 $\pm$ 1.5 & 35.5 $\pm$ 1.5 & 29.4 $\pm$ 0.3 & 29.2 $\pm$ 0.3 \\
lti-spatiotemporal & 46.0 $\pm$ 1.5 & 45.9 $\pm$ 1.4 & 48.1 $\pm$ 0.6 & 48.1 $\pm$ 0.5 & 38.8 $\pm$ 3.2 & 38.8 $\pm$ 3.2 \\
lti-trajectory & 50.8 $\pm$ 1.7 & 58.2 $\pm$ 0.3 & 47.5 $\pm$ 0.8 & 50.0 $\pm$ 0.2 & 44.6 $\pm$ 0.7 & 47.2 $\pm$ 0.8 \\
mamba-bidir & 53.0 $\pm$ 2.7 & 52.8 $\pm$ 2.6 & 54.4 $\pm$ 0.2 & 54.4 $\pm$ 0.3 & 47.2 $\pm$ 0.9 & 47.2 $\pm$ 0.8 \\
mamba-dualraster & 47.7 $\pm$ 2.4 & 47.6 $\pm$ 2.4 & 50.2 $\pm$ 0.4 & 50.4 $\pm$ 0.5 & 41.2 $\pm$ 1.0 & 41.4 $\pm$ 0.9 \\
mamba-dualtraj & 59.4 $\pm$ 3.8 & 63.4 $\pm$ 0.8 & 49.3 $\pm$ 3.0 & 52.0 $\pm$ 1.1 & 45.0 $\pm$ 0.5 & 48.2 $\pm$ 0.8 \\
mamba-dualtraj-varT & 58.8 $\pm$ 1.9 & 58.8 $\pm$ 2.4 & 50.2 $\pm$ 2.1 & 51.7 $\pm$ 0.4 & 50.6 $\pm$ 1.2 & 51.4 $\pm$ 0.4 \\
mamba-dualtube & 47.0 $\pm$ 1.3 & 48.4 $\pm$ 0.9 & 45.5 $\pm$ 2.0 & 51.4 $\pm$ 0.5 & 39.3 $\pm$ 0.7 & 41.0 $\pm$ 1.0 \\
mamba-hstack & 43.3 $\pm$ 2.5 & 47.1 $\pm$ 0.5 & 47.1 $\pm$ 3.0 & 52.3 $\pm$ 1.3 & 39.6 $\pm$ 6.5 & 41.8 $\pm$ 3.9 \\
mamba-spatial & 46.1 $\pm$ 2.9 & 45.9 $\pm$ 2.9 & 50.9 $\pm$ 1.7 & 50.9 $\pm$ 1.7 & 42.7 $\pm$ 1.1 & 42.7 $\pm$ 1.1 \\
mamba-spatiotemporal & 48.2 $\pm$ 3.8 & 48.1 $\pm$ 3.8 & 50.4 $\pm$ 0.8 & 50.5 $\pm$ 0.7 & 41.7 $\pm$ 3.2 & 41.8 $\pm$ 2.9 \\
mamba-spatiotemporal-flowin & 48.6 $\pm$ 0.6 & 48.1 $\pm$ 0.5 & 51.3 $\pm$ 1.2 & 51.3 $\pm$ 1.1 & 39.1 $\pm$ 2.0 & 39.1 $\pm$ 2.1 \\
mamba-spatiotemporal-varT & 44.0 $\pm$ 2.8 & 44.0 $\pm$ 2.7 & 48.7 $\pm$ 1.4 & 48.8 $\pm$ 1.4 & 39.2 $\pm$ 1.3 & 39.3 $\pm$ 1.4 \\
mamba-trajectory & 49.5 $\pm$ 1.2 & 59.1 $\pm$ 0.8 & 44.1 $\pm$ 3.2 & 52.6 $\pm$ 1.6 & 41.1 $\pm$ 3.1 & 47.7 $\pm$ 1.6 \\
mamba-trajectory-varT & 54.9 $\pm$ 0.9 & 57.4 $\pm$ 0.8 & 49.5 $\pm$ 1.3 & 50.0 $\pm$ 2.2 & 48.9 $\pm$ 2.0 & 48.7 $\pm$ 1.5 \\
mamba-tube & 40.2 $\pm$ 2.0 & 46.7 $\pm$ 1.9 & 40.2 $\pm$ 2.4 & 48.7 $\pm$ 1.3 & 33.4 $\pm$ 3.5 & 39.0 $\pm$ 1.7 \\
\bottomrule
\end{tabular}

### Robustness (DAVIS16) (×100, mean ± std over seeds)

| variant | davis16_clip16 J&F | davis16_clip4 J&F | davis16_altflow J&F | davis16_altflow_w4 J&F | davis16_zeroflow J&F | davis16_zeroflow_w4 J&F |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | 39.7 ± 0.5 | 38.9 ± 1.0 | – | – | – | – |
| conv_spatiotemporal | 37.9 ± 0.6 | 38.1 ± 0.4 | – | – | – | – |
| conv_trajectory | 33.2 ± 1.9 | 48.0 ± 1.1 | 37.9 ± 2.2 | 48.0 ± 1.3 | 24.8 ± 0.4 | 28.9 ± 3.6 |
| identity_spatiotemporal | 36.4 ± 0.8 | 36.2 ± 0.8 | – | – | – | – |
| lti_spatiotemporal | 46.1 ± 1.5 | 45.9 ± 1.4 | – | – | – | – |
| lti_trajectory | 39.5 ± 2.5 | 58.2 ± 0.3 | 50.6 ± 2.2 | 59.0 ± 0.4 | 33.1 ± 0.9 | 36.0 ± 2.8 |
| mamba_bidir | 53.1 ± 2.7 | 52.8 ± 2.6 | – | – | – | – |
| mamba_dualraster | 47.8 ± 2.4 | 47.6 ± 2.4 | – | – | – | – |
| mamba_dualtraj | 48.6 ± 8.8 | 63.4 ± 0.8 | 59.5 ± 3.7 | 63.9 ± 0.7 | 37.6 ± 2.4 | 39.0 ± 3.0 |
| mamba_dualtraj_varT | 50.2 ± 6.9 | 58.8 ± 2.4 | 58.9 ± 2.2 | 60.0 ± 1.8 | 39.0 ± 4.5 | 38.7 ± 4.1 |
| mamba_dualtube | 33.9 ± 2.6 | 48.4 ± 0.9 | – | – | – | – |
| mamba_hstack | 32.0 ± 6.6 | 47.1 ± 0.5 | – | – | – | – |
| mamba_spatial | 46.1 ± 2.9 | 45.9 ± 2.9 | – | – | – | – |
| mamba_spatiotemporal | 48.3 ± 3.8 | 48.1 ± 3.8 | – | – | – | – |
| mamba_spatiotemporal_flowin | 48.9 ± 0.6 | 48.1 ± 0.5 | 47.3 ± 0.5 | 46.8 ± 0.4 | 42.8 ± 0.4 | 42.5 ± 0.5 |
| mamba_spatiotemporal_varT | 44.0 ± 2.9 | 44.0 ± 2.7 | – | – | – | – |
| mamba_trajectory | 27.9 ± 1.2 | 59.1 ± 0.8 | 49.4 ± 1.3 | 60.0 ± 1.0 | 31.0 ± 1.7 | 36.0 ± 1.3 |
| mamba_trajectory_varT | 47.3 ± 2.9 | 57.4 ± 0.8 | 55.2 ± 1.5 | 58.0 ± 0.8 | 33.7 ± 1.4 | 34.3 ± 1.1 |
| mamba_tube | 22.5 ± 8.8 | 46.7 ± 1.9 | – | – | – | – |

\begin{tabular}{l c c c c c c }
\toprule
Variant & davis16-clip16 J\&F & davis16-clip4 J\&F & davis16-altflow J\&F & davis16-altflow-w4 J\&F & davis16-zeroflow J\&F & davis16-zeroflow-w4 J\&F \\
\midrule
attention-spatiotemporal & 39.7 $\pm$ 0.5 & 38.9 $\pm$ 1.0 & – & – & – & – \\
conv-spatiotemporal & 37.9 $\pm$ 0.6 & 38.1 $\pm$ 0.4 & – & – & – & – \\
conv-trajectory & 33.2 $\pm$ 1.9 & 48.0 $\pm$ 1.1 & 37.9 $\pm$ 2.2 & 48.0 $\pm$ 1.3 & 24.8 $\pm$ 0.4 & 28.9 $\pm$ 3.6 \\
identity-spatiotemporal & 36.4 $\pm$ 0.8 & 36.2 $\pm$ 0.8 & – & – & – & – \\
lti-spatiotemporal & 46.1 $\pm$ 1.5 & 45.9 $\pm$ 1.4 & – & – & – & – \\
lti-trajectory & 39.5 $\pm$ 2.5 & 58.2 $\pm$ 0.3 & 50.6 $\pm$ 2.2 & 59.0 $\pm$ 0.4 & 33.1 $\pm$ 0.9 & 36.0 $\pm$ 2.8 \\
mamba-bidir & 53.1 $\pm$ 2.7 & 52.8 $\pm$ 2.6 & – & – & – & – \\
mamba-dualraster & 47.8 $\pm$ 2.4 & 47.6 $\pm$ 2.4 & – & – & – & – \\
mamba-dualtraj & 48.6 $\pm$ 8.8 & 63.4 $\pm$ 0.8 & 59.5 $\pm$ 3.7 & 63.9 $\pm$ 0.7 & 37.6 $\pm$ 2.4 & 39.0 $\pm$ 3.0 \\
mamba-dualtraj-varT & 50.2 $\pm$ 6.9 & 58.8 $\pm$ 2.4 & 58.9 $\pm$ 2.2 & 60.0 $\pm$ 1.8 & 39.0 $\pm$ 4.5 & 38.7 $\pm$ 4.1 \\
mamba-dualtube & 33.9 $\pm$ 2.6 & 48.4 $\pm$ 0.9 & – & – & – & – \\
mamba-hstack & 32.0 $\pm$ 6.6 & 47.1 $\pm$ 0.5 & – & – & – & – \\
mamba-spatial & 46.1 $\pm$ 2.9 & 45.9 $\pm$ 2.9 & – & – & – & – \\
mamba-spatiotemporal & 48.3 $\pm$ 3.8 & 48.1 $\pm$ 3.8 & – & – & – & – \\
mamba-spatiotemporal-flowin & 48.9 $\pm$ 0.6 & 48.1 $\pm$ 0.5 & 47.3 $\pm$ 0.5 & 46.8 $\pm$ 0.4 & 42.8 $\pm$ 0.4 & 42.5 $\pm$ 0.5 \\
mamba-spatiotemporal-varT & 44.0 $\pm$ 2.9 & 44.0 $\pm$ 2.7 & – & – & – & – \\
mamba-trajectory & 27.9 $\pm$ 1.2 & 59.1 $\pm$ 0.8 & 49.4 $\pm$ 1.3 & 60.0 $\pm$ 1.0 & 31.0 $\pm$ 1.7 & 36.0 $\pm$ 1.3 \\
mamba-trajectory-varT & 47.3 $\pm$ 2.9 & 57.4 $\pm$ 0.8 & 55.2 $\pm$ 1.5 & 58.0 $\pm$ 0.8 & 33.7 $\pm$ 1.4 & 34.3 $\pm$ 1.1 \\
mamba-tube & 22.5 $\pm$ 8.8 & 46.7 $\pm$ 1.9 & – & – & – & – \\
\bottomrule
\end{tabular}

