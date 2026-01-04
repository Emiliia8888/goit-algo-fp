
# Task 1
```text
=== Reverse a Linked List ===
Original: 1 -> 2 -> 3 -> 4 -> 5 -> None
Reversed: 5 -> 4 -> 3 -> 2 -> 1 -> None

=== Sort a Linked List (Insertion Sort) ===
Before sorting: 4 -> 1 -> 3 -> 2 -> 5 -> None
After sorting: 1 -> 2 -> 3 -> 4 -> 5 -> None

=== Merge Two Sorted Linked Lists ===
List 1: 1 -> 3 -> 5 -> None
List 2: 2 -> 4 -> 6 -> None
Merged list: 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> None
```

# Task 2
A "Pythagorean tree" is based on squares. Binary tree fractals are normally drawn with lines as shown in the image.  I have implemented a Pythagorean tree as requested.

# Task 3
With Graph:
```python
graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('A', 4), ('C', 1), ('D', 5)],
    'C': [('A', 2), ('B', 1), ('D', 8), ('E', 10)],
    'D': [('B', 5), ('C', 8), ('E', 2), ('F', 6)],
    'E': [('C', 10), ('D', 2), ('F', 3)],
    'F': [('D', 6), ('E', 3)]
}
```
Shortest distancs are:
```text
Shortest distances from A
A → A = 0
A → B = 3
A → C = 2
A → D = 8
A → E = 10
A → F = 13
```
# Task 4
A `build_tree` function was implemented to take a "pile" (stack) and cenvert it to a tree suitable for visualisation
![Task4 Tree](./task4.png)

# Task 5
Depth First Search (dfs) and Breadth Fist Search (bfs) algorithms were implemented for the Tree structure used in Task4.

| Depth First Search | Breadth First Search |
|------------------------|--------------------------|
| ![](./task5_dfs.png)    | ![](./task5_bfs.png)     |

# Task 6
* Greedy is much faster (O(n log n))
* Dynamic Programming is slower (O(n × budget))
* DP finds better calorie total
* Greedy may miss optimal combinations

```text
Budget: 100, Runs: 5000
Greedy avg time: 0.002062 ms
DP avg time:     0.099442 ms

Results:
Greedy → Items: ['Cola', 'Hot-dog', 'Pepsi', 'Potato'], Calories: 870
DP     → Items: ['Cola', 'Pepsi', 'Pizza', 'Potato'], Calories: 970

Process finished with exit code 0
```
# Task 7
For a Monte-Carlo simulation of 1M tries, the simulation probabilities are tabulated and compared to actual calculated probabilities.

| Sum | Simulation Count | Simulation Probability (%) | Theoretical Probability (%) |
|----:|-----------------:|---------------------------:|----------------------------:|
| 2  |           28,193 |                       2.82 |                        2.78 |
| 3  |           55,325 |                       5.53 |                        5.56 |
| 4  |           83,465 |                       8.35 |                        8.33 |
| 5  |          111,165 |                      11.12 |                       11.11 |
| 6  |          139,669 |                      13.97 |                       13.89 |
| 7  |          167,274 |                      16.73 |                       16.67 |
| 8  |          138,437 |                      13.84 |                       13.89 |
| 9  |          110,940 |                      11.09 |                       11.11 |
| 10 |           82,573 |                       8.26 |                        8.33 |
| 11 |           55,512 |                       5.55 |                        5.56 |
| 12 |           27,447 |                       2.74 |                        2.78 |

The simulation results closely match the theoretical probability distribution for two dice. As expected, the sum of 7 occurred most frequently, reflecting the fact that it has the greatest number of possible combinations. Sums closer to the extremes (2 and 12) occurred least frequently, due to having only one possible combination.

Overall, the simulation successfully demonstrates the expected probability distribution of the sums of two dice and confirms the effectiveness of the Monte Carlo method for approximating theoretical probabilities through repeated random sampling.
