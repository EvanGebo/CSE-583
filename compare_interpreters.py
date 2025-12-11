import marshal
import dis
import time

prefix = "test_5-"
# prefix = "test_1-"
for rawcodefname in [prefix + "optimized.rawcode", prefix + "unoptimized.rawcode"]:
    with open(rawcodefname, "rb") as f:
        code = marshal.load(f)
        dis.dis(code)
        start = time.perf_counter()
        # for i in range(10000):
        exec(code)
        end = time.perf_counter()
        print(f"Execution time for {rawcodefname}: {end - start:.10f} seconds")

# Execution time for test_5-optimized.rawcode: 0.0001166100 seconds
# Execution time for test_5-unoptimized.rawcode: 0.0001169710 seconds
# Execution time for test_1-optimized.rawcode: 0.0001869130 seconds
# Execution time for test_1-unoptimized.rawcode: 0.0001849800 seconds

# Execution time for test_5-optimized.rawcode: 0.0001070620 seconds
# Execution time for test_5-unoptimized.rawcode: 0.0001205170 seconds
# Execution time for test_1-optimized.rawcode: 0.0001625170 seconds
# Execution time for test_1-unoptimized.rawcode: 0.0001644610 seconds
