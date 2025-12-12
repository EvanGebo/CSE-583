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