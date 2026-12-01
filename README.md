# CampusFlow — Campus Logistics & Resource Optimization System

**A Design and Analysis of Algorithms (DAA) project in Python**

CampusFlow is an original, dataset-driven academic project that models small campus logistics problems. It helps a campus operations team:

1. prioritize work orders using **Merge Sort**;
2. choose a valuable set of supplies under a fixed carrying budget using **0/1 Knapsack (Dynamic Programming)**;
3. find shortest paths between campus locations using **Dijkstra's Algorithm**;
4. construct a delivery visit order using **Nearest Neighbour**;
5. improve that order using **2-opt local search**.

The project is designed for algorithm study and demonstration. It is not a live navigation or production dispatch system.

## Features

- Separate, readable implementation for each algorithm.
- JSON datasets for campus locations, work orders, and supply items.
- A command-line demo that runs all algorithms on the included dataset.
- Unit tests using Python's built-in `unittest` framework.
- Benchmark script that exports timing results to CSV and optionally creates a chart.
- Academic report explaining the problem, algorithms, complexity, results, and limitations.

## Project structure

```text
CampusFlow_DAA/
├── campusflow/
│   ├── __init__.py
│   ├── algorithms/
│   │   ├── __init__.py
│   │   ├── merge_sort.py
│   │   ├── knapsack.py
│   │   ├── dijkstra.py
│   │   └── route_optimization.py
│   ├── data_loader.py
│   ├── demo.py
│   └── optimizer.py
├── datasets/
│   ├── campus_locations.json
│   ├── work_orders.json
│   └── supply_items.json
├── tests/
│   ├── test_merge_sort.py
│   ├── test_knapsack.py
│   ├── test_dijkstra.py
│   └── test_route_optimization.py
├── benchmarks/
│   └── run_benchmarks.py
├── reports/
│   └── CampusFlow_DAA_Report.pdf
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or newer
- `matplotlib` is optional and only needed for benchmark chart generation.

## Run the project

Open a terminal in the `CampusFlow_DAA` directory.

### 1. (Optional) Create and activate a virtual environment

**Windows PowerShell**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Install optional chart dependency

```powershell
pip install -r requirements.txt
```

### 3. Run the complete demonstration

```powershell
python -m campusflow.demo
```

The demo prints:
- work orders sorted by priority;
- the selected supply items and total value within the carrying capacity;
- shortest paths from the Operations Office;
- a route before and after 2-opt improvement.

### 4. Run unit tests

```powershell
python -m unittest discover -s tests -v
```

### 5. Run benchmarks

```powershell
python benchmarks/run_benchmarks.py
```

The benchmark script writes `benchmarks/results.csv`. If Matplotlib is installed, it also writes `benchmarks/benchmark_chart.png`.

## Algorithms and analysis

| Algorithm | CampusFlow use case | Time complexity | Extra space |
|---|---|---:|---:|
| Merge Sort | Sort work orders by priority | O(n log n) | O(n) |
| 0/1 Knapsack (DP) | Select supplies under capacity | O(nW) | O(nW) in this implementation |
| Dijkstra (binary heap) | Shortest paths on a non-negative weighted graph | O((V + E) log V) | O(V + E) |
| Nearest Neighbour | Construct a delivery tour | O(n²) | O(n) |
| 2-opt | Improve a tour by reversing route segments | O(n²) per pass | O(1) extra, excluding route copy |

Here, `n` is the number of items/work orders, `W` is the integer capacity, `V` is the number of vertices, and `E` is the number of edges.

## Dataset format

- `campus_locations.json`: named campus nodes and weighted undirected connections.
- `work_orders.json`: maintenance/logistics jobs with priority and estimated duration.
- `supply_items.json`: supplies with integer weights and estimated utility values.

You can edit the JSON files to create new scenarios. Keep location IDs consistent across files.

## Example interpretation

The demo uses the Operations Office as the route origin. Dijkstra computes the shortest distance from that source to every reachable location. The route-planning algorithms use the shortest-path distances between delivery stops to build and improve a closed tour.

## Limitations and assumptions

- All graph edge weights must be non-negative.
- Knapsack weights and capacity are positive integers (zero weight is allowed).
- The route algorithms assume every selected stop is mutually reachable.
- Nearest Neighbour is a heuristic and does not guarantee the globally optimal travelling-salesperson tour.
- 2-opt improves a route through local exchanges but does not guarantee a global optimum.
- Benchmark times depend on the computer, Python version, and workload; they are illustrative, not universal.

## Academic integrity and customization

This is an independently structured project template. Before submission, review the code, run the tests, understand each algorithm, and customize the dataset, screenshots, and report to match your course requirements. Do not claim benchmark measurements from another machine as your own.

## Author

**Shubham Gautam**  
B.Tech — Computer Science and Engineering (AI & ML)

## License

For academic and learning use. Add a license if your course or team requires one.
