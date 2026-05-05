from ortools.sat.python import cp_model

model = cp_model.CpModel()

Laptop = model.new_int_var(10, 120, 'Laptop')
Phones = model.new_int_var(10, 120, 'Phones')
Tablets = model.new_int_var(10, 120, 'Tablets')

model.add(2 * Laptop + 1 * Phones + 1 * Tablets <= 100) # Microchips
model.add(1 * Laptop + 1 * Phones + 1 * Tablets <= 80)  # Screens
model.add(1 * Laptop + 1 * Phones + 2 * Tablets <= 120) # Batteries


model.maximize(500 * Laptop + 300 * Phones + 400 * Tablets)

solver = cp_model.CpSolver()
status = solver.solve(model)

if status == cp_model.OPTIMAL:
    print(f"Max Profit: ${solver.objective_value}")
    print(f"Laptops: {solver.value(Laptop)}, Phones: {solver.value(Phones)}, Tablets: {solver.value(Tablets)}")