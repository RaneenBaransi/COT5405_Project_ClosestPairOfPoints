# %% Imports and algorithm definitions
import csv
import time
import matplotlib.pyplot as plt
import numpy as np
import math
from pathlib import Path

def dist(P1, P2):
    return math.sqrt((P1[0] - P2[0])**2 + (P1[1] - P2[1])**2)

def brute_force_closest_pair(points):
    # The Brute Force method to find the closest pair of points in a set of points.
    # This function takes a NumPy array of points as input and returns the closest pair of points.
    # Runtime complexity: O(n^2), where n is the number of points.

    point_tuples = [tuple(p) for p in np.asarray(points).tolist()]
    
    # initialize min_distance to a large value
    min_distance = float('inf')
    closest_pair = (None, None)
    # Iterate through all pairs of points to find the closest pair
    for i in range((points.shape[0])):

        # Iterate through all points after the current point to avoid duplicate pairs
        for j in range(i + 1, points.shape[0]):

            # Calculate the distance between the two points
            distance = dist(point_tuples[i], point_tuples[j])

            # Update the closest pair if the current distance is smaller than the minimum distance found so far
            if distance < min_distance:
                min_distance = distance
                closest_pair = (points[i], points[j])

    return closest_pair, min_distance

def find_closest_pair_manually(P):
    min_distance = float('inf')
    p0, p1 = None, None
    for i in range(len(P)):
        for j in range(i + 1, len(P)):
            distance = dist(P[i], P[j])
            if(distance < min_distance):
                min_distance = distance
                p0, p1 = P[i], P[j]
    return p0, p1

def find_strip_distance(L, Py, delta):
    Sy = [p for p in Py if abs(p[0] - L[0]) < delta]
    closest_pair = (None, None)
    min_distance = delta   # only pairs strictly closer than delta matter

    for i in range(len(Sy)):
        for j in range(i + 1, len(Sy)):
            if (Sy[j][1] - Sy[i][1]) >= min_distance:
                break
            distance = dist(Sy[i], Sy[j])
            if(distance < min_distance):
                closest_pair = Sy[i], Sy[j]
                min_distance = distance

    return closest_pair

def divide_and_conquer_closest_pair_rec(Px, Py):
    if len(Px) <= 3:
        return find_closest_pair_manually(Px)

    mid = len(Px) // 2
    Qx = Px[:mid]
    Rx = Px[mid:] 

    in_Q = {id(p) for p in Qx}
    Qy = [p for p in Py if id(p) in in_Q]
    Ry = [p for p in Py if id(p) not in in_Q]

    q0, q1 = divide_and_conquer_closest_pair_rec(Qx, Qy)
    r0, r1 = divide_and_conquer_closest_pair_rec(Rx, Ry)

    if dist(q0, q1) <= dist(r0, r1):
        best0, best1 = q0, q1
    else:
        best0, best1 = r0, r1
    delta = dist(best0, best1)

    line_x_coord = Qx[-1]   # rightmost point of Q defines the dividing line L

    s0, s1 = find_strip_distance(line_x_coord, Py, delta)

    if s0 is not None:      # strip only returns a pair if it beats delta
        return s0, s1
    return best0, best1

def divide_and_conquer_closest_pair(P):
    points = [tuple(p) for p in np.asarray(P).tolist()]   # plain Python tuples
    if len(points) < 2:
        raise ValueError("Need at least 2 points")
    Px = sorted(points, key=lambda p: p[0])   # Sorted by first element (x)
    Py = sorted(Px, key=lambda p: p[1])       # Sorted by second element (y); same objects as Px
    p0, p1 = divide_and_conquer_closest_pair_rec(Px, Py)
    return p0, p1

def warmup():
    rng = np.random.default_rng(seed=42)
    # Perform a few dummy runs to warm up the system
    for _ in range(5):
        # Generate n random points in 2D space
        points = rng.uniform(0, 1000, size=(WARMUP_N, 2))
        brute_force_closest_pair(points)
        
def run_benchmark():

    # Set a random seed for reproducibility
    rng = np.random.default_rng(seed=42)
    results = []

    # Defining test cases for benchmarking
    test_cases = np.arange(1000, 10001, 1000)

    # Write every individual run to a CSV as it finishes (flushed row by row),
    # so the values are kept even if the benchmark is interrupted partway through
    runs_file = open(RUNS_CSV, "w", newline="", encoding="utf-8")
    runs_writer = csv.writer(runs_file)
    runs_writer.writerow(["n", "run", "brute_force_ms", "divide_and_conquer_ms"])
    runs_file.flush()

    # Test the brute-force method for different values of n
    for n in test_cases:

        # Initialize variables to store the total runtime and results for each value of n
        times_bf = 0
        times_dc = 0

        # Run the brute-force method 5 times for each value of n to get an average runtime
        for i in range(5):

            # Generate n random points in 2D space
            points = rng.uniform(0, 1000, size=(n, 2))

            # Get the runtime for finding the closest pair of points using the brute-force method
            start = time.perf_counter()
            closest_pair, min_distance = brute_force_closest_pair(points)
            end = time.perf_counter()

            # Calculate the elapsed time in milliseconds and printing it
            elapsed_ms = (end - start) * 1000
            print(f"Brute force took {elapsed_ms:.3f} ms")
            times_bf += elapsed_ms

            # Print the closest pair of points and the minimum distance
            #print("Closest pair of points (Brute Force):", closest_pair)
            #print("Minimum distance:", min_distance)

            start = time.perf_counter()
            closest_pair_dc = divide_and_conquer_closest_pair(points)
            end = time.perf_counter()

            elapsed_ms_dc = (end - start) * 1000
            print(f"Divide and conquer took {elapsed_ms_dc:.3f} ms")
            times_dc += elapsed_ms_dc

            # Save this run's times right away
            runs_writer.writerow([n, i + 1, elapsed_ms, elapsed_ms_dc])
            runs_file.flush()
            #print("Closest pair of points (Divide and Conquer):", closest_pair_dc)

        # Calculate the average runtime for finding the closest pair of points using the brute-force method
        average_time_bf = times_bf / 5
        average_time_dc = times_dc / 5
        print(f"Average brute-force time for n={n}: {average_time_bf:.3f} ms")
        print(f"Average divide-and-conquer time for n={n}: {average_time_dc:.3f} ms")
        results.append((n, average_time_bf, average_time_dc))

    runs_file.close()
    print(f"Saved individual run times to {RUNS_CSV}")

    # Save the benchmark averages to a CSV file
    with open(RESULTS_CSV, "w", newline="", encoding="utf-8") as output_file:
        writer = csv.writer(output_file)
        writer.writerow(["n", "brute_force_avg_ms", "divide_and_conquer_avg_ms"])
        writer.writerows(results)
    print(f"Saved benchmark averages to {RESULTS_CSV}")

    # Generate theory vs simulated runtime tables for both algorithms
    save_theory_vs_simulated_runtime_tables()

    return results

def load_results(path):
    # Read the benchmark averages back from the CSV file written by run_benchmark()
    with open(path, newline="", encoding="utf-8") as input_file:
        reader = csv.reader(input_file)
        next(reader)  # skip header
        return [(int(n), float(bf), float(dc)) for n, bf, dc in reader]

# Keep output files next to this script, regardless of which folder Python was started from
OUTPUT_DIR = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
RESULTS_CSV = OUTPUT_DIR / "benchmark_averages.csv"
RUNTIME_PLOT = OUTPUT_DIR / "benchmark_runtime.png"
RUNS_CSV = OUTPUT_DIR / "benchmark_runs.csv"
BRUTE_FORCE_THEORY_CSV = OUTPUT_DIR / "brute_force_theory_vs_simulated.csv"
DIVIDE_AND_CONQUER_THEORY_CSV = OUTPUT_DIR / "divide_and_conquer_theory_vs_simulated.csv"
WARMUP_N = 5000

def runtime_theory_rows():
    # Build rows of (n, simulated milliseconds, theory value, c) for each algorithm.
    brute_force_rows = []
    divide_and_conquer_rows = []

    # Read the benchmark averages from the CSV file and calculate the theoretical values and ratios for each algorithm.
    for n, brute_force_ms, divide_and_conquer_ms in sorted(load_results(RESULTS_CSV)):
        # Calculate the theoretical values for each algorithm based on the input size n.
        brute_force_theory = n ** 2
        divide_and_conquer_theory = n * math.log2(n)

        # Append the calculated values to the respective rows for each algorithm.
        brute_force_rows.append((n, brute_force_ms, brute_force_theory,
                                 brute_force_ms / brute_force_theory))
        divide_and_conquer_rows.append((n, divide_and_conquer_ms, divide_and_conquer_theory,
                                       divide_and_conquer_ms / divide_and_conquer_theory))
    return brute_force_rows, divide_and_conquer_rows


def save_theory_vs_simulated_runtime_tables():
    # Generate both theory vs simulated runtime CSVs from the saved benchmark averages
    brute_force_rows, divide_and_conquer_rows = runtime_theory_rows()

    # Save the theory vs simulated runtime CSVs for both algorithms, including the maximum ratio of simulated runtime to theoretical values.
    tables = (
        (BRUTE_FORCE_THEORY_CSV, "theory_n_squared", brute_force_rows),
        (DIVIDE_AND_CONQUER_THEORY_CSV, "theory_n_log2_n", divide_and_conquer_rows),
    )

    # For each algorithm, find the maximum ratio of simulated runtime to theoretical value and save the results to a CSV file.
    for output_path, theory_header, rows in tables:
        max_row = max(rows, key=lambda row: row[3])
        with output_path.open("w", newline="", encoding="utf-8") as output_file:
            writer = csv.writer(output_file)
            writer.writerow(["n", "sim_rt_ms", theory_header, "c=sim/theory"])
            writer.writerows(rows)
            writer.writerow([max_row[0], "", "max c", max_row[3]])
        print(f"Saved theory vs simulated runtime table to {output_path}")


def plot_benchmark_runtimes():

    # Plot the average runtimes of the two algorithms from the saved benchmark averages CSV
    sizes, brute_force_ms, divide_and_conquer_ms = zip(*load_results(RESULTS_CSV))
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(sizes, brute_force_ms, "o-", label="Brute force")
    ax.plot(sizes, divide_and_conquer_ms, "s-", label="Divide and conquer")
    ax.set(xlabel="Number of points (n)", ylabel="Average runtime (ms)")

    # Log Y axes: O(n^2) shows up as a line with slope ~2, O(n log n) with slope just above 1
    #ax.set_yscale("log")
    # Label the x-axis with the actual n values instead of 10^3, 2x10^3, ...
    ax.set_xticks(sizes)
    ax.set_xticklabels([str(n) for n in sizes])
    ax.grid(True, which="both")
    ax.legend()
    fig.tight_layout()
    fig.savefig(RUNTIME_PLOT, dpi=200)
    ax.set_title("Closest Pair of Points Benchmark")
    print(f"Saved plot to {RUNTIME_PLOT}")
    return fig


def plot_runtime_vs_theory():
    # Plot simulated runtimes and scaled theory from the two saved theory tables.
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    comparisons = (
        ("Brute force", BRUTE_FORCE_THEORY_CSV, r"$c_{max}n^2$"),
        ("Divide and conquer", DIVIDE_AND_CONQUER_THEORY_CSV, r"$c_{max}n\log_2 n$"),
    )

    for ax, (name, path, theory_label) in zip(axes, comparisons):
        with path.open(newline="", encoding="utf-8") as input_file:
            reader = csv.reader(input_file)
            next(reader)  # Skip the header.
            rows = [row for row in reader if row]

        # The final row stores the multiplier for every data row in this table.
        if len(rows) < 2 or rows[-1][2:3] != ["max c"]:
            raise ValueError(f"Expected runtime rows and a max c footer in {path}")
        c_max = float(rows[-1][3])
        sizes, simulated_ms, theory_values = zip(*(
            (int(n), float(simulated), float(theory))
            for n, simulated, theory, _ in rows[:-1]
        ))
        # Use the same multiplier at every size to put theory on the millisecond scale.
        scaled_theory_ms = [c_max * theory for theory in theory_values]
        ax.plot(sizes, simulated_ms, "o-", label="Simulated average")
        ax.plot(sizes, scaled_theory_ms, "--", label=theory_label)
        ax.set(title=name, xlabel="Number of points (n)", ylabel="Average runtime (ms)")
        ax.grid(alpha=0.25)
        ax.legend()

    fig.tight_layout()
    output_path = OUTPUT_DIR / "benchmark_runtime_vs_theory.png"
    fig.savefig(output_path, dpi=200)
    print(f"Saved plot to {output_path}")
    return fig


# %% Run the benchmark (slow) - only re-run this when the algorithms or test sizes change
if __name__ == "__main__":
    warmup()
    run_benchmark()

# %% Plot the results - tweak and re-run this cell freely; it reads the saved CSV instead of re-running the benchmark
# The plot shows one line for the brute-force method and one for the divide-and-conquer method,
# with the number of points on the x-axis and the average runtime on the y-axis.
if __name__ == "__main__":

    # Plot the average runtimes of the two algorithms from the saved benchmark averages CSV
    plot_benchmark_runtimes()

    # Plot runtimes and scaled theory from the two saved theory vs simulated runtime tables
    plot_runtime_vs_theory()

    # Show the plots
    plt.show()
# %%
