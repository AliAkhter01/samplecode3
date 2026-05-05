from ortools.sat.python import cp_model

class NQueenPrinter(cp_model.CpSolverSolutionCallback):
    def __init__(self, queens):
        cp_model.CpSolverSolutionCallback.__init__(self)
        self.__queens = queens
        self.__solution_count = 0

    def on_solution_callback(self):
        self.__solution_count += 1
        size = len(self.__queens)
        print(f"Solution {self.__solution_count}:")
        
   
        for i in range(size):       # Rows
            line = ""
            for j in range(size):   # Columns
                
                if self.value(self.__queens[j]) == i:
                    line += "Q "
                else:
                    line += "_ "
            print(line)
        print()

    @property
    def solution_count(self):
        return self.__solution_count

def solve_n_queens(n):
    model = cp_model.CpModel()


    queens = [model.new_int_var(0, n - 1, f'q{i}') for i in range(n)]
    model.add_all_different(queens)

    model.add_all_different(queens[i] + i for i in range(n))
   
    model.add_all_different(queens[i] - i for i in range(n))

    solver = cp_model.CpSolver()
    solver.parameters.enumerate_all_solutions = True
    printer = NQueenPrinter(queens)

    # 5. Solve
    solver.solve(model, printer)
    print(f"Total solutions found: {printer.solution_count}")

# Run for a 4x4 board
solve_n_queens(4)