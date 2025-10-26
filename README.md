# Swarm Intelligence Algorithms Framework

**Author:** Nguyễn Huy Hoàng - 23122031

## Overview

This project implements a flexible framework for solving optimization problems using swarm intelligence algorithms, specifically Particle Swarm Optimization (PSO) and Ant Colony Optimization (ACO).

## Architecture

### Factory Pattern
The framework uses the Factory pattern to allow easy selection and instantiation of different algorithms:

```python
from factory import SolverFactory
from problems import TSPProblem, RastriginProblem

# Create problem
tsp = TSPProblem.load_tsplib("brazil58.tsp")

# Create solver using factory
solver = SolverFactory.create_solver("PSO", tsp, n_particles=50, max_iter=200)

# Solve
solution, fitness = solver.solve()
```

## Supported Algorithms

### 1. Particle Swarm Optimization (PSO)
- **Continuous optimization**: Standard PSO with velocity and position updates
- **Discrete optimization**: Swap-based PSO for permutation problems like TSP
- **Parameters**: `n_particles`, `max_iter`, `w` (inertia), `c1` (cognitive), `c2` (social)

### 2. Ant Colony Optimization (ACO)
- **Discrete optimization**: Pheromone-based tour construction for TSP
- **Continuous optimization**: Discretized space with pheromone-guided selection
- **Parameters**: `n_ants`, `max_iter`, `alpha` (pheromone importance), `beta` (heuristic importance), `rho` (evaporation rate)

## Supported Problems

### 1. Traveling Salesman Problem (TSP)
- TSPLIB format support (EXPLICIT + UPPER_ROW)
- Example: `brazil58.tsp` (58 cities in Brazil)

```python
tsp = TSPProblem.load_tsplib("brazil58.tsp")
```

### 2. Rastrigin Function
- Continuous multimodal optimization
- Known optimum: f(0,...,0) = 0

```python
rastrigin = RastriginProblem(dim=2, bounds=(-5.12, 5.12))
```

## File Structure

```
/Users/leonard/AI/
├── problems.py          # Problem definitions (TSP, Rastrigin)
├── factory.py           # Factory pattern for algorithm selection
├── brazil58.tsp         # TSP dataset (58 cities)
├── PSO.ipynb           # PSO implementation and demos
└── ACO.ipynb           # ACO implementation and demos
```

## Usage Examples

### Example 1: Solve TSP with PSO

```python
import numpy as np
from factory import SolverFactory
from problems import TSPProblem

np.random.seed(42)

tsp = TSPProblem.load_tsplib("brazil58.tsp")
solver = SolverFactory.create_solver("PSO", tsp, n_particles=50, max_iter=300)
tour, distance = solver.solve()

print(f"Best tour distance: {distance:.2f}")
```

### Example 2: Solve TSP with ACO

```python
solver = SolverFactory.create_solver("ACO", tsp, n_ants=30, max_iter=200)
tour, distance = solver.solve()

print(f"Best tour distance: {distance:.2f}")
```

### Example 3: Solve Rastrigin with PSO

```python
from problems import RastriginProblem

rastrigin = RastriginProblem(dim=2)
solver = SolverFactory.create_solver("PSO", rastrigin, n_particles=50, max_iter=200)
solution, fitness = solver.solve()

print(f"Best fitness: {fitness:.6f}")
```

### Example 4: Compare Algorithms

```python
np.random.seed(42)

tsp = TSPProblem.load_tsplib("brazil58.tsp")

pso_solver = SolverFactory.create_solver("PSO", tsp, n_particles=50, max_iter=200)
pso_tour, pso_distance = pso_solver.solve()

aco_solver = SolverFactory.create_solver("ACO", tsp, n_ants=50, max_iter=200)
aco_tour, aco_distance = aco_solver.solve()

print(f"PSO: {pso_distance:.2f}")
print(f"ACO: {aco_distance:.2f}")
```

## Notebooks

### PSO.ipynb
- PSO algorithm implementation
- Demo on Rastrigin function
- Demo on TSP (brazil58)
- Robustness analysis (10 runs)
- Convergence visualization
- Performance distribution plots

### ACO.ipynb
- ACO algorithm implementation
- Demo on TSP (brazil58)
- Demo on Rastrigin function
- Pheromone matrix visualization
- Robustness analysis (10 runs)
- PSO vs ACO comparison

## Visualization Features

- Convergence curves
- Distribution histograms
- Pheromone heatmaps (ACO)
- Side-by-side algorithm comparisons

## Key Features

- **Factory pattern** for flexible algorithm selection
- **Clean separation** of problems and solvers
- **Unified interface** for all algorithms
- **Production-style code** (no comments)
- **Comprehensive analysis** (robustness, convergence, comparison)
- **TSPLIB support** for standard TSP datasets

## Dependencies

```python
numpy
matplotlib
seaborn
```

## Installation

```bash
pip install numpy matplotlib seaborn
```

## Running the Notebooks

1. Open `PSO.ipynb` or `ACO.ipynb` in Jupyter
2. Run all cells to see algorithm performance
3. Modify parameters to experiment with different configurations

## References

- Wang, D., Tan, D., & Liu, L. (2018). Particle swarm optimization algorithm: an overview. Soft computing, 22(2), 387-408.
- Dorigo, M., Birattari, M., & Stutzle, T. (2007). Ant colony optimization. IEEE computational intelligence magazine, 1(4), 28-39.

