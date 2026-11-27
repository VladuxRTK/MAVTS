| variant | seeds | params | J_mean | F_mean | JF_mean | J_recall | J_decay | flicker_err | T_self | FPS | mem (MB) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mamba_bidir_resnet18 | 3 | 4553K | 72.1 ± 0.9 | 71.4 ± 0.8 | 71.7 ± 0.9 | 83.1 ± 0.8 | 3.8 ± 1.9 | 8.0 ± 0.3 | 73.3 ± 0.4 | – | – |
| mamba_dualtraj_resnet18 | 3 | 4553K | 72.2 ± 1.1 | 72.5 ± 0.9 | 72.3 ± 1.0 | 83.0 ± 2.2 | 2.4 ± 1.7 | 7.9 ± 0.1 | 73.7 ± 0.2 | – | – |
| mamba_spatiotemporal_resnet18 | 3 | 3966K | 70.8 ± 1.6 | 69.9 ± 1.6 | 70.4 ± 1.6 | 81.3 ± 2.9 | 1.2 ± 1.4 | 8.9 ± 0.5 | 72.5 ± 0.6 | – | – |
| mamba_trajectory_resnet18 | 3 | 3966K | 72.2 ± 1.5 | 72.0 ± 0.9 | 72.1 ± 1.1 | 84.0 ± 3.1 | 2.2 ± 1.6 | 8.0 ± 0.4 | 73.8 ± 0.6 | – | – |

\begin{tabular}{l r c c c c c c c c c }
\toprule
Variant & Params & $\mathcal{J}$\,$\uparrow$ & $\mathcal{F}$\,$\uparrow$ & $\mathcal{J}\&\mathcal{F}$\,$\uparrow$ & $\mathcal{J}_R$\,$\uparrow$ & $\mathcal{J}_D$\,$\downarrow$ & Flicker err\,$\downarrow$ & $T_{self}$ & FPS & Mem (MB) \\
\midrule
mamba-bidir-resnet18 & 4553K & 72.1 $\pm$ 0.9 & 71.4 $\pm$ 0.8 & 71.7 $\pm$ 0.9 & 83.1 $\pm$ 0.8 & 3.8 $\pm$ 1.9 & 8.0 $\pm$ 0.3 & 73.3 $\pm$ 0.4 & – & – \\
mamba-dualtraj-resnet18 & 4553K & 72.2 $\pm$ 1.1 & 72.5 $\pm$ 0.9 & 72.3 $\pm$ 1.0 & 83.0 $\pm$ 2.2 & 2.4 $\pm$ 1.7 & 7.9 $\pm$ 0.1 & 73.7 $\pm$ 0.2 & – & – \\
mamba-spatiotemporal-resnet18 & 3966K & 70.8 $\pm$ 1.6 & 69.9 $\pm$ 1.6 & 70.4 $\pm$ 1.6 & 81.3 $\pm$ 2.9 & 1.2 $\pm$ 1.4 & 8.9 $\pm$ 0.5 & 72.5 $\pm$ 0.6 & – & – \\
mamba-trajectory-resnet18 & 3966K & 72.2 $\pm$ 1.5 & 72.0 $\pm$ 0.9 & 72.1 $\pm$ 1.1 & 84.0 $\pm$ 3.1 & 2.2 $\pm$ 1.6 & 8.0 $\pm$ 0.4 & 73.8 $\pm$ 0.6 & – & – \\
\bottomrule
\end{tabular}

(values ×100; std = sample std over seeds; split = DAVIS16 val; checkpoint = last ; source = xeval_davis16_w4)
(FPS of flow-based variants includes optical flow; '*' = flow time NOT included -- rerun benchmark)

### Cross-dataset (×100, mean ± std over seeds)

| variant | davis16 J&F | davis16_w4 J&F | fbms J | fbms_w4 J | segtrack J | segtrack_w4 J |
|---|---|---|---|---|---|---|
| mamba_bidir_resnet18 | 71.8 ± 0.7 | 71.7 ± 0.9 | 71.3 ± 0.4 | 71.3 ± 0.4 | 62.3 ± 1.2 | 61.8 ± 1.1 |
| mamba_dualtraj_resnet18 | 72.0 ± 0.5 | 72.3 ± 1.0 | 72.6 ± 0.7 | 72.2 ± 0.9 | 65.3 ± 1.5 | 64.4 ± 1.6 |
| mamba_spatiotemporal_resnet18 | 70.4 ± 1.5 | 70.4 ± 1.6 | 72.3 ± 1.1 | 72.4 ± 1.0 | 64.4 ± 1.1 | 64.2 ± 1.4 |
| mamba_trajectory_resnet18 | 71.2 ± 0.8 | 72.1 ± 1.1 | 70.6 ± 1.3 | 71.4 ± 0.8 | 63.2 ± 1.1 | 62.2 ± 0.3 |

\begin{tabular}{l c c c c c c }
\toprule
Variant & davis16 J\&F & davis16-w4 J\&F & fbms J & fbms-w4 J & segtrack J & segtrack-w4 J \\
\midrule
mamba-bidir-resnet18 & 71.8 $\pm$ 0.7 & 71.7 $\pm$ 0.9 & 71.3 $\pm$ 0.4 & 71.3 $\pm$ 0.4 & 62.3 $\pm$ 1.2 & 61.8 $\pm$ 1.1 \\
mamba-dualtraj-resnet18 & 72.0 $\pm$ 0.5 & 72.3 $\pm$ 1.0 & 72.6 $\pm$ 0.7 & 72.2 $\pm$ 0.9 & 65.3 $\pm$ 1.5 & 64.4 $\pm$ 1.6 \\
mamba-spatiotemporal-resnet18 & 70.4 $\pm$ 1.5 & 70.4 $\pm$ 1.6 & 72.3 $\pm$ 1.1 & 72.4 $\pm$ 1.0 & 64.4 $\pm$ 1.1 & 64.2 $\pm$ 1.4 \\
mamba-trajectory-resnet18 & 71.2 $\pm$ 0.8 & 72.1 $\pm$ 1.1 & 70.6 $\pm$ 1.3 & 71.4 $\pm$ 0.8 & 63.2 $\pm$ 1.1 & 62.2 $\pm$ 0.3 \\
\bottomrule
\end{tabular}

### Robustness (DAVIS16) (×100, mean ± std over seeds)

| variant | davis16_clip16 J&F | davis16_clip4 J&F | davis16_altflow J&F | davis16_altflow_w4 J&F | davis16_zeroflow J&F | davis16_zeroflow_w4 J&F |
|---|---|---|---|---|---|---|
| mamba_bidir_resnet18 | 71.8 ± 0.7 | 71.7 ± 0.9 | – | – | – | – |
| mamba_dualtraj_resnet18 | 71.0 ± 0.5 | 72.3 ± 1.0 | 72.1 ± 0.5 | 72.4 ± 1.0 | 70.3 ± 0.6 | 70.7 ± 0.9 |
| mamba_spatiotemporal_resnet18 | 70.4 ± 1.5 | 70.4 ± 1.6 | – | – | – | – |
| mamba_trajectory_resnet18 | 68.4 ± 0.3 | 72.1 ± 1.1 | 71.4 ± 0.9 | 72.2 ± 1.2 | 69.0 ± 1.0 | 70.1 ± 1.1 |

\begin{tabular}{l c c c c c c }
\toprule
Variant & davis16-clip16 J\&F & davis16-clip4 J\&F & davis16-altflow J\&F & davis16-altflow-w4 J\&F & davis16-zeroflow J\&F & davis16-zeroflow-w4 J\&F \\
\midrule
mamba-bidir-resnet18 & 71.8 $\pm$ 0.7 & 71.7 $\pm$ 0.9 & – & – & – & – \\
mamba-dualtraj-resnet18 & 71.0 $\pm$ 0.5 & 72.3 $\pm$ 1.0 & 72.1 $\pm$ 0.5 & 72.4 $\pm$ 1.0 & 70.3 $\pm$ 0.6 & 70.7 $\pm$ 0.9 \\
mamba-spatiotemporal-resnet18 & 70.4 $\pm$ 1.5 & 70.4 $\pm$ 1.6 & – & – & – & – \\
mamba-trajectory-resnet18 & 68.4 $\pm$ 0.3 & 72.1 $\pm$ 1.1 & 71.4 $\pm$ 0.9 & 72.2 $\pm$ 1.2 & 69.0 $\pm$ 1.0 & 70.1 $\pm$ 1.1 \\
\bottomrule
\end{tabular}

