| variant | seeds | params | J_mean | F_mean | JF_mean | J_recall | J_decay | flicker_err | T_self | FPS | mem (MB) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| attention_spatiotemporal | 3 | 784K | 42.9 ± 1.0 | 35.0 ± 1.2 | 38.9 ± 1.0 | 42.4 ± 2.1 | 1.2 ± 1.2 | 14.4 ± 0.3 | 74.3 ± 0.2 | 362.6 | 2542 |
| conv_spatiotemporal | 3 | 784K | 42.8 ± 0.4 | 33.4 ± 0.5 | 38.1 ± 0.4 | 42.0 ± 2.1 | 0.9 ± 1.1 | 15.0 ± 0.2 | 70.3 ± 0.4 | 334.3 | 2542 |
| conv_trajectory | 3 | 784K | 50.8 ± 1.1 | 45.2 ± 1.2 | 48.0 ± 1.1 | 54.2 ± 2.8 | 1.8 ± 0.9 | 15.4 ± 0.5 | 67.9 ± 1.0 | 124.2 | 2555 |
| identity_spatiotemporal | 3 | 624K | 40.2 ± 0.7 | 32.2 ± 0.9 | 36.2 ± 0.8 | 34.4 ± 1.2 | 0.9 ± 1.0 | 14.6 ± 0.5 | 70.5 ± 1.3 | 616.7 | 2541 |
| lti_spatiotemporal | 3 | 778K | 51.1 ± 1.3 | 40.7 ± 1.5 | 45.9 ± 1.4 | 54.2 ± 4.3 | -2.0 ± 1.0 | 11.9 ± 0.2 | 73.2 ± 0.3 | – | – |
| lti_trajectory | 3 | 778K | 60.8 ± 0.4 | 55.6 ± 0.8 | 58.2 ± 0.3 | 72.1 ± 1.1 | 3.0 ± 3.7 | 11.6 ± 0.2 | 71.7 ± 0.2 | – | – |
| mamba_bidir | 3 | 943K | 57.1 ± 3.0 | 48.6 ± 2.2 | 52.8 ± 2.6 | 64.0 ± 4.5 | 0.6 ± 1.0 | 10.9 ± 1.0 | 73.0 ± 0.8 | 214.2 | 2543 |
| mamba_dualraster | 3 | 943K | 52.1 ± 2.5 | 43.0 ± 2.3 | 47.6 ± 2.4 | 58.4 ± 3.5 | -0.9 ± 0.4 | 12.1 ± 0.9 | 72.6 ± 1.3 | 218.0 | 2543 |
| mamba_dualtraj | 3 | 943K | 65.4 ± 0.8 | 61.4 ± 0.9 | 63.4 ± 0.8 | 77.7 ± 2.0 | 2.1 ± 2.7 | 11.2 ± 0.6 | 71.8 ± 0.7 | 98.3 | 2556 |
| mamba_dualtraj_varT | 3 | 943K | 61.1 ± 1.8 | 56.5 ± 3.1 | 58.8 ± 2.4 | 71.1 ± 3.1 | 1.2 ± 2.0 | 10.9 ± 0.4 | 72.7 ± 0.5 | – | – |
| mamba_dualtube | 3 | 943K | 52.8 ± 0.8 | 44.0 ± 1.0 | 48.4 ± 0.9 | 58.6 ± 2.6 | -0.3 ± 1.5 | 11.7 ± 0.5 | 72.7 ± 0.3 | 210.3 | 2543 |
| mamba_hstack | 3 | 784K | 51.7 ± 0.5 | 42.6 ± 0.6 | 47.1 ± 0.5 | 55.2 ± 1.7 | -1.9 ± 1.6 | 11.8 ± 0.1 | 73.1 ± 1.3 | 294.9 | 2542 |
| mamba_spatial | 3 | 784K | 50.5 ± 2.6 | 41.3 ± 3.2 | 45.9 ± 2.9 | 54.8 ± 2.8 | -0.9 ± 1.9 | 12.2 ± 0.6 | 73.1 ± 1.2 | 348.2 | 2542 |
| mamba_spatiotemporal | 3 | 784K | 52.7 ± 3.6 | 43.5 ± 4.1 | 48.1 ± 3.8 | 56.9 ± 5.7 | -0.1 ± 2.6 | 11.7 ± 0.6 | 73.1 ± 0.7 | 309.0 | 2542 |
| mamba_spatiotemporal_flowin | 3 | 784K | 52.6 ± 0.6 | 43.5 ± 0.5 | 48.1 ± 0.5 | 55.7 ± 1.9 | -1.1 ± 0.9 | 11.3 ± 0.8 | 74.2 ± 0.4 | 116.3 | 2555 |
| mamba_spatiotemporal_varT | 3 | 784K | 48.8 ± 3.2 | 39.3 ± 2.2 | 44.0 ± 2.7 | 49.6 ± 6.1 | -3.1 ± 4.0 | 11.6 ± 0.2 | 74.1 ± 0.3 | – | – |
| mamba_trajectory | 3 | 784K | 60.8 ± 0.6 | 57.4 ± 1.0 | 59.1 ± 0.8 | 72.9 ± 1.2 | -0.6 ± 2.6 | 12.1 ± 0.5 | 70.8 ± 0.5 | 113.5 | 2555 |
| mamba_trajectory_varT | 3 | 784K | 59.2 ± 1.3 | 55.5 ± 0.4 | 57.4 ± 0.8 | 69.8 ± 2.6 | -0.5 ± 0.7 | 12.5 ± 0.9 | 71.1 ± 1.3 | – | – |
| mamba_tube | 3 | 784K | 51.3 ± 2.3 | 42.2 ± 1.7 | 46.7 ± 1.9 | 56.3 ± 2.8 | 0.9 ± 0.7 | 12.5 ± 1.1 | 72.4 ± 1.1 | 297.3 | 2542 |

\begin{tabular}{l r c c c c c c c c c }
\toprule
Variant & Params & $\mathcal{J}$\,$\uparrow$ & $\mathcal{F}$\,$\uparrow$ & $\mathcal{J}\&\mathcal{F}$\,$\uparrow$ & $\mathcal{J}_R$\,$\uparrow$ & $\mathcal{J}_D$\,$\downarrow$ & Flicker err\,$\downarrow$ & $T_{self}$ & FPS & Mem (MB) \\
\midrule
attention-spatiotemporal & 784K & 42.9 $\pm$ 1.0 & 35.0 $\pm$ 1.2 & 38.9 $\pm$ 1.0 & 42.4 $\pm$ 2.1 & 1.2 $\pm$ 1.2 & 14.4 $\pm$ 0.3 & 74.3 $\pm$ 0.2 & 362.6 & 2542 \\
conv-spatiotemporal & 784K & 42.8 $\pm$ 0.4 & 33.4 $\pm$ 0.5 & 38.1 $\pm$ 0.4 & 42.0 $\pm$ 2.1 & 0.9 $\pm$ 1.1 & 15.0 $\pm$ 0.2 & 70.3 $\pm$ 0.4 & 334.3 & 2542 \\
conv-trajectory & 784K & 50.8 $\pm$ 1.1 & 45.2 $\pm$ 1.2 & 48.0 $\pm$ 1.1 & 54.2 $\pm$ 2.8 & 1.8 $\pm$ 0.9 & 15.4 $\pm$ 0.5 & 67.9 $\pm$ 1.0 & 124.2 & 2555 \\
identity-spatiotemporal & 624K & 40.2 $\pm$ 0.7 & 32.2 $\pm$ 0.9 & 36.2 $\pm$ 0.8 & 34.4 $\pm$ 1.2 & 0.9 $\pm$ 1.0 & 14.6 $\pm$ 0.5 & 70.5 $\pm$ 1.3 & 616.7 & 2541 \\
lti-spatiotemporal & 778K & 51.1 $\pm$ 1.3 & 40.7 $\pm$ 1.5 & 45.9 $\pm$ 1.4 & 54.2 $\pm$ 4.3 & -2.0 $\pm$ 1.0 & 11.9 $\pm$ 0.2 & 73.2 $\pm$ 0.3 & – & – \\
lti-trajectory & 778K & 60.8 $\pm$ 0.4 & 55.6 $\pm$ 0.8 & 58.2 $\pm$ 0.3 & 72.1 $\pm$ 1.1 & 3.0 $\pm$ 3.7 & 11.6 $\pm$ 0.2 & 71.7 $\pm$ 0.2 & – & – \\
mamba-bidir & 943K & 57.1 $\pm$ 3.0 & 48.6 $\pm$ 2.2 & 52.8 $\pm$ 2.6 & 64.0 $\pm$ 4.5 & 0.6 $\pm$ 1.0 & 10.9 $\pm$ 1.0 & 73.0 $\pm$ 0.8 & 214.2 & 2543 \\
mamba-dualraster & 943K & 52.1 $\pm$ 2.5 & 43.0 $\pm$ 2.3 & 47.6 $\pm$ 2.4 & 58.4 $\pm$ 3.5 & -0.9 $\pm$ 0.4 & 12.1 $\pm$ 0.9 & 72.6 $\pm$ 1.3 & 218.0 & 2543 \\
mamba-dualtraj & 943K & 65.4 $\pm$ 0.8 & 61.4 $\pm$ 0.9 & 63.4 $\pm$ 0.8 & 77.7 $\pm$ 2.0 & 2.1 $\pm$ 2.7 & 11.2 $\pm$ 0.6 & 71.8 $\pm$ 0.7 & 98.3 & 2556 \\
mamba-dualtraj-varT & 943K & 61.1 $\pm$ 1.8 & 56.5 $\pm$ 3.1 & 58.8 $\pm$ 2.4 & 71.1 $\pm$ 3.1 & 1.2 $\pm$ 2.0 & 10.9 $\pm$ 0.4 & 72.7 $\pm$ 0.5 & – & – \\
mamba-dualtube & 943K & 52.8 $\pm$ 0.8 & 44.0 $\pm$ 1.0 & 48.4 $\pm$ 0.9 & 58.6 $\pm$ 2.6 & -0.3 $\pm$ 1.5 & 11.7 $\pm$ 0.5 & 72.7 $\pm$ 0.3 & 210.3 & 2543 \\
mamba-hstack & 784K & 51.7 $\pm$ 0.5 & 42.6 $\pm$ 0.6 & 47.1 $\pm$ 0.5 & 55.2 $\pm$ 1.7 & -1.9 $\pm$ 1.6 & 11.8 $\pm$ 0.1 & 73.1 $\pm$ 1.3 & 294.9 & 2542 \\
mamba-spatial & 784K & 50.5 $\pm$ 2.6 & 41.3 $\pm$ 3.2 & 45.9 $\pm$ 2.9 & 54.8 $\pm$ 2.8 & -0.9 $\pm$ 1.9 & 12.2 $\pm$ 0.6 & 73.1 $\pm$ 1.2 & 348.2 & 2542 \\
mamba-spatiotemporal & 784K & 52.7 $\pm$ 3.6 & 43.5 $\pm$ 4.1 & 48.1 $\pm$ 3.8 & 56.9 $\pm$ 5.7 & -0.1 $\pm$ 2.6 & 11.7 $\pm$ 0.6 & 73.1 $\pm$ 0.7 & 309.0 & 2542 \\
mamba-spatiotemporal-flowin & 784K & 52.6 $\pm$ 0.6 & 43.5 $\pm$ 0.5 & 48.1 $\pm$ 0.5 & 55.7 $\pm$ 1.9 & -1.1 $\pm$ 0.9 & 11.3 $\pm$ 0.8 & 74.2 $\pm$ 0.4 & 116.3 & 2555 \\
mamba-spatiotemporal-varT & 784K & 48.8 $\pm$ 3.2 & 39.3 $\pm$ 2.2 & 44.0 $\pm$ 2.7 & 49.6 $\pm$ 6.1 & -3.1 $\pm$ 4.0 & 11.6 $\pm$ 0.2 & 74.1 $\pm$ 0.3 & – & – \\
mamba-trajectory & 784K & 60.8 $\pm$ 0.6 & 57.4 $\pm$ 1.0 & 59.1 $\pm$ 0.8 & 72.9 $\pm$ 1.2 & -0.6 $\pm$ 2.6 & 12.1 $\pm$ 0.5 & 70.8 $\pm$ 0.5 & 113.5 & 2555 \\
mamba-trajectory-varT & 784K & 59.2 $\pm$ 1.3 & 55.5 $\pm$ 0.4 & 57.4 $\pm$ 0.8 & 69.8 $\pm$ 2.6 & -0.5 $\pm$ 0.7 & 12.5 $\pm$ 0.9 & 71.1 $\pm$ 1.3 & – & – \\
mamba-tube & 784K & 51.3 $\pm$ 2.3 & 42.2 $\pm$ 1.7 & 46.7 $\pm$ 1.9 & 56.3 $\pm$ 2.8 & 0.9 $\pm$ 0.7 & 12.5 $\pm$ 1.1 & 72.4 $\pm$ 1.1 & 297.3 & 2542 \\
\bottomrule
\end{tabular}

(values ×100; std = sample std over seeds; split = DAVIS16 val; checkpoint = last ; source = xeval_davis16_w4)
(FPS of flow-based variants includes optical flow; '*' = flow time NOT included -- rerun benchmark)

### Cross-dataset (×100, mean ± std over seeds)

| variant | davis16 J&F | davis16_w4 J&F | fbms J | fbms_w4 J | segtrack J | segtrack_w4 J |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | 40.0 ± 0.5 | 38.9 ± 1.0 | 43.0 ± 0.4 | 42.5 ± 0.4 | 33.5 ± 1.9 | 32.6 ± 1.5 |
| conv_spatiotemporal | 37.9 ± 0.5 | 38.1 ± 0.4 | 37.8 ± 1.2 | 38.7 ± 1.3 | 30.7 ± 2.2 | 29.4 ± 1.9 |
| conv_trajectory | 38.1 ± 2.0 | 48.0 ± 1.1 | 38.2 ± 1.5 | 40.3 ± 1.5 | 33.7 ± 1.3 | 34.4 ± 1.0 |
| identity_spatiotemporal | 36.3 ± 0.8 | 36.2 ± 0.8 | 35.3 ± 1.5 | 35.2 ± 1.5 | 29.4 ± 0.3 | 29.2 ± 0.3 |
| lti_spatiotemporal | 46.0 ± 1.5 | 45.9 ± 1.4 | 48.6 ± 0.4 | 48.6 ± 0.3 | 38.8 ± 3.2 | 38.8 ± 3.2 |
| lti_trajectory | 50.8 ± 1.7 | 58.2 ± 0.3 | 47.5 ± 0.8 | 49.9 ± 0.3 | 44.6 ± 0.7 | 47.2 ± 0.8 |
| mamba_bidir | 53.0 ± 2.7 | 52.8 ± 2.6 | 55.3 ± 0.2 | 55.3 ± 0.2 | 47.2 ± 0.9 | 47.2 ± 0.8 |
| mamba_dualraster | 47.7 ± 2.4 | 47.6 ± 2.4 | 50.8 ± 0.7 | 51.0 ± 0.7 | 41.2 ± 1.0 | 41.4 ± 0.9 |
| mamba_dualtraj | 59.4 ± 3.8 | 63.4 ± 0.8 | 49.2 ± 2.9 | 51.9 ± 1.2 | 45.0 ± 0.5 | 48.2 ± 0.8 |
| mamba_dualtraj_varT | 58.8 ± 1.9 | 58.8 ± 2.4 | 50.1 ± 2.4 | 51.7 ± 0.8 | 50.6 ± 1.2 | 51.4 ± 0.4 |
| mamba_dualtube | 47.0 ± 1.3 | 48.4 ± 0.9 | 45.9 ± 2.1 | 51.8 ± 0.8 | 39.3 ± 0.7 | 41.0 ± 1.0 |
| mamba_hstack | 43.3 ± 2.5 | 47.1 ± 0.5 | 47.4 ± 2.7 | 52.5 ± 1.2 | 39.6 ± 6.5 | 41.8 ± 3.9 |
| mamba_spatial | 46.1 ± 2.9 | 45.9 ± 2.9 | 51.5 ± 2.0 | 51.5 ± 2.0 | 42.7 ± 1.1 | 42.7 ± 1.1 |
| mamba_spatiotemporal | 48.2 ± 3.8 | 48.1 ± 3.8 | 51.2 ± 0.5 | 51.3 ± 0.5 | 41.7 ± 3.2 | 41.8 ± 2.9 |
| mamba_spatiotemporal_flowin | 48.6 ± 0.6 | 48.1 ± 0.5 | 51.7 ± 1.3 | 51.7 ± 1.2 | 39.1 ± 2.0 | 39.1 ± 2.1 |
| mamba_spatiotemporal_varT | 44.0 ± 2.8 | 44.0 ± 2.7 | 49.3 ± 1.3 | 49.3 ± 1.3 | 39.2 ± 1.3 | 39.3 ± 1.4 |
| mamba_trajectory | 49.5 ± 1.2 | 59.1 ± 0.8 | 44.1 ± 3.1 | 52.3 ± 1.4 | 41.1 ± 3.1 | 47.7 ± 1.6 |
| mamba_trajectory_varT | 54.9 ± 0.9 | 57.4 ± 0.8 | 49.3 ± 1.3 | 49.9 ± 2.1 | 48.9 ± 2.0 | 48.7 ± 1.5 |
| mamba_tube | 40.2 ± 2.0 | 46.7 ± 1.9 | 40.5 ± 2.3 | 49.1 ± 1.1 | 33.4 ± 3.5 | 39.0 ± 1.7 |

\begin{tabular}{l c c c c c c }
\toprule
Variant & davis16 J\&F & davis16-w4 J\&F & fbms J & fbms-w4 J & segtrack J & segtrack-w4 J \\
\midrule
attention-spatiotemporal & 40.0 $\pm$ 0.5 & 38.9 $\pm$ 1.0 & 43.0 $\pm$ 0.4 & 42.5 $\pm$ 0.4 & 33.5 $\pm$ 1.9 & 32.6 $\pm$ 1.5 \\
conv-spatiotemporal & 37.9 $\pm$ 0.5 & 38.1 $\pm$ 0.4 & 37.8 $\pm$ 1.2 & 38.7 $\pm$ 1.3 & 30.7 $\pm$ 2.2 & 29.4 $\pm$ 1.9 \\
conv-trajectory & 38.1 $\pm$ 2.0 & 48.0 $\pm$ 1.1 & 38.2 $\pm$ 1.5 & 40.3 $\pm$ 1.5 & 33.7 $\pm$ 1.3 & 34.4 $\pm$ 1.0 \\
identity-spatiotemporal & 36.3 $\pm$ 0.8 & 36.2 $\pm$ 0.8 & 35.3 $\pm$ 1.5 & 35.2 $\pm$ 1.5 & 29.4 $\pm$ 0.3 & 29.2 $\pm$ 0.3 \\
lti-spatiotemporal & 46.0 $\pm$ 1.5 & 45.9 $\pm$ 1.4 & 48.6 $\pm$ 0.4 & 48.6 $\pm$ 0.3 & 38.8 $\pm$ 3.2 & 38.8 $\pm$ 3.2 \\
lti-trajectory & 50.8 $\pm$ 1.7 & 58.2 $\pm$ 0.3 & 47.5 $\pm$ 0.8 & 49.9 $\pm$ 0.3 & 44.6 $\pm$ 0.7 & 47.2 $\pm$ 0.8 \\
mamba-bidir & 53.0 $\pm$ 2.7 & 52.8 $\pm$ 2.6 & 55.3 $\pm$ 0.2 & 55.3 $\pm$ 0.2 & 47.2 $\pm$ 0.9 & 47.2 $\pm$ 0.8 \\
mamba-dualraster & 47.7 $\pm$ 2.4 & 47.6 $\pm$ 2.4 & 50.8 $\pm$ 0.7 & 51.0 $\pm$ 0.7 & 41.2 $\pm$ 1.0 & 41.4 $\pm$ 0.9 \\
mamba-dualtraj & 59.4 $\pm$ 3.8 & 63.4 $\pm$ 0.8 & 49.2 $\pm$ 2.9 & 51.9 $\pm$ 1.2 & 45.0 $\pm$ 0.5 & 48.2 $\pm$ 0.8 \\
mamba-dualtraj-varT & 58.8 $\pm$ 1.9 & 58.8 $\pm$ 2.4 & 50.1 $\pm$ 2.4 & 51.7 $\pm$ 0.8 & 50.6 $\pm$ 1.2 & 51.4 $\pm$ 0.4 \\
mamba-dualtube & 47.0 $\pm$ 1.3 & 48.4 $\pm$ 0.9 & 45.9 $\pm$ 2.1 & 51.8 $\pm$ 0.8 & 39.3 $\pm$ 0.7 & 41.0 $\pm$ 1.0 \\
mamba-hstack & 43.3 $\pm$ 2.5 & 47.1 $\pm$ 0.5 & 47.4 $\pm$ 2.7 & 52.5 $\pm$ 1.2 & 39.6 $\pm$ 6.5 & 41.8 $\pm$ 3.9 \\
mamba-spatial & 46.1 $\pm$ 2.9 & 45.9 $\pm$ 2.9 & 51.5 $\pm$ 2.0 & 51.5 $\pm$ 2.0 & 42.7 $\pm$ 1.1 & 42.7 $\pm$ 1.1 \\
mamba-spatiotemporal & 48.2 $\pm$ 3.8 & 48.1 $\pm$ 3.8 & 51.2 $\pm$ 0.5 & 51.3 $\pm$ 0.5 & 41.7 $\pm$ 3.2 & 41.8 $\pm$ 2.9 \\
mamba-spatiotemporal-flowin & 48.6 $\pm$ 0.6 & 48.1 $\pm$ 0.5 & 51.7 $\pm$ 1.3 & 51.7 $\pm$ 1.2 & 39.1 $\pm$ 2.0 & 39.1 $\pm$ 2.1 \\
mamba-spatiotemporal-varT & 44.0 $\pm$ 2.8 & 44.0 $\pm$ 2.7 & 49.3 $\pm$ 1.3 & 49.3 $\pm$ 1.3 & 39.2 $\pm$ 1.3 & 39.3 $\pm$ 1.4 \\
mamba-trajectory & 49.5 $\pm$ 1.2 & 59.1 $\pm$ 0.8 & 44.1 $\pm$ 3.1 & 52.3 $\pm$ 1.4 & 41.1 $\pm$ 3.1 & 47.7 $\pm$ 1.6 \\
mamba-trajectory-varT & 54.9 $\pm$ 0.9 & 57.4 $\pm$ 0.8 & 49.3 $\pm$ 1.3 & 49.9 $\pm$ 2.1 & 48.9 $\pm$ 2.0 & 48.7 $\pm$ 1.5 \\
mamba-tube & 40.2 $\pm$ 2.0 & 46.7 $\pm$ 1.9 & 40.5 $\pm$ 2.3 & 49.1 $\pm$ 1.1 & 33.4 $\pm$ 3.5 & 39.0 $\pm$ 1.7 \\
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

reference: mamba_spatiotemporal   source: xeval_davis16_w4   metric: auto   (Δ in points ×100)   Holm family: 18 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -9.13 * | [-13.61, -5.06] | 0.00021 | 0.00315 | 3/17 | -9.13 ± 3.22 (3) |
| conv_spatiotemporal | -9.95 * | [-13.90, -6.40] | 8.2e-05 | 0.00131 | 1/19 | -9.95 ± 3.72 (3) |
| conv_trajectory | -0.08 | [-5.73, +5.31] | 0.898 | 1 | 10/10 | -0.08 ± 2.72 (3) |
| identity_spatiotemporal | -11.87 * | [-16.19, -8.04] | 9.54e-06 | 0.000172 | 1/19 | -11.87 ± 3.38 (3) |
| lti_spatiotemporal | -2.15 | [-4.31, -0.12] | 0.0826 | 0.66 | 7/13 | -2.15 ± 2.57 (3) |
| lti_trajectory | +10.14 * | [+5.24, +15.17] | 0.00121 | 0.0145 | 16/4 | +10.14 ± 3.98 (3) |
| mamba_bidir | +4.78 * | [+2.34, +7.14] | 0.00199 | 0.0218 | 16/4 | +4.78 ± 1.53 (3) |
| mamba_dualraster | -0.51 | [-2.13, +1.26] | 0.368 | 1 | 6/14 | -0.51 ± 1.53 (3) |
| mamba_dualtraj | +15.35 * | [+10.21, +20.35] | 1.91e-05 | 0.000324 | 19/1 | +15.35 ± 3.92 (3) |
| mamba_dualtraj_varT | +10.72 * | [+6.18, +15.05] | 0.000483 | 0.00627 | 18/2 | +10.72 ± 1.84 (3) |
| mamba_dualtube | +0.31 | [-2.18, +2.56] | 0.409 | 1 | 12/8 | +0.31 ± 3.69 (3) |
| mamba_hstack | -0.94 | [-2.83, +1.13] | 0.202 | 1 | 6/14 | -0.94 ± 4.07 (3) |
| mamba_spatial | -2.13 | [-4.95, +0.55] | 0.216 | 1 | 9/11 | -2.13 ± 1.43 (3) |
| mamba_spatiotemporal_flowin | +0.01 | [-3.62, +3.82] | 0.729 | 1 | 9/11 | +0.01 ± 4.00 (3) |
| mamba_spatiotemporal_varT | -4.05 * | [-6.09, -2.14] | 0.000261 | 0.00366 | 3/17 | -4.05 ± 1.26 (3) |
| mamba_trajectory | +11.03 * | [+5.19, +16.62] | 0.00199 | 0.0218 | 17/3 | +11.03 ± 4.49 (3) |
| mamba_trajectory_varT | +9.32 | [+3.77, +15.14] | 0.00944 | 0.0849 | 16/4 | +9.32 ± 3.88 (3) |
| mamba_tube | -1.32 | [-4.10, +1.18] | 0.388 | 1 | 6/14 | -1.32 ± 4.08 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal   source: xeval_davis16_w4   metric: J   (Δ in points ×100)   Holm family: 18 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -9.79 * | [-14.80, -5.25] | 0.000483 | 0.00724 | 4/16 | -9.79 ± 2.84 (3) |
| conv_spatiotemporal | -9.89 * | [-13.84, -6.25] | 4.77e-05 | 0.000858 | 1/19 | -9.89 ± 3.60 (3) |
| conv_trajectory | -1.90 | [-8.48, +4.27] | 0.43 | 1 | 7/13 | -1.90 ± 2.62 (3) |
| identity_spatiotemporal | -12.49 * | [-17.26, -7.99] | 6.29e-05 | 0.00107 | 1/19 | -12.49 ± 2.98 (3) |
| lti_spatiotemporal | -1.57 | [-3.64, +0.55] | 0.177 | 1 | 6/14 | -1.57 ± 2.40 (3) |
| lti_trajectory | +8.12 | [+3.08, +13.38] | 0.00639 | 0.0703 | 17/3 | +8.12 ± 3.85 (3) |
| mamba_bidir | +4.39 * | [+1.67, +6.94] | 0.00315 | 0.041 | 15/5 | +4.39 ± 1.06 (3) |
| mamba_dualraster | -0.53 | [-2.39, +1.51] | 0.388 | 1 | 6/14 | -0.53 ± 1.38 (3) |
| mamba_dualtraj | +12.74 * | [+7.65, +17.69] | 0.00021 | 0.00336 | 17/3 | +12.74 ± 3.41 (3) |
| mamba_dualtraj_varT | +8.43 | [+3.44, +12.92] | 0.00486 | 0.0583 | 17/3 | +8.43 ± 2.13 (3) |
| mamba_dualtube | +0.11 | [-2.10, +2.21] | 0.546 | 1 | 11/9 | +0.11 ± 3.76 (3) |
| mamba_hstack | -1.01 | [-2.85, +1.00] | 0.165 | 1 | 6/14 | -1.01 ± 4.08 (3) |
| mamba_spatial | -2.14 | [-4.64, +0.40] | 0.123 | 0.985 | 7/13 | -2.14 ± 1.82 (3) |
| mamba_spatiotemporal_flowin | -0.05 | [-3.89, +3.88] | 0.701 | 1 | 7/13 | -0.05 ± 3.76 (3) |
| mamba_spatiotemporal_varT | -3.91 * | [-6.03, -1.96] | 0.00233 | 0.0326 | 6/14 | -3.91 ± 0.51 (3) |
| mamba_trajectory | +8.09 | [+1.71, +14.21] | 0.0215 | 0.215 | 15/5 | +8.09 ± 4.10 (3) |
| mamba_trajectory_varT | +6.57 | [+0.68, +12.47] | 0.0296 | 0.266 | 15/5 | +6.57 ± 4.17 (3) |
| mamba_tube | -1.41 | [-4.14, +1.09] | 0.498 | 1 | 6/14 | -1.41 ± 4.59 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal   source: xeval_davis16_w4   metric: F   (Δ in points ×100)   Holm family: 18 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -8.47 * | [-12.47, -4.88] | 0.000105 | 0.00147 | 2/18 | -8.47 ± 3.63 (3) |
| conv_spatiotemporal | -10.02 * | [-14.16, -6.25] | 3.62e-05 | 0.00058 | 1/19 | -10.02 ± 3.85 (3) |
| conv_trajectory | +1.74 | [-3.40, +7.08] | 0.869 | 1 | 10/10 | +1.74 ± 2.83 (3) |
| identity_spatiotemporal | -11.26 * | [-15.18, -7.51] | 2.67e-05 | 0.000454 | 2/18 | -11.26 ± 3.82 (3) |
| lti_spatiotemporal | -2.72 | [-5.02, -0.49] | 0.0441 | 0.352 | 7/13 | -2.72 ± 2.75 (3) |
| lti_trajectory | +12.17 * | [+7.34, +17.11] | 0.000134 | 0.0016 | 17/3 | +12.17 ± 4.14 (3) |
| mamba_bidir | +5.17 * | [+2.68, +7.63] | 0.00199 | 0.0179 | 15/5 | +5.17 ± 2.06 (3) |
| mamba_dualraster | -0.49 | [-2.10, +1.21] | 0.368 | 1 | 8/12 | -0.49 ± 1.78 (3) |
| mamba_dualtraj | +17.96 * | [+12.93, +23.11] | 3.81e-06 | 6.87e-05 | 19/1 | +17.96 ± 4.45 (3) |
| mamba_dualtraj_varT | +13.00 * | [+8.81, +17.13] | 3.62e-05 | 0.00058 | 18/2 | +13.00 ± 1.58 (3) |
| mamba_dualtube | +0.52 | [-2.24, +3.06] | 0.368 | 1 | 12/8 | +0.52 ± 3.64 (3) |
| mamba_hstack | -0.86 | [-2.87, +1.38] | 0.312 | 1 | 7/13 | -0.86 ± 4.07 (3) |
| mamba_spatial | -2.12 | [-5.30, +0.69] | 0.596 | 1 | 9/11 | -2.12 ± 1.06 (3) |
| mamba_spatiotemporal_flowin | +0.07 | [-3.34, +3.91] | 0.729 | 1 | 10/10 | +0.07 ± 4.26 (3) |
| mamba_spatiotemporal_varT | -4.20 * | [-6.28, -2.25] | 0.000261 | 0.00287 | 2/18 | -4.20 ± 2.00 (3) |
| mamba_trajectory | +13.98 * | [+8.63, +19.29] | 0.000105 | 0.00147 | 17/3 | +13.98 ± 4.89 (3) |
| mamba_trajectory_varT | +12.07 * | [+6.46, +17.79] | 0.000851 | 0.00851 | 16/4 | +12.07 ± 3.71 (3) |
| mamba_tube | -1.24 | [-4.06, +1.38] | 0.177 | 1 | 6/14 | -1.24 ± 3.59 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal   source: xeval_fbms_w4   metric: auto   (Δ in points ×100)   Holm family: 18 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -8.80 * | [-12.21, -5.46] | 1.22e-05 | 0.000195 | 3/27 | -8.80 ± 0.72 (3) |
| conv_spatiotemporal | -12.65 * | [-16.58, -9.00] | 6.15e-08 | 1.11e-06 | 1/29 | -12.65 ± 1.30 (3) |
| conv_trajectory | -11.00 * | [-15.26, -6.76] | 1.82e-05 | 0.000274 | 5/25 | -11.00 ± 2.07 (3) |
| identity_spatiotemporal | -16.14 * | [-20.60, -12.00] | 1.02e-07 | 1.74e-06 | 1/29 | -16.14 ± 1.98 (3) |
| lti_spatiotemporal | -2.75 | [-4.82, -0.67] | 0.0106 | 0.138 | 10/20 | -2.75 ± 0.67 (3) |
| lti_trajectory | -1.46 | [-5.26, +2.26] | 0.612 | 1 | 14/16 | -1.46 ± 0.23 (3) |
| mamba_bidir | +4.01 * | [+1.82, +6.23] | 0.00237 | 0.0331 | 22/8 | +4.01 ± 0.60 (3) |
| mamba_dualraster | -0.33 | [-1.52, +0.93] | 0.428 | 1 | 11/19 | -0.33 ± 0.42 (3) |
| mamba_dualtraj | +0.54 | [-3.26, +4.29] | 0.761 | 1 | 17/13 | +0.54 ± 0.66 (3) |
| mamba_dualtraj_varT | +0.39 | [-2.93, +3.71] | 0.968 | 1 | 13/17 | +0.39 ± 0.29 (3) |
| mamba_dualtube | +0.47 | [-1.12, +2.07] | 0.543 | 1 | 15/15 | +0.47 ± 1.05 (3) |
| mamba_hstack | +1.19 | [-0.81, +2.93] | 0.0248 | 0.297 | 19/11 | +1.19 ± 1.64 (3) |
| mamba_spatial | +0.15 | [-1.95, +2.18] | 0.715 | 1 | 18/12 | +0.15 ± 2.10 (3) |
| mamba_spatiotemporal_flowin | +0.34 | [-1.57, +2.13] | 0.543 | 1 | 18/12 | +0.34 ± 1.33 (3) |
| mamba_spatiotemporal_varT | -2.00 | [-4.14, -0.28] | 0.0405 | 0.445 | 10/20 | -2.00 ± 0.98 (3) |
| mamba_trajectory | +0.94 | [-3.46, +5.72] | 0.855 | 1 | 12/18 | +0.94 ± 1.90 (3) |
| mamba_trajectory_varT | -1.43 | [-5.78, +2.92] | 0.598 | 1 | 15/15 | -1.43 ± 1.69 (3) |
| mamba_tube | -2.21 | [-4.45, +0.00] | 0.0549 | 0.549 | 12/18 | -2.21 ± 1.05 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal   source: xeval_fbms_w4   metric: J   (Δ in points ×100)   Holm family: 18 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | -8.80 * | [-12.27, -5.46] | 1.22e-05 | 0.000195 | 3/27 | -8.80 ± 0.72 (3) |
| conv_spatiotemporal | -12.65 * | [-16.59, -8.88] | 6.15e-08 | 1.11e-06 | 1/29 | -12.65 ± 1.30 (3) |
| conv_trajectory | -11.00 * | [-15.37, -6.84] | 1.82e-05 | 0.000274 | 5/25 | -11.00 ± 2.07 (3) |
| identity_spatiotemporal | -16.14 * | [-20.40, -11.97] | 1.02e-07 | 1.74e-06 | 1/29 | -16.14 ± 1.98 (3) |
| lti_spatiotemporal | -2.75 | [-4.86, -0.69] | 0.0106 | 0.138 | 10/20 | -2.75 ± 0.67 (3) |
| lti_trajectory | -1.46 | [-5.27, +2.26] | 0.612 | 1 | 14/16 | -1.46 ± 0.23 (3) |
| mamba_bidir | +4.01 * | [+1.81, +6.19] | 0.00237 | 0.0331 | 22/8 | +4.01 ± 0.60 (3) |
| mamba_dualraster | -0.33 | [-1.54, +0.95] | 0.428 | 1 | 11/19 | -0.33 ± 0.42 (3) |
| mamba_dualtraj | +0.54 | [-3.34, +4.19] | 0.761 | 1 | 17/13 | +0.54 ± 0.66 (3) |
| mamba_dualtraj_varT | +0.39 | [-2.82, +3.67] | 0.968 | 1 | 13/17 | +0.39 ± 0.29 (3) |
| mamba_dualtube | +0.47 | [-1.16, +2.08] | 0.543 | 1 | 15/15 | +0.47 ± 1.05 (3) |
| mamba_hstack | +1.19 | [-0.86, +2.93] | 0.0248 | 0.297 | 19/11 | +1.19 ± 1.64 (3) |
| mamba_spatial | +0.15 | [-1.86, +2.13] | 0.715 | 1 | 18/12 | +0.15 ± 2.10 (3) |
| mamba_spatiotemporal_flowin | +0.34 | [-1.56, +2.09] | 0.543 | 1 | 18/12 | +0.34 ± 1.33 (3) |
| mamba_spatiotemporal_varT | -2.00 | [-4.17, -0.28] | 0.0405 | 0.445 | 10/20 | -2.00 ± 0.98 (3) |
| mamba_trajectory | +0.94 | [-3.38, +5.55] | 0.855 | 1 | 12/18 | +0.94 ± 1.90 (3) |
| mamba_trajectory_varT | -1.43 | [-5.73, +2.87] | 0.598 | 1 | 15/15 | -1.43 ± 1.69 (3) |
| mamba_tube | -2.21 | [-4.49, -0.02] | 0.0549 | 0.549 | 12/18 | -2.21 ± 1.05 (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
reference: mamba_spatiotemporal   source: xeval_fbms_w4   metric: F   (Δ in points ×100)   Holm family: 18 comparisons

| variant | Δ | 95% CI | p (Wilcoxon) | p (Holm) | wins/losses | seed-level Δ (mean ± std, n) |
|---|---|---|---|---|---|---|
| attention_spatiotemporal | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| conv_spatiotemporal | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| conv_trajectory | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| identity_spatiotemporal | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| lti_spatiotemporal | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| lti_trajectory | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| mamba_bidir | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| mamba_dualraster | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| mamba_dualtraj | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| mamba_dualtraj_varT | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| mamba_dualtube | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| mamba_hstack | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| mamba_spatial | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| mamba_spatiotemporal_flowin | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| mamba_spatiotemporal_varT | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| mamba_trajectory | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| mamba_trajectory_varT | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |
| mamba_tube | +nan | [+nan, +nan] | nan | 1 | 0/0 | +nan ± nan (3) |

* = Holm-corrected p < 0.05 AND bootstrap CI excludes 0. With 20 DAVIS val sequences, small differences are usually NOT significant -- report that honestly.
