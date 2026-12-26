import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load the data
df = pd.read_csv('results.csv')

# Split data by experiment type
bst_sorted = df[df['Experiment_Type'] == '1_BST_Sorted']
avl_sorted = df[df['Experiment_Type'] == '2_AVL_Sorted']
bst_random = df[df['Experiment_Type'] == '3_BST_Random']
avl_random = df[df['Experiment_Type'] == '4_AVL_Random']

# Set global plotting style
plt.style.use('ggplot')

# -------------------------------------------------------------
# Graph 1: Time vs n (Logarithmic Y-axis due to BST Sorted extreme values)
# -------------------------------------------------------------
plt.figure(figsize=(10, 6))
plt.plot(bst_sorted['n'], bst_sorted['Time_ms'], marker='o', label='BST Sorted')
plt.plot(avl_sorted['n'], avl_sorted['Time_ms'], marker='s', label='AVL Sorted')
plt.plot(bst_random['n'], bst_random['Time_ms'], marker='^', label='BST Random')
plt.plot(avl_random['n'], avl_random['Time_ms'], marker='d', label='AVL Random')
plt.yscale('log') # Log scale because BST Sorted is massive
plt.xscale('log', base=2)
plt.title('Run Time as a Function of n (Log Scale)')
plt.xlabel('n (Input Size)')
plt.ylabel('Time (ms) - Log Scale')
plt.legend()
plt.tight_layout()
plt.savefig('graph_1_time.png')

# -------------------------------------------------------------
# Graph 2: Height vs n
# -------------------------------------------------------------
plt.figure(figsize=(10, 6))
plt.plot(bst_sorted['n'], bst_sorted['Height'], marker='o', label='BST Sorted')
plt.plot(avl_sorted['n'], avl_sorted['Height'], marker='s', label='AVL Sorted')
plt.plot(bst_random['n'], bst_random['Height'], marker='^', label='BST Random')
plt.plot(avl_random['n'], avl_random['Height'], marker='d', label='AVL Random')
plt.title('Tree Height as a Function of n')
plt.xlabel('n (Input Size)')
plt.ylabel('Tree Height')
plt.yscale('log')
plt.xscale('log', base=2)
plt.legend()
plt.tight_layout()
plt.savefig('graph_2_height.png')

# -------------------------------------------------------------
# Graph 3: Rotations vs n (AVL Only)
# -------------------------------------------------------------
plt.figure(figsize=(10, 6))
plt.plot(avl_sorted['n'], avl_sorted['Rotations'], marker='s', label='AVL Sorted', color='blue')
plt.plot(avl_random['n'], avl_random['Rotations'], marker='d', label='AVL Random', color='purple')
plt.title('Total Rotations as a Function of n (AVL Only)')
plt.xlabel('n (Input Size)')
plt.ylabel('Total Rotations')
plt.xscale('log', base=2)
plt.legend()
plt.tight_layout()
plt.savefig('graph_3_rotations.png')

# -------------------------------------------------------------
# Graph 4: Height Changes vs n (AVL Only)
# -------------------------------------------------------------
plt.figure(figsize=(10, 6))
plt.plot(avl_sorted['n'], avl_sorted['Height_Changes'], marker='s', label='AVL Sorted', color='blue')
plt.plot(avl_random['n'], avl_random['Height_Changes'], marker='d', label='AVL Random', color='purple')
plt.title('Total Height Changes as a Function of n (AVL Only)')
plt.xlabel('n (Input Size)')
plt.ylabel('Total Height Changes')
plt.xscale('log', base=2)
plt.legend()
plt.tight_layout()
plt.savefig('graph_4_height_changes.png')

print("All 4 graphs have been generated and saved as PNG files!")