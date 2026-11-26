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

On Ubuntu or WSL, `python -m venv .venv` can fail with "ensurepip is not available". If it does, install the venv package for your Python version, delete the half-created `.venv` folder, and create it again:

```bash
sudo apt install python3.14-venv   # match your version: python3 --version
rm -rf .venv
python3 -m venv .venv
```

## Run the benchmark

```bash
python src/main.py
```

The script does three things:

1. It runs a short warm-up so the first timed run isn't slowed down.
2. For each n from 1,000 to 10,000, in steps of 1,000, it times both algorithms on five random point sets. Each set has n points drawn uniformly from a 1000 × 1000 square.
3. It saves the results and the plots:

| Output | Contents |
|---|---|
| `src/result_artifacts/benchmark_runs.csv` | every run's time |
| `src/result_artifacts/benchmark_averages.csv` | average time per n |
| `src/result_artifacts/brute_force_theory_vs_simulated.csv` | measured time vs. n², with the ratio c and its maximum |
| `src/result_artifacts/divide_and_conquer_theory_vs_simulated.csv` | measured time vs. n log₂ n, with the ratio c and its maximum |
| `src/images/benchmark_runtime.png` | runtime plot of both algorithms |
| `src/images/benchmark_runtime_vs_theory.png` | each algorithm's runtime against its scaled theoretical curve |

The full run takes several minutes, mostly in the brute-force runs at large n. It also overwrites the CSV files and images that are already committed.

At the end, the script opens the plots in a window with `plt.show()`. If you're running without a display (for example, in WSL or over SSH), set `MPLBACKEND=Agg` so the script saves the images and exits instead of waiting for a window:

```bash
MPLBACKEND=Agg python src/main.py
```

## Re-plot without re-running

`src/main.py` is split into `# %%` cells. In VS Code, open the file and run only the **Plot the results** cell. That cell reads `benchmark_averages.csv` and the two theory-vs-simulated CSVs, so you can change the plots without running the benchmark again.

## Reproducibility

The point sets use a fixed seed (`42`), so every run generates exactly the same inputs. The runtimes depend on your hardware and will differ from the committed results. The overall trend should match: brute force grows quadratically, and divide and conquer stays far below it.
