import random
import string
from pathlib import Path


def random_literal(dtype: str, literal: bool = False) -> str:
    dtype = dtype.lower().strip()
    if dtype == "int":
        return f"{random.randint(1, 1000):.0f}"
    elif dtype == "float":
        return f"{random.random():.3f}"
    elif dtype == "str":
        s = "".join(random.choices(string.ascii_lowercase, k=12))
        return f'"{s}"' if literal else s
    elif dtype == "bool":
        return random.choice(["True", "False"])
    elif dtype == "complex":
        return f"{random.random():.3f} + {random.random():.3f}j"
    elif dtype == "none":
        return "None"
    elif dtype == "ellipsis":
        return "..."
    else:
        raise ValueError(f"Unsupported dtype: {dtype}")


def write_test(output_path: Path, n_vars: int, n_ops: int, dtype: str, ops: tuple[str, ...] = ("+", )) -> None:
    src = []
    variables = [random_literal("str") for _ in range(n_vars)]

    for variable in variables:
        src.append(f"{variable} = {random_literal(dtype, literal=True)}")

    for _ in range(n_ops):
        var1, var2 = random.sample(variables, 2)
        result_var = random.choice(variables)
        op = random.choice(ops)
        src.append(f"{result_var} = {var1} {op} {var2}")
    
    with open(output_path, "w") as f:
        f.write("\n".join(src))


if __name__ == "__main__":
    root = Path(__file__).parent / "tests"

    random.seed(583)
    write_test(root / "benchmark-large-int.py", n_vars=100, n_ops=1000, dtype="int", ops=("+", "-", "*"))
    write_test(root / "benchmark-large-float.py", n_vars=100, n_ops=1000, dtype="float", ops=("+", "-", "*"))
    write_test(root / "benchmark-large-complex.py", n_vars=100, n_ops=1000, dtype="complex", ops=("+", "-", "*"))
    write_test(root / "benchmark-large-str.py", n_vars=100, n_ops=1000, dtype="str", ops=("+", ))
    write_test(root / "benchmark-large-bool.py", n_vars=100, n_ops=1000, dtype="bool", ops=("&", "|", "^"))
