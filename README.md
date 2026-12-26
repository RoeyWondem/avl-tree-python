# Self-Balancing AVL Tree & BST Empirical Benchmark (Python)

A from-scratch Python implementation of a self-balancing **AVL Tree** and standard **Binary Search Tree (BST)**, paired with unit/stress tests, an empirical benchmarking suite, and performance visualizations across sorted and randomized workloads up to $n = 307,200$ insertions.

---

## Project Structure

- `AVLTree.py` — Core `AVLNode` and dual-mode `AVLTree` implementation (`is_avl=True/False`) using a shared virtual sentinel node.
- `advanced_tester.py` — Unit and stress tests covering edge cases (root deletion with two children, virtual sentinel integrity, double RL rotations, random insert/delete cycles).
- `experiments.py` — Runs the 4 benchmark experiments for $n = 300 \cdot 2^i$ ($i = 1, \dots, 10$) and exports results to `results.csv`.
- `plot_graphs.py` — Generates log-scale runtime, height, rotation, and height-change visualizations from `results.csv`.
- `results.csv` — Precomputed benchmark dataset from the full run.

---

## How to Run

```bash
# Run unit & stress tests
python advanced_tester.py

# Regenerate graphs from the included benchmark data (requires pandas & matplotlib)
pip install pandas matplotlib
python plot_graphs.py

# Re-run full empirical benchmarks from scratch (note: sorted BST up to n=307,200 takes ~1.6 hours)
python experiments.py
```

---

## Empirical Benchmark Results ($n = 307,200$)

| Experiment | Final Height | Total Rotations | Total Height Changes | Runtime (ms) |
| :--- | :---: | :---: | :---: | :---: |
| **BST (Sorted)** | 307,199 | 0 | 0 | 5,865,748.47 (~1.63 hrs) |
| **AVL (Sorted)** | 18 | 307,181 | 614,377 | 1,393.75 (~1.39 s) |
| **BST (Random, avg of 20)** | 44.15 | 0 | 0 | 1,624.75 (~1.62 s) |
| **AVL (Random, avg of 20)** | 21.00 | 214,605.15 | 548,459.70 | 2,187.03 (~2.19 s) |

### Key Takeaways

1. **Over 4,200× Speedup on Sorted Workloads:** Under worst-case sorted input, the standard BST degenerated into a linked list of height $n - 1$ (`307,199`), taking over 1.6 hours. The AVL tree maintained an optimal logarithmic height of `18` ($\log_2(307,200) \approx 18.23$) and finished in `1.39` seconds.
2. **Maintenance Overhead on Random Input:** On randomized inputs, the unbalanced BST remained reasonably shallow (`44.15`) and ran faster than the AVL tree (`1.62 s` vs. `2.19 s`), illustrating the constant-factor overhead of balance-factor checks, height updates, and pointer rotations.
3. **$O(1)$ Amortized Insertion Rebalancing:** Sorted AVL insertions averaged $\le 1$ rotation (`0.9999` per insert; `0.6985` on random input) and stabilized at `2.00` height updates per insertion, empirically validating $O(1)$ amortized rebalancing for insertion-only sequences.
4. **Cascading Rotations on Deletion:** Deleting the minimum leaf from a 1,000-node sorted AVL tree triggered `4` cascading rotations up to the root, demonstrating why mixed insert/delete workloads break the $O(1)$ amortized rebalancing bound.

---

## Visualizations

### Runtime & Tree Height (BST vs. AVL)
![Runtime Comparison](graph_1_time.png)
![Tree Height Comparison](graph_2_height.png)

### AVL Rebalancing Cost (Rotations & Height Changes)
![Total Rotations](graph_3_rotations.png)
![Total Height Changes](graph_4_height_changes.png)
