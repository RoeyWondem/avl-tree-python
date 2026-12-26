import csv
import random
import sys
import time
from AVLTree import AVLTree

# Increase recursion limit for worst-case degenerate BST height calculation
sys.setrecursionlimit(500000)


def run_experiment(is_avl, n, is_random):
    """Run a benchmark experiment and return averaged metrics:
    (height, rotations, height_changes, time_ms, time_ops)
    """
    if is_random:
        # Average over 20 independent random permutations
        total_avg_height = 0
        total_avg_rotations = 0
        total_avg_height_changes = 0
        total_avg_time_ms = 0
        total_avg_time_ops = 0

        for _ in range(20):
            T = AVLTree(is_avl)
            keys = list(range(1, n + 1))
            random.shuffle(keys)

            total_search_time = 0
            total_rotations = 0
            total_height_changes = 0

            start_time = time.time()
            for key in keys:
                _, s_time, rots, h_changes = T.insert(key, str(key))
                total_search_time += s_time
                total_rotations += rots
                total_height_changes += h_changes
            end_time = time.time()

            total_avg_height += T.get_height()
            total_avg_rotations += total_rotations
            total_avg_height_changes += total_height_changes
            total_avg_time_ms += (end_time - start_time) * 1000
            total_avg_time_ops += (total_search_time + total_rotations + total_height_changes)

        return (
            total_avg_height / 20,
            total_avg_rotations / 20,
            total_avg_height_changes / 20,
            total_avg_time_ms / 20,
            total_avg_time_ops / 20,
        )

    else:
        # Single deterministic run with ascending keys (1..n)
        T = AVLTree(is_avl)
        keys = list(range(1, n + 1))

        total_search_time = 0
        total_rotations = 0
        total_height_changes = 0

        start_time = time.time()
        for key in keys:
            _, s_time, rots, h_changes = T.insert(key, str(key))
            total_search_time += s_time
            total_rotations += rots
            total_height_changes += h_changes
        end_time = time.time()

        height = T.get_height()
        time_ms = (end_time - start_time) * 1000
        time_ops = total_search_time + total_rotations + total_height_changes

        return height, total_rotations, total_height_changes, time_ms, time_ops


def main():
    print("Starting benchmark experiments... (full run may take over an hour due to sorted BST)")

    with open('results.csv', 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Experiment_Type', 'i', 'n', 'Height', 'Rotations', 'Height_Changes', 'Time_ms', 'Time_ops'])

        for i in range(1, 11):
            n = 300 * (2 ** i)
            print(f"\n--- Running for i = {i} (n = {n}) ---")

            print("  -> Experiment 1: BST Sorted...")
            h, r, hc, t_ms, t_ops = run_experiment(is_avl=False, n=n, is_random=False)
            writer.writerow(['1_BST_Sorted', i, n, h, r, hc, t_ms, t_ops])

            print("  -> Experiment 2: AVL Sorted...")
            h, r, hc, t_ms, t_ops = run_experiment(is_avl=True, n=n, is_random=False)
            writer.writerow(['2_AVL_Sorted', i, n, h, r, hc, t_ms, t_ops])

            print("  -> Experiment 3: BST Random (avg of 20 runs)...")
            h, r, hc, t_ms, t_ops = run_experiment(is_avl=False, n=n, is_random=True)
            writer.writerow(['3_BST_Random', i, n, h, r, hc, t_ms, t_ops])

            print("  -> Experiment 4: AVL Random (avg of 20 runs)...")
            h, r, hc, t_ms, t_ops = run_experiment(is_avl=True, n=n, is_random=True)
            writer.writerow(['4_AVL_Random', i, n, h, r, hc, t_ms, t_ops])

            # Flush results after each n to preserve progress
            file.flush()

    print("\nBenchmarks completed successfully! Results saved to 'results.csv'.")


if __name__ == '__main__':
    random.seed(42)
    main()