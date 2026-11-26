# Closest Pair of Points

This project compares two algorithms for finding the closest pair of points in 2D: brute force, which is O(n²), and divide and conquer, which is O(n log n).

## Setup

You need Python 3 (the project was developed on 3.14). From the repository root, run:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

## Run the benchmark

```bash
python src/main.py
```

The script does three things:

1. It runs a short warm-up so the first timed run isn't slowed down.
2. For each n from 1,000 to 10,000, in steps of 1,000, it times both algorithms on five random point sets. Each set has n points drawn uniformly from a 1000 × 1000 square.
3. It saves the results and the plot:

| Output | Contents |
|---|---|
| `src/result_artifacts/benchmark_runs.csv` | every run's time |
| `src/result_artifacts/benchmark_averages.csv` | average time per n |
| `src/images/benchmark_runtime.png` | runtime plot |

The full run takes several minutes, mostly in the brute-force runs at large n. It also overwrites the CSV files that are already committed.

## Re-plot without re-running

`src/main.py` is split into `# %%` cells. In VS Code, open the file and run only the **Plot the results** cell. That cell reads `benchmark_averages.csv`, so you can change the plot without running the benchmark again.

## Reproducibility

The point sets use a fixed seed (`42`), so every run generates exactly the same inputs. The runtimes depend on your hardware and will differ from the committed results. The overall trend should match: brute force grows quadratically, and divide and conquer stays far below it.
