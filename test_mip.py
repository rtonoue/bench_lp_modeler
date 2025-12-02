import mip
import time

# read mps file
model = mip.Model(solver_name="CBC")
model.read("data/neos-3025225.mps")
print("Start solving")
t0 = time.time()
solution = model.optimize()
t1 = time.time()
print(f"Time taken: {t1 - t0} seconds")
print(f"Solution: {solution}")
