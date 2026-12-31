# SenSa on Map-Free and ORBIA

These results come from the organizers’ public leaderboards. The ranks reflect the entries listed on **31 December 2026** and may change as new methods are added.

## Niantic Spatial Map-Free · Multi Frame

SenSa ranked **2nd of 4 entries** by area under the precision–coverage curve (AUC) at a 45 px virtual correspondence reprojection error (VCRE) threshold. The Multi Frame track allows a window of up to nine query frames. SenSa returned a pose for **98.9%** of queries.

[Niantic Spatial leaderboard](https://www.nianticspatial.com/research/map-free/leaderboard) · Select **Multi Frame** and find **SenSa**, dated 26 December 2026.

| Criterion | AUC | Precision |
|---|---:|---:|
| VCRE below 45 px | **0.791** | 47.7% |
| VCRE below 90 px | **0.837** | 54.5% |
| Translation error below 25 cm and rotation error below 5° | 0.743 | 41.8% |

| Median error | SenSa |
|---|---:|
| Reprojection | 115.4 px |
| Translation | 1.572 m |
| Rotation | 27.72° |

AUC summarizes performance across confidence thresholds. The precision column reports the share of returned poses that meet each criterion.

## ORBIA v1.1 · Camera

SenSa scored **63.81 overall** and ranked **12th of 35 models** across all control interfaces. The evaluation covered **720 videos**, including 480 short and 240 minute-long cases. SenSa’s highest component score was **88.85** for content persistence.

[ORBIA leaderboard](https://orbia-bench.github.io/#leaderboard) · Keep all control interfaces selected and find **SenSa**.

| Dimension | SenSa |
|---|---:|
| Camera control | 71.42 |
| Visual quality | 54.61 |
| Input preservation | 73.73 |
| Content persistence | **88.85** |
| 3D consistency | 67.52 |
| Temporal stability | 51.61 |
| **Overall** | **63.81** |

The leaderboard also reports two diagnostics. SenSa reached both revisit checkpoints in **68.8%** of cases. Its tail quality score for the lowest-scoring 10% of five-second windows was **0.00**.

[Back to SenSa](https://github.com/sensa-jepa)
