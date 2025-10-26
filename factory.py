class Solver:
    def __init__(self, problem, **params):
        self.problem = problem
        self.params = params
        
    def solve(self):
        raise NotImplementedError("Subclasses must implement solve()")


class SolverFactory:
    _registry = {}
    
    @classmethod
    def register(cls, name, solver_class):
        cls._registry[name] = solver_class
    
    @classmethod
    def create_solver(cls, algorithm_name, problem, **params):
        if algorithm_name not in cls._registry:
            raise ValueError(f"Unknown algorithm: {algorithm_name}. Available: {list(cls._registry.keys())}")
        
        solver_class = cls._registry[algorithm_name]
        return solver_class(problem, **params)

