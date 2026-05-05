from ortools.sat.python import cp_model


class NamePrinter(cp_model.CpSolverSolutionCallback):
    def __init__(self,var):
        cp_model.CpSolverSolutionCallback.__init__(self)
        self.__var=var
        self.count=0
        
    def on_solution_callback(self):
        res={v.name(): self.value(v) for v in self.__var}
        self.count+=1
        print(f"Solution: {self.count},{res}")
model=cp_model.CpModel()
alice=model.new_int_var(0,2,'alice')
bob=model.new_int_var(0,2,'bob')
john=model.new_int_var(0,2,'john')


model.add_all_different([alice,bob,john])
model.add(alice!=0)

solver=cp_model.CpSolver()
solver.parameters.enumerate_all_solutions=True
printer=NamePrinter([alice,bob,john])
solver.solve(model,printer)
