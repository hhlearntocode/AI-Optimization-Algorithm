import numpy as np

class RastriginProblem:
    def __init__(self, dim=2, bounds=(-5.12, 5.12)):
        self.dim = dim
        self.bounds = bounds
        self.type = "continuous"
        
    def fitness(self, x):
        A = 10
        n = len(x)
        return A * n + np.sum(x**2 - A * np.cos(2 * np.pi * x))
    
    def is_valid(self, x):
        return np.all(x >= self.bounds[0]) and np.all(x <= self.bounds[1])


class TSPProblem:
    def __init__(self):
        self.distance_matrix = None
        self.n_cities = 0
        self.name = ""
        self.type = "discrete"
        
    @classmethod
    def load_tsplib(cls, filename):
        problem = cls()
        
        with open(filename, 'r') as f:
            lines = f.readlines()
        
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            
            if line.startswith('NAME'):
                problem.name = line.split(':')[1].strip()
            elif line.startswith('DIMENSION'):
                problem.n_cities = int(line.split(':')[1].strip())
            elif line.startswith('EDGE_WEIGHT_SECTION'):
                i += 1
                weights = []
                while i < len(lines):
                    line = lines[i].strip()
                    if line == 'EOF' or line == '':
                        break
                    weights.extend([int(x) for x in line.split()])
                    i += 1
                
                problem.distance_matrix = np.zeros((problem.n_cities, problem.n_cities))
                
                idx = 0
                for row in range(problem.n_cities):
                    for col in range(row + 1, problem.n_cities):
                        problem.distance_matrix[row][col] = weights[idx]
                        problem.distance_matrix[col][row] = weights[idx]
                        idx += 1
                break
            
            i += 1
        
        return problem
    
    def calculate_distance(self, tour):
        total_distance = 0
        for i in range(len(tour)):
            from_city = tour[i]
            to_city = tour[(i + 1) % len(tour)]
            total_distance += self.distance_matrix[from_city][to_city]
        return total_distance
    
    def fitness(self, tour):
        return self.calculate_distance(tour)

