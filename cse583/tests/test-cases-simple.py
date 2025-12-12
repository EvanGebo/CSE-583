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

test_1()
test_2()
test_3()
test_4()
test_5()
test_6()
test_7()
test_8()
test_9()
test_10()
