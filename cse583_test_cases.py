import dis
import timeit
from time import time
import marshal

# Correctness test cases

def test_1():
    x = 1
    return x + 2

def test_2():
    x = 1
    y = x + 2
    x = 3
    return y

def test_3():
    x = 1
    x = 3
    y = x + 2
    return y
    
def test_4():       
    y = 1 + 2
    return y

def test_5():
    """No change test case"""        
    return 1 + 2

def test_6():
    """Single value propogation?"""
    x = 1
    y = x
    return y

def test_7():
    """Don't propagate non-integer"""
    x = 1
    x = "str"
    y = x
    return y

def test_8():
    """Try with conditional branches, it should be a diff BB, but just to check"""
    if True:
        x = 1
    else:
        x = 2
    y = x + 1
    return y

def test_9():
    """Try with a loop, it should be a diff BB, but just to check"""
    x = 1
    for _ in range(1):
        x = 5
    return x

def test_10():
    """Identify direction modifications to locals"""
    x = 1
    exec("x = 5")
    y = x + 1
    return y

def run_tests_with_timer():
    # for func in [test_1, test_2, test_3, test_4, test_5]:
    #     print(func.__name__)
    #     dis.dis(func)
    #     print("\n\n\n")
    #     bytes = marshal.dumps(eggs)

    for func in [test_1, test_2, test_3, test_4, test_5]:
        start_time = time()
        for i in range(10000):
            func()
        total_time = time()-start_time
        print(f"{func.__name__} -> {total_time}")

if __name__ == "__main__":

    # is_optimized = False
    # fname = "optimized.rawcode" if is_optimized else "unoptimized.rawcode"
    
    # for test_name in ["test_1.py", "test_5.py"]:
    #     with open(test_name, 'r') as f:
    #         code = compile(f.read(), test_name, 'exec')
    #         bytecode_as_bytes = marshal.dumps(code)
    #         with open(f"{test_name.replace('.py', '')}-{fname}", "wb") as f:
    #             f.write(bytecode_as_bytes)

    for func in [test_1, test_2, test_3, test_4, test_5]:
        print(f"{func.__name__} -> {timeit.timeit(func, number=10000)}")
