# SenSa

Independent research in visual planning and adaptive control on CPU.

SenSa uses observations from a simulator to choose actions and revise its plan. The two studies below ask what happens when the goal is visible but the path to it is uncertain.

## Experiments

| Study | Closed-loop result | Explore |
|---|---|---|
| [Visual planning on the H-JEPA benchmarks](https://github.com/sensa-jepa/sensa-visual-planning) | **600/600** episodes across 200 tasks and three planning seeds | [Run the evaluator](https://github.com/sensa-jepa/sensa-visual-planning/blob/main/CLIENT.md) · [Technical report](https://github.com/sensa-jepa/sensa-visual-planning/blob/main/Sensa-Report.pdf) |
| [PreplayWM invisible wall](https://github.com/sensa-jepa/sensa-invisible-wall) | **50/50** cube transfers with zero wall contacts | [Run the evaluator](https://github.com/sensa-jepa/sensa-invisible-wall/blob/main/CLIENT.md) · [Technical report](https://github.com/sensa-jepa/sensa-invisible-wall/blob/main/SenSa-Invisible-Wall.pdf) |

The H-JEPA study covers Visual AntMaze, Push-T, FourRoom Distractors and OGBench Cube. The [wider PreplayWM study](https://github.com/sensa-jepa/sensa-invisible-wall/tree/main/panels) reports 600/600 goals across twelve panels, including the 50 wall transfers. Both studies use public tasks that informed development.

## A detour around an invisible wall

[![Recorded cube transfer. The controller sees the current and goal images. An overhead view reveals the wall and the paths of the gripper and cube.](https://raw.githubusercontent.com/sensa-jepa/sensa-invisible-wall/main/verification/task-0.webp)](https://github.com/sensa-jepa/sensa-invisible-wall#watch-the-detour)

The evaluator adds the overhead view for the reader. The controller sees the two camera images. On this task, the cube reaches its goal at action 81.

## Run or verify

You can edit the simulator locally, request actions from SenSa and record your own videos and measurements. The controller and weights run privately. For an independent check of recorded actions, see the GitHub-hosted simulator results for [Push-T](https://github.com/sensa-jepa/sensa-visual-planning/actions/runs/51397506823) and the [invisible wall](https://github.com/sensa-jepa/sensa-invisible-wall/actions/runs/51379253089).

Gary Djigo · Independent researcher · France
