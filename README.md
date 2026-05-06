


This project implements the **A* Search Algorithm** to help a logistics company find the most efficient delivery route through the Mahikeng Local Municipality. The goal is to navigate from **Disaneng** to **Coligny** while minimizing total travel distance and considering city traffic levels.


The algorithm uses the formula:  
**f(n) = g(n) + h(n)**

* **g(n)**: The actual road distance (cost) between cities.
* **h(n)**: The heuristic value representing "Node Traffic." This estimate helps the algorithm prioritize paths that are likely to be faster.
* **f(n)**: The total estimated cost of the cheapest solution through node *n*.


* **Language**: Python 3.
* **Data Structures**: Used a `Priority Queue` (via `heapq`) to always explore the node with the lowest f-score first.
* **Graph**: Represented as an adjacency list of cities in the Mahikeng municipality.

Based on the successful execution of the program:
* **Starting City**: Disaneng.
* **Destination City**: Coligny.
* **Optimal Path**: `['Disaneng', 'Mahikeng', 'Bakerville', 'Lichtenburg', 'Coligny']`.
* **Total Travel Distance**: **110 km**.


1. Ensure Python is installed on your system.
2. Run the script using the following command in your terminal:
   ```bash
   python A_star_search.py
