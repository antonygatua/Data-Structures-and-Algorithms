# Algorithms: A Foundational Overview
---

## What are Algorithms?

An algorithm is a step by step procedure or set of instructions designed to solve a problem or accomplish a specific task. Provide a logical sequence of actions that a computer can follow to achieve a desired outcome.

---

A Foundational Overview## Key purpose of Algorithms
* **Problem solving**: Break down complex problems into smaller, manageable steps, simplifying the solution process.
* **Efficiency**: Well crafted algorithms optimze program performance by reducing the time and resources needed to complete tasks.
* **Reusability**: Once developed, algorithms can be reused and adapted for similar problems, streamlining the software development process.
* **Abstraction** Algorithms offer a high-level solutions approach, independent of specific programming languages or implementation details.
---

## Representing Algorithms

Algorithms can be effectively communicated and documented in several ways:

1.  **Pseudocode:** A human-readable, simplified description of the algorithm's steps that is closer to plain English than code.
2.  **Flowcharts:** Visual diagrams that map out the logical flow, steps, and decision points of the procedure. 
3.  **Programming Languages:** The direct implementation of the logic into executable code (e.g., Python, Java, C++).

---

## Common Techniques & Complexity

Algorithms can range from simple to highly complex. They often utilize **data structures** (like arrays, lists, trees, or graphs) to efficiently manage and manipulate data.

### Techniques Employed

* **Recursion:** A method where a function calls itself to solve smaller, identical subproblems until a base case is reached.
* **Divide-and-Conquer:** A strategy of breaking a large problem into two or more smaller, independent subproblems, solving them, and combining the results.
* **Dynamic Programming:** Solving problems by storing and reusing the results of overlapping subproblems to avoid redundant calculations.

### Measuring Efficiency

The quality and performance of an algorithm are primarily evaluated based on its resource usage, expressed through **Big O Notation ($\mathcal{O}$)**:

* **Time Complexity:** Measures how the execution time of the algorithm grows relative to the size of the input data ($n$).
* **Space Complexity:** Measures the amount of memory or storage required by the algorithm in relation to the input size ($n$).

---

## Types of Algorithms

### Sorting Algorithms 
Sorting algorithms organize data in a particular order (e.g., ascending or descending). 

| Algorithm Category | Example Algorithms | Time Complexity (Average) | Key Characteristics |
| :--- | :--- | :--- | :--- |
| **Simple / $\mathcal{O}(n^2)$** | Bubble Sort, Selection Sort, Insertion Sort | $\mathcal{O}(n^2)$ | Simple to implement; inefficient for large datasets. Insertion sort is adaptive (fast on nearly sorted data). |
| **Efficient / $\mathcal{O}(n \log n)$** | Merge Sort, Quick Sort, Heap Sort | $\mathcal{O}(n \log n)$ | Highly efficient for large datasets. Merge Sort is stable. Quick Sort is often fastest in practice but has a worst-case $\mathcal{O}(n^2)$. |
| **Non-Comparison** | Counting Sort, Radix Sort, Bucket Sort | $\mathcal{O}(n+k)$ or $\mathcal{O}(n)$ | Do not use comparisons. They exploit specific data properties (like integer range) to achieve linear time, but are limited to specific data types. |

