import pulp
import time

solver = pulp.getSolver("HiGHS")
vars, problem = pulp.LpProblem("test").fromMPS("data/neos-3025225.mps")
print("Start solving")
t0 = time.time()
# solution = problem.solve(pulp.PULP_CBC_CMD(timeLimit=10))
solution = problem.solve(solver)
t1 = time.time()
print(f"Time taken: {t1 - t0} seconds")
print(f"Solution: {solution}")
