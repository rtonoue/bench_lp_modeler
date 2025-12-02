import mip
import time

# read mps file
model = mip.Model(solver_name="HiGHS")
model.read("data/fhnw-binschedule1.mps")
print("Start solving")
t0 = time.time()
solution = model.optimize(max_seconds=10)
t1 = time.time()
print(f"Time taken: {t1 - t0} seconds")
print(f"Solution: {solution}")
