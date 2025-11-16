# Array Segmentation with Minimum Cost

## Problem Description

Given an array of integers and a target number of segments `k`, this algorithm finds the optimal way to split the array into `k` contiguous segments that minimizes the total cost.

The cost function for each segment is defined as:
- **Segment Cost**: The square of the sum of all elements in the segment
- **Total Cost**: Sum of all segment costs + `k * c` (where `c` is a base operation cost)

Mathematically: `C(l, r) = (sum(a[i] for i in range(l, r+1)))^2`

## Solution Evolution

This implementation represents the optimized solution to the array segmentation problem. For a detailed explanation of the optimization journey from the naive O(n^k) brute-force approach through O(k * n²) dynamic programming to the final O(k * n log n) solution using Convex Hull Trick and Li-Chao Tree, please refer to the accompanying PDF document.

## Implementation Overview
This solution uses **Dynamic Programming with Convex Hull Trick optimization** via a **Li-Chao Tree**.

### Key Components

1. **Dynamic Programming**: 
   - `dp[i][j]` represents the minimum cost to partition the first `j+1` elements into `i+1` segments
   - Base case: `dp[0][i]` = cost of single segment from index 0 to i

2. **Li-Chao Tree**: 
   - A segment tree variant that efficiently maintains a set of lines
   - Supports adding lines and querying for minimum y-value at any x-coordinate
   - Used to optimize the DP transition from O(n²) to O(n log n) per segment count

3. **Optimization Insight**:
   - The DP recurrence can be reformulated as finding the minimum of linear functions
   - Each previous state contributes a line: `y = -2*prefix[j]*x + (dp[j] + prefix[j]²)`
   - Query at `x = prefix[i]` to find the best previous split point

### Time Complexity
- **Overall**: O(k * n log n)
  - k iterations for number of segments
  - n elements to process per iteration
  - log n for Li-Chao Tree operations

### Space Complexity
- **O(k * n)** for the DP table
- **O(n)** for the Li-Chao Tree

## Example

```python
arr = [1, -2, 3, 4, -1]
k = 2
c = 0

# Optimal segmentation: [1, -2, 3] and [4, -1]
# Cost: (1-2+3)² + (4-1)² = 4 + 9 = 13
```

## Usage

```python
solver = findMinSolution()
min_cost = solver.solve(k=2, arr=[1, -2, 3, 4, -1])
total_cost = min_cost + k * c
print(total_cost)  # Output: 13
```
