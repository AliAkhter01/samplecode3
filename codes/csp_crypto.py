from ortools.sat.python import cp_model

class CryptoPrinter(cp_model.CpSolverSolutionCallback):
    def __init__(self,var):
        cp_model.CpSolverSolutionCallback.__init__(self)
        self.__var=var
    
    def on_solution_callback(self):
        res={v.name():  self.value(v) for v in self.__var}
        print(f"Solution: {res}")

model=cp_model.CpModel()

s=model.new_int_var(1,9,'s')
e=model.new_int_var(0,9,'e')
n=model.new_int_var(0,9,'n')
d=model.new_int_var(0,9,'d')
m=model.new_int_var(1,9,'m')
o=model.new_int_var(0,9,'o')
r=model.new_int_var(0,9,'r')
y=model.new_int_var(0,9,'y')

model.add_all_different([s,e,n,d,m,o,r,y])

model.add((1000*s+100*e+10*n+1*d)+(1000*m+100*o+10*r+1*e)==(10000*m+1000*o+100*n+10*e+1*y))

solver=cp_model.CpSolver()
solver.parameters.enumerate_all_solution=True
printer=CryptoPrinter([s,e,n,d,m,o,r,y])
solver.solve(model,printer)
