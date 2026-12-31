# SenSa

Independent research in visual planning, camera localization, video generation and adaptive control on CPU.

[Research papers](https://sensa-jepa.github.io/publications/) · [JEPA guide](https://sensa-jepa.github.io/jepa/) · [Explore action budgets](https://sensa-jepa.github.io/benchmarks/)

[Camera and video studies](#camera-and-video-studies) · [Planning studies](#experiments) · [Analyze a run](#goal-attainment-by-action-budget) · [Watch a transfer](#a-detour-around-an-invisible-wall) · [Run or verify](#run-or-verify) · [Sources](#benchmark-sources)

## Camera and video studies

### [Camera localization on Niantic Spatial Map-Free](https://github.com/sensa-jepa/sensa-map-free)

How well can SenSa locate a camera from one reference image and a short sequence of query frames? SenSa placed **second of four entries** in Multi Frame at both error thresholds. The study also examines why coverage and accuracy measure different things.

[Technical report](https://github.com/sensa-jepa/sensa-map-free/blob/main/SenSa-Map-Free.pdf) · [Data and verification](https://github.com/sensa-jepa/sensa-map-free#verification) · [Niantic Spatial leaderboard](https://www.nianticspatial.com/research/map-free/leaderboard)

### [Video consistency on ORBIA v1.1](https://github.com/sensa-jepa/sensa-orbia)

What happens when the camera returns to a part of the scene it has already explored? Across 720 videos, SenSa scored **88.85 for generated-content persistence**, second of 35 entries on that dimension. Its overall score was **63.81**, twelfth of 35.

[Technical report](https://github.com/sensa-jepa/sensa-orbia/blob/main/SenSa-ORBIA.pdf) · [Data and verification](https://github.com/sensa-jepa/sensa-orbia#verification) · [ORBIA leaderboard](https://orbia-bench.github.io/#leaderboard)

Ranks reflect the public leaderboards on 31 December 2026.

## Experiments

SenSa uses observations from a simulator to choose actions and revise its plan. The two studies below ask what happens when the goal is visible but the path to it is uncertain.

| Study | Closed-loop result | Explore |
|---|---|---|
| [Visual planning on the H-JEPA benchmarks](https://github.com/sensa-jepa/sensa-visual-planning) | **600/600** episodes across 200 tasks and three planning seeds | [Run the evaluator](https://github.com/sensa-jepa/sensa-visual-planning/blob/main/CLIENT.md) · [Technical report](https://github.com/sensa-jepa/sensa-visual-planning/blob/main/Sensa-Report.pdf) |
| [PreplayWM invisible wall](https://github.com/sensa-jepa/sensa-invisible-wall) | **50/50** cube transfers with zero wall contacts | [Run the evaluator](https://github.com/sensa-jepa/sensa-invisible-wall/blob/main/CLIENT.md) · [Technical report](https://github.com/sensa-jepa/sensa-invisible-wall/blob/main/SenSa-Invisible-Wall.pdf) |

The [wider PreplayWM study](https://github.com/sensa-jepa/sensa-invisible-wall/tree/main/panels) reports 600/600 goals across twelve panels, including the 50 wall transfers. Both studies use public tasks that informed development.

## Goal attainment by action budget

In the [visual planning study](https://github.com/sensa-jepa/sensa-visual-planning), **573 of 600 episodes** reached the goal by the halfway point. The simulator continued to the full budget. The counts below come from the first recorded success in each trajectory.

| Deadline | 25% | 50% | 75% | 100% |
|---|---:|---:|---:|---:|
| Episodes reaching the goal | 75 | 573 | 585 | 600 |
| Cumulative success | 12.5% | 95.5% | 97.5% | 100% |

**[Analysis script](https://github.com/sensa-jepa/sensa-jepa/blob/main/budget.py)** · Use Python 3.10 or later to generate a Markdown table at any whole percentage of the action budget. The command below downloads the [pinned episode records](https://github.com/sensa-jepa/sensa-visual-planning/blob/3bde0f883d78c97855048bf24b1d076b557d2a79/episodes.csv) and checks their SHA-256 digest.

```bash
git clone https://github.com/sensa-jepa/sensa-jepa.git
cd sensa-jepa
python budget.py --published --at 25 50 75 100
```

<details>
<summary>Use local H-JEPA metrics or a SenSa trial export</summary>

For [H-JEPA evaluator output](https://github.com/kevinghst/H-JEPA/blob/3cae9e340b2a9c8e00f2302ed1af8f9e9ab7f7c7/h_jepa/planning_eval.py#L443-L459), supply the action limit from the run. This example uses 90 actions for Push-T. YAML input requires PyYAML. JSON with the same `episode_successes` and `steps_to_success` arrays works with the Python standard library.

```bash
python budget.py --file metrics.yaml --budget 90 --at 50 100
```

For a [SenSa experiment](https://github.com/sensa-jepa/sensa-visual-planning/blob/main/CLIENT.md), the CSV includes the action limit.

```bash
python budget.py --file trial-001/episodes.csv --at 50 100
```

Local files stay on your machine. Each episode counts once, including misses. A goal counts at a deadline if its one-based first success step is at most the budget fraction rounded down. Use matching tasks, seeds, action limits and success rules when comparing runs.

</details>

## A detour around an invisible wall

[![Recorded cube transfer. The controller sees the current and goal images. An overhead view reveals the wall and the paths of the gripper and cube.](https://raw.githubusercontent.com/sensa-jepa/sensa-invisible-wall/main/verification/task-0.webp)](https://github.com/sensa-jepa/sensa-invisible-wall#watch-the-detour)

The evaluator adds the overhead view for the reader. The controller sees the two camera images. On this task, the cube reaches its goal at action 81.

## Run or verify

You can edit the simulator locally, request actions from SenSa and record your own videos and measurements. The controller and weights run privately. For an independent check of recorded actions, see the GitHub-hosted simulator results for [Push-T](https://github.com/sensa-jepa/sensa-visual-planning/actions/runs/51397506823) and the [invisible wall](https://github.com/sensa-jepa/sensa-invisible-wall/actions/runs/51379253089).

## Benchmark sources

- **[H-JEPA, Figure 6](https://arxiv.org/abs/2610.06805)** · Wancong Zhang, Basile Terver, Michael Rabbat, Yann LeCun and Randall Balestriero (2026). SenSa uses the authors’ [fixed tasks](https://github.com/kevinghst/H-JEPA/blob/3cae9e340b2a9c8e00f2302ed1af8f9e9ab7f7c7/docs/RESULTS.md) for Visual AntMaze, Push-T, FourRoom Distractors and OGBench Cube.
- **[PreplayWM, Table 6](https://arxiv.org/pdf/2612.21260#page=15)** · Zihan Jin, Shawn Li, Yuehan Qin, Defu Cao and Yue Zhao, University of Southern California (USC), 2026. The invisible-wall study uses the authors’ [PreplayWM-OOD tasks](https://huggingface.co/datasets/Zihan-Zoe/PreplayWM-OOD/tree/cd14112f9adcca4af9fe2e5caf6893c565f4214d/suites).

Gary Djigo · Independent researcher · France
