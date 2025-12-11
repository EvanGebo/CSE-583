import dis
import _opcode
from _testinternalcapi import TIER2_THRESHOLD


def get_first_executor(func):
    code = func.__code__
    co_code = code.co_code
    for i in range(0, len(co_code), 2):
        try:
            return _opcode.get_executor(code, i)
        except ValueError:
            pass
    return None


def run_with_optimizer(f):
    res = f(TIER2_THRESHOLD)
    ex = get_first_executor(f)
    return res, ex


def testfunc(n):
    x = 0
    for _ in range(n):
        y = str(42)
        if y == '42':
            x += 1
    return x


def f():
    # print(locals())
    x = 1 + 2
    # print(locals())
    z = x
    # print(locals())
    return z


def g():
    x = 1
    z = x + 1
    return z


class CustomInt(int):
    def __add__(self, other):
        print(f"Adding {self} and {other} in CustomInt")
        return CustomInt(super().__add__(other))


if __name__ == "__main__":
    x = CustomInt(10)
    print(x + 20)
    
    dis.dis(f)
    print("\n\n\n\n\n")
    dis.dis(g)
    # res, ex = run_with_optimizer(testfunc)
    # uops = [i[0] for i in ex]
    # print("\n" * 5)
    # print(uops)


# Optimizing testfunc (/home/evangebo/Repositories/cpython/scratch.py:23) at byte offset 92
#    1 ADD_TO_TRACE: _START_EXECUTOR (0, target=46, operand0=0x7c323077e38c, operand1=0)
#    2 ADD_TO_TRACE: _MAKE_WARM (0, target=0, operand0=0, operand1=0)
# 46: JUMP_BACKWARD_JIT(34)
#    3 ADD_TO_TRACE: _CHECK_VALIDITY (0, target=46, operand0=0, operand1=0)
#    4 ADD_TO_TRACE: _SET_IP (0, target=46, operand0=0x7c323077e38c, operand1=0)
#    5 ADD_TO_TRACE: _CHECK_PERIODIC (0, target=46, operand0=0, operand1=0, error_target=0)
# 14: FOR_ITER_RANGE(32)
#    6 ADD_TO_TRACE: _CHECK_VALIDITY (0, target=14, operand0=0, operand1=0)
#    7 ADD_TO_TRACE: _SET_IP (0, target=14, operand0=0x7c323077e34c, operand1=0)
#    8 ADD_TO_TRACE: _ITER_CHECK_RANGE (32, target=14, operand0=0, operand1=0)
#    9 ADD_TO_TRACE: _GUARD_NOT_EXHAUSTED_RANGE (32, target=14, operand0=0, operand1=0)
#   10 ADD_TO_TRACE: _ITER_NEXT_RANGE (32, target=14, operand0=0, operand1=0, error_target=0)
# 16: STORE_FAST(2)
#   11 ADD_TO_TRACE: _CHECK_VALIDITY (0, target=16, operand0=0, operand1=0)
#   12 ADD_TO_TRACE: _SET_IP (0, target=16, operand0=0x7c323077e350, operand1=0)
#   13 ADD_TO_TRACE: _STORE_FAST (2, target=16, operand0=0, operand1=0)
# 17: LOAD_GLOBAL_BUILTIN(3)
#   14 ADD_TO_TRACE: _CHECK_VALIDITY (0, target=17, operand0=0, operand1=0)
#   15 ADD_TO_TRACE: _SET_IP (0, target=17, operand0=0x7c323077e352, operand1=0)
#   16 ADD_TO_TRACE: _GUARD_GLOBALS_VERSION (3, target=17, operand0=0x30, operand1=0)
#   17 ADD_TO_TRACE: _LOAD_GLOBAL_BUILTINS (3, target=17, operand0=0x2b, operand1=0)
#   18 ADD_TO_TRACE: _PUSH_NULL_CONDITIONAL (3, target=17, operand0=0, operand1=0)
# 22: LOAD_SMALL_INT(42)
#   19 ADD_TO_TRACE: _CHECK_VALIDITY (0, target=22, operand0=0, operand1=0)
#   20 ADD_TO_TRACE: _SET_IP (0, target=22, operand0=0x7c323077e35c, operand1=0)
#   21 ADD_TO_TRACE: _LOAD_SMALL_INT (42, target=22, operand0=0, operand1=0)
# 23: CALL_STR_1(1)
#   22 ADD_TO_TRACE: _CHECK_VALIDITY (0, target=23, operand0=0, operand1=0)
#   23 ADD_TO_TRACE: _SET_IP (0, target=23, operand0=0x7c323077e35e, operand1=0)
#   38 ADD_TO_TRACE: _SET_IP (0, target=30, operand0=0x7c323077e36c, operand1=0)
#   39 ADD_TO_TRACE: _GUARD_TOS_UNICODE (88, target=30, operand0=0, operand1=0)
#   40 ADD_TO_TRACE: _GUARD_NOS_UNICODE (88, target=30, operand0=0, operand1=0)
#   24 ADD_TO_TRACE: _GUARD_NOS_NULL (1, target=23, operand0=0, operand1=0)
#   25 ADD_TO_TRACE: _GUARD_CALLABLE_STR_1 (1, target=23, operand0=0, operand1=0)
#   26 ADD_TO_TRACE: _CALL_STR_1 (1, target=23, operand0=0, operand1=0, error_target=0)
#   27 ADD_TO_TRACE: _CHECK_PERIODIC (1, target=23, operand0=0, operand1=0, error_target=0)
# 27: STORE_FAST(3)
#   28 ADD_TO_TRACE: _CHECK_VALIDITY (0, target=27, operand0=0, operand1=0)
#   29 ADD_TO_TRACE: _SET_IP (0, target=27, operand0=0x7c323077e366, operand1=0)
#   30 ADD_TO_TRACE: _STORE_FAST (3, target=27, operand0=0, operand1=0)
# 28: LOAD_FAST_BORROW(3)
#   31 ADD_TO_TRACE: _CHECK_VALIDITY (0, target=28, operand0=0, operand1=0)
#   32 ADD_TO_TRACE: _SET_IP (0, target=28, operand0=0x7c323077e368, operand1=0)
#   33 ADD_TO_TRACE: _LOAD_FAST_BORROW (3, target=28, operand0=0, operand1=0)
# 29: LOAD_CONST_MORTAL(1)
#   34 ADD_TO_TRACE: _CHECK_VALIDITY (0, target=29, operand0=0, operand1=0)
#   35 ADD_TO_TRACE: _SET_IP (0, target=29, operand0=0x7c323077e36a, operand1=0)
#   36 ADD_TO_TRACE: _LOAD_CONST_MORTAL (1, target=29, operand0=0, operand1=0)
# 30: COMPARE_OP_STR(88)
#   37 ADD_TO_TRACE: _CHECK_VALIDITY (0, target=30, operand0=0, operand1=0)
#   38 ADD_TO_TRACE: _SET_IP (0, target=30, operand0=0x7c323077e36c, operand1=0)
#   39 ADD_TO_TRACE: _GUARD_TOS_UNICODE (88, target=30, operand0=0, operand1=0)
#   40 ADD_TO_TRACE: _GUARD_NOS_UNICODE (88, target=30, operand0=0, operand1=0)
#   41 ADD_TO_TRACE: _COMPARE_OP_STR (88, target=30, operand0=0, operand1=0)
# 32: POP_JUMP_IF_TRUE(3)
#   42 ADD_TO_TRACE: _CHECK_VALIDITY (0, target=32, operand0=0, operand1=0)
#   43 ADD_TO_TRACE: _SET_IP (0, target=32, operand0=0x7c323077e370, operand1=0x100)
# 32: POP_JUMP_IF_TRUE(3): counter=ffff, bitcount=16, likely=1, confidence=1000, uopcode=_GUARD_IS_TRUE_POP
# Jump likely (ffff = 16 bits), continue at byte offset 74
#   44 ADD_TO_TRACE: _GUARD_IS_TRUE_POP (0, target=34, operand0=0, operand1=0x79ed5e3739003000)
# 37: LOAD_FAST_BORROW(1)
#   45 ADD_TO_TRACE: _CHECK_VALIDITY (0, target=37, operand0=0, operand1=0x7ffe0ab85dd0)
#   46 ADD_TO_TRACE: _SET_IP (0, target=37, operand0=0x7c323077e37a, operand1=0x7c32307a2500)
#   47 ADD_TO_TRACE: _LOAD_FAST_BORROW (1, target=37, operand0=0, operand1=0x7ffe0ab85dc0)
# 38: LOAD_SMALL_INT(1)
#   48 ADD_TO_TRACE: _CHECK_VALIDITY (0, target=38, operand0=0, operand1=0x79ed5e3739003000)
#   49 ADD_TO_TRACE: _SET_IP (0, target=38, operand0=0x7c323077e37c, operand1=0)
#   50 ADD_TO_TRACE: _LOAD_SMALL_INT (1, target=38, operand0=0, operand1=0x61c3a50ba594)
# 39: BINARY_OP_ADD_INT(13)
#   51 ADD_TO_TRACE: _CHECK_VALIDITY (0, target=39, operand0=0, operand1=0x7c32307a24e0)
#   52 ADD_TO_TRACE: _SET_IP (0, target=39, operand0=0x7c323077e37e, operand1=0)
#   53 ADD_TO_TRACE: _GUARD_TOS_INT (13, target=39, operand0=0, operand1=0x7ffe0ab85e50)
#   54 ADD_TO_TRACE: _GUARD_NOS_INT (13, target=39, operand0=0, operand1=0)
#   55 ADD_TO_TRACE: _BINARY_OP_ADD_INT (13, target=39, operand0=0, operand1=0, error_target=0)
# 45: STORE_FAST(1)
#   56 ADD_TO_TRACE: _CHECK_VALIDITY (0, target=45, operand0=0, operand1=0)
#   57 ADD_TO_TRACE: _SET_IP (0, target=45, operand0=0x7c323077e38a, operand1=0)
#   58 ADD_TO_TRACE: _STORE_FAST (1, target=45, operand0=0, operand1=0)
#   59 ADD_TO_TRACE: _JUMP_TO_TOP (0, target=0, operand0=0, operand1=0)
# Created a proto-trace for testfunc (/home/evangebo/Repositories/cpython/scratch.py:23) at byte offset 92 -- length 59
#    0 abs: _START_EXECUTOR (0, target=46, operand0=0x7c323077e38c, operand1=0)  stack_level 1
#    1 abs: _MAKE_WARM (0, target=0, operand0=0, operand1=0)  stack_level 1
#    2 abs: _CHECK_VALIDITY (0, target=46, operand0=0, operand1=0)  stack_level 1
#    3 abs: _SET_IP (0, target=46, operand0=0x7c323077e38c, operand1=0)  stack_level 1
#    4 abs: _CHECK_PERIODIC (0, target=46, operand0=0, operand1=0, error_target=0)  stack_level 1
#    5 abs: _CHECK_VALIDITY (0, target=14, operand0=0, operand1=0)  stack_level 1
#    6 abs: _SET_IP (0, target=14, operand0=0x7c323077e34c, operand1=0)  stack_level 1
#    7 abs: _ITER_CHECK_RANGE (32, target=14, operand0=0, operand1=0)  stack_level 1
#    8 abs: _GUARD_NOT_EXHAUSTED_RANGE (32, target=14, operand0=0, operand1=0)  stack_level 1
#    9 abs: _ITER_NEXT_RANGE (32, target=14, operand0=0, operand1=0, error_target=0)  stack_level 2
#   10 abs: _CHECK_VALIDITY (0, target=16, operand0=0, operand1=0)  stack_level 2
#   11 abs: _SET_IP (0, target=16, operand0=0x7c323077e350, operand1=0)  stack_level 2
#   12 abs: _STORE_FAST (2, target=16, operand0=0, operand1=0)  stack_level 1
#   13 abs: _CHECK_VALIDITY (0, target=17, operand0=0, operand1=0)  stack_level 1
#   14 abs: _SET_IP (0, target=17, operand0=0x7c323077e352, operand1=0)  stack_level 1
#   15 abs: _CHECK_FUNCTION (3, target=17, operand0=0x2d2, operand1=0)  stack_level 1
#   16 abs: _LOAD_CONST_INLINE_BORROW (3, target=17, operand0=0x61c3a5424380, operand1=0x4b)  stack_level 2
#   17 abs: _PUSH_NULL_CONDITIONAL (3, target=17, operand0=0, operand1=0)  stack_level 3
#   18 abs: _CHECK_VALIDITY (0, target=22, operand0=0, operand1=0)  stack_level 3
#   19 abs: _SET_IP (0, target=22, operand0=0x7c323077e35c, operand1=0)  stack_level 3
#   20 abs: _LOAD_SMALL_INT (42, target=22, operand0=0, operand1=0)  stack_level 4
#   21 abs: _CHECK_VALIDITY (0, target=23, operand0=0, operand1=0)  stack_level 4
#   22 abs: _SET_IP (0, target=23, operand0=0x7c323077e35e, operand1=0)  stack_level 4
#   23 abs: _GUARD_NOS_NULL (1, target=23, operand0=0, operand1=0)  stack_level 4
#   24 abs: _GUARD_CALLABLE_STR_1 (1, target=23, operand0=0, operand1=0)  stack_level 4
#   25 abs: _CALL_STR_1 (1, target=23, operand0=0, operand1=0, error_target=0)  stack_level 2
#   26 abs: _CHECK_PERIODIC (1, target=23, operand0=0, operand1=0, error_target=0)  stack_level 2
#   27 abs: _CHECK_VALIDITY (0, target=27, operand0=0, operand1=0)  stack_level 2
#   28 abs: _SET_IP (0, target=27, operand0=0x7c323077e366, operand1=0)  stack_level 2
#   29 abs: _STORE_FAST (3, target=27, operand0=0, operand1=0)  stack_level 1
#   30 abs: _CHECK_VALIDITY (0, target=28, operand0=0, operand1=0)  stack_level 1
#   31 abs: _SET_IP (0, target=28, operand0=0x7c323077e368, operand1=0)  stack_level 1
#   32 abs: _LOAD_FAST_BORROW (3, target=28, operand0=0, operand1=0)  stack_level 2
#   33 abs: _CHECK_VALIDITY (0, target=29, operand0=0, operand1=0)  stack_level 2
#   34 abs: _SET_IP (0, target=29, operand0=0x7c323077e36a, operand1=0)  stack_level 2
#   35 abs: _LOAD_CONST_MORTAL (1, target=29, operand0=0, operand1=0)  stack_level 3
#   36 abs: _CHECK_VALIDITY (0, target=30, operand0=0, operand1=0)  stack_level 3
#   37 abs: _SET_IP (0, target=30, operand0=0x7c323077e36c, operand1=0)  stack_level 3
#   38 abs: _GUARD_TOS_UNICODE (88, target=30, operand0=0, operand1=0)  stack_level 3
#   39 abs: _GUARD_NOS_UNICODE (88, target=30, operand0=0, operand1=0)  stack_level 3
#   40 abs: _COMPARE_OP_STR (88, target=30, operand0=0, operand1=0)  stack_level 2
#   41 abs: _CHECK_VALIDITY (0, target=32, operand0=0, operand1=0)  stack_level 2
#   42 abs: _SET_IP (0, target=32, operand0=0x7c323077e370, operand1=0x100)  stack_level 2
#   43 abs: _GUARD_IS_TRUE_POP (0, target=34, operand0=0, operand1=0x79ed5e3739003000)  stack_level 1
#   44 abs: _CHECK_VALIDITY (0, target=37, operand0=0, operand1=0x7ffe0ab85dd0)  stack_level 1
#   45 abs: _SET_IP (0, target=37, operand0=0x7c323077e37a, operand1=0x7c32307a2500)  stack_level 1
#   46 abs: _LOAD_FAST_BORROW (1, target=37, operand0=0, operand1=0x7ffe0ab85dc0)  stack_level 2
#   47 abs: _CHECK_VALIDITY (0, target=38, operand0=0, operand1=0x79ed5e3739003000)  stack_level 2
#   48 abs: _SET_IP (0, target=38, operand0=0x7c323077e37c, operand1=0)  stack_level 2
#   49 abs: _LOAD_SMALL_INT (1, target=38, operand0=0, operand1=0x61c3a50ba594)  stack_level 3
#   50 abs: _CHECK_VALIDITY (0, target=39, operand0=0, operand1=0x7c32307a24e0)  stack_level 3
#   51 abs: _SET_IP (0, target=39, operand0=0x7c323077e37e, operand1=0)  stack_level 3
#   52 abs: _GUARD_TOS_INT (13, target=39, operand0=0, operand1=0x7ffe0ab85e50)  stack_level 3
#   53 abs: _GUARD_NOS_INT (13, target=39, operand0=0, operand1=0)  stack_level 3
#   54 abs: _BINARY_OP_ADD_INT (13, target=39, operand0=0, operand1=0, error_target=0)  stack_level 2
#   55 abs: _CHECK_VALIDITY (0, target=45, operand0=0, operand1=0)  stack_level 2
#   56 abs: _SET_IP (0, target=45, operand0=0x7c323077e38a, operand1=0)  stack_level 2
#   57 abs: _STORE_FAST (1, target=45, operand0=0, operand1=0)  stack_level 1
#   58 abs: _JUMP_TO_TOP (0, target=0, operand0=0, operand1=0)  stack_level 1
# Optimized trace (length 49):
#    0 OPTIMIZED: _START_EXECUTOR (0, target=46, operand0=0x61c3b1d35490, operand1=0)
#    1 OPTIMIZED: _MAKE_WARM (0, target=0, operand0=0, operand1=0)
#    2 OPTIMIZED: _SET_IP (0, target=46, operand0=0x7c323077e38c, operand1=0)
#    3 OPTIMIZED: _CHECK_PERIODIC (0, jump_target=0, operand0=0, operand1=0, error_target=35)
#    4 OPTIMIZED: _CHECK_VALIDITY (0, jump_target=36, operand0=0, operand1=0)
#    5 OPTIMIZED: _ITER_CHECK_RANGE (32, jump_target=37, operand0=0, operand1=0)
#    6 OPTIMIZED: _GUARD_NOT_EXHAUSTED_RANGE (32, jump_target=38, operand0=0, operand1=0)
#    7 OPTIMIZED: _ITER_NEXT_RANGE (32, jump_target=0, operand0=0, operand1=0, error_target=39)
#    8 OPTIMIZED: _SET_IP (0, target=16, operand0=0x7c323077e350, operand1=0)
#    9 OPTIMIZED: _STORE_FAST_2 (2, target=16, operand0=0, operand1=0)
#   10 OPTIMIZED: _CHECK_VALIDITY (0, jump_target=40, operand0=0, operand1=0)
#   11 OPTIMIZED: _CHECK_FUNCTION (3, jump_target=40, operand0=0x2d2, operand1=0)
#   12 OPTIMIZED: _LOAD_CONST_INLINE_BORROW (3, target=17, operand0=0x61c3a5424380, operand1=0x4b)
#   13 OPTIMIZED: _PUSH_NULL (0, target=17, operand0=0, operand1=0)
#   14 OPTIMIZED: _LOAD_SMALL_INT (42, target=22, operand0=0, operand1=0)
#   15 OPTIMIZED: _SET_IP (0, target=23, operand0=0x7c323077e35e, operand1=0)
#   16 OPTIMIZED: _CALL_STR_1 (1, jump_target=0, operand0=0, operand1=0, error_target=41)
#   17 OPTIMIZED: _CHECK_PERIODIC (1, jump_target=0, operand0=0, operand1=0, error_target=42)
#   18 OPTIMIZED: _CHECK_VALIDITY (0, jump_target=43, operand0=0, operand1=0)
#   19 OPTIMIZED: _SET_IP (0, target=27, operand0=0x7c323077e366, operand1=0)
#   20 OPTIMIZED: _STORE_FAST_3 (3, target=27, operand0=0, operand1=0)
#   21 OPTIMIZED: _CHECK_VALIDITY (0, jump_target=44, operand0=0, operand1=0)
#   22 OPTIMIZED: _LOAD_FAST_BORROW_3 (3, target=28, operand0=0, operand1=0)
#   23 OPTIMIZED: _LOAD_CONST_INLINE (0, target=29, operand0=0x7c32306468e0, operand1=0)
#   24 OPTIMIZED: _COMPARE_OP_STR (88, target=30, operand0=0, operand1=0)
#   25 OPTIMIZED: _GUARD_IS_TRUE_POP (0, jump_target=45, operand0=0, operand1=0x79ed5e3739003000)
#   26 OPTIMIZED: _LOAD_FAST_BORROW_1 (1, target=37, operand0=0, operand1=0x7ffe0ab85dc0)
#   27 OPTIMIZED: _LOAD_SMALL_INT_1 (1, target=38, operand0=0, operand1=0x61c3a50ba594)
#   28 OPTIMIZED: _SET_IP (0, target=39, operand0=0x7c323077e37e, operand1=0)
#   29 OPTIMIZED: _GUARD_NOS_INT (13, jump_target=46, operand0=0, operand1=0)
#   30 OPTIMIZED: _BINARY_OP_ADD_INT (13, jump_target=0, operand0=0, operand1=0, error_target=47)
#   31 OPTIMIZED: _CHECK_VALIDITY (0, jump_target=48, operand0=0, operand1=0)
#   32 OPTIMIZED: _SET_IP (0, target=45, operand0=0x7c323077e38a, operand1=0)
#   33 OPTIMIZED: _STORE_FAST_1 (1, target=45, operand0=0, operand1=0)
#   34 OPTIMIZED: _JUMP_TO_TOP (0, jump_target=1, operand0=0, operand1=0)
#   35 OPTIMIZED: _ERROR_POP_N (0, target=0, operand0=0x2e, operand1=0)
#   36 OPTIMIZED: _DEOPT (0, target=14, operand0=0, operand1=0)
#   37 OPTIMIZED: _EXIT_TRACE (0, target=14, operand0=0x61c3b1d35510, operand1=0)
#   38 OPTIMIZED: _EXIT_TRACE (0, target=49, operand0=0x61c3b1d35520, operand1=0)
#   39 OPTIMIZED: _ERROR_POP_N (0, target=0, operand0=0xe, operand1=0)
#   40 OPTIMIZED: _DEOPT (0, target=17, operand0=0, operand1=0)
#   41 OPTIMIZED: _ERROR_POP_N (0, target=0, operand0=0x17, operand1=0)
#   42 OPTIMIZED: _ERROR_POP_N (0, target=0, operand0=0x17, operand1=0x100)
#   43 OPTIMIZED: _DEOPT (0, target=27, operand0=0, operand1=0x79ed5e3739003000)
#   44 OPTIMIZED: _DEOPT (0, target=28, operand0=0, operand1=0x7ffe0ab85dd0)
#   45 OPTIMIZED: _EXIT_TRACE (0, target=34, operand0=0x61c3b1d35530, operand1=0x7c32307a2500)
#   46 OPTIMIZED: _EXIT_TRACE (0, target=39, operand0=0x61c3b1d35540, operand1=0x7ffe0ab85dc0)
#   47 OPTIMIZED: _ERROR_POP_N (0, target=0, operand0=0x27, operand1=0x79ed5e3739003000)
#   48 OPTIMIZED: _DEOPT (0, target=45, operand0=0, operand1=0)
#     locals=[<int at 0x7c3230641680>, <int at 0x7c3230641640>, <int at 0x7c3230641600>, <str at 0x7c32304d2110>]
#     stack=[<range_iterator at 0x7c32305a7a80>]
#    0 uop: _START_EXECUTOR (0, target=46, operand0=0x61c3b1d35490, operand1=0)
#     locals=[<int at 0x7c3230641680>, <int at 0x7c3230641640>, <int at 0x7c3230641600>, <str at 0x7c32304d2110>]
#     stack=[<range_iterator at 0x7c32305a7a80>]
#    1 uop: _MAKE_WARM (0, target=0, operand0=0, operand1=0)
#     locals=[<int at 0x7c3230641680>, <int at 0x7c3230641640>, <int at 0x7c3230641600>, <str at 0x7c32304d2110>]
#     stack=[<range_iterator at 0x7c32305a7a80>]
#    2 uop: _SET_IP (0, target=46, operand0=0x7c323077e38c, operand1=0)
#     locals=[<int at 0x7c3230641680>, <int at 0x7c3230641640>, <int at 0x7c3230641600>, <str at 0x7c32304d2110>]
#     stack=[<range_iterator at 0x7c32305a7a80>]
#    3 uop: _CHECK_PERIODIC (0, jump_target=0, operand0=0, operand1=0, error_target=35)
#     locals=[<int at 0x7c3230641680>, <int at 0x7c3230641640>, <int at 0x7c3230641600>, <str at 0x7c32304d2110>]
#     stack=[<range_iterator at 0x7c32305a7a80>]
#    4 uop: _CHECK_VALIDITY (0, jump_target=36, operand0=0, operand1=0)
#     locals=[<int at 0x7c3230641680>, <int at 0x7c3230641640>, <int at 0x7c3230641600>, <str at 0x7c32304d2110>]
#     stack=[<range_iterator at 0x7c32305a7a80>]
#    5 uop: _ITER_CHECK_RANGE (32, jump_target=37, operand0=0, operand1=0)
#     locals=[<int at 0x7c3230641680>, <int at 0x7c3230641640>, <int at 0x7c3230641600>, <str at 0x7c32304d2110>]
#     stack=[<range_iterator at 0x7c32305a7a80>]
#    6 uop: _GUARD_NOT_EXHAUSTED_RANGE (32, jump_target=38, operand0=0, operand1=0)
#     locals=[<int at 0x7c3230641680>, <int at 0x7c3230641640>, <int at 0x7c3230641600>, <str at 0x7c32304d2110>]
#     stack=[<range_iterator at 0x7c32305a7a80>]
#   38 uop: _EXIT_TRACE (0, target=49, operand0=0x61c3b1d35520, operand1=0)
# SIDE EXIT: [UOp _EXIT_TRACE (0, target=49, operand0=0x61c3b1d35520, operand1=0), exit 1, temp 65532, target 49 -> POP_ITER]

# ['_START_EXECUTOR', '_MAKE_WARM', '_SET_IP', '_CHECK_PERIODIC', '_CHECK_VALIDITY', '_ITER_CHECK_RANGE', '_GUARD_NOT_EXHAUSTED_RANGE', '_ITER_NEXT_RANGE', '_SET_IP', '_STORE_FAST_2', '_CHECK_VALIDITY', '_CHECK_FUNCTION', '_LOAD_CONST_INLINE_BORROW', '_PUSH_NULL', '_LOAD_SMALL_INT', '_SET_IP', '_CALL_STR_1', '_CHECK_PERIODIC', '_CHECK_VALIDITY', '_SET_IP', '_STORE_FAST_3', '_CHECK_VALIDITY', '_LOAD_FAST_BORROW_3', '_LOAD_CONST_INLINE', '_COMPARE_OP_STR', '_GUARD_IS_TRUE_POP', '_LOAD_FAST_BORROW_1', '_LOAD_SMALL_INT_1', '_SET_IP', '_GUARD_NOS_INT', '_BINARY_OP_ADD_INT', '_CHECK_VALIDITY', '_SET_IP', '_STORE_FAST_1', '_JUMP_TO_TOP', '_ERROR_POP_N', '_DEOPT', '_EXIT_TRACE', '_EXIT_TRACE', '_ERROR_POP_N', '_DEOPT', '_ERROR_POP_N', '_ERROR_POP_N', '_DEOPT', '_DEOPT', '_EXIT_TRACE', '_EXIT_TRACE', '_ERROR_POP_N', '_DEOPT']