import dis
import os
from pathlib import Path

import matplotlib.pyplot as plt
import scipy as sp
import numpy as np
import pyperf


plt.style.use("ggplot")


def get_bytecode(src: str) -> str:
    code = compile(src, "<string>", "exec")
    bytecode = "".join(f"{i}" for i in dis.get_instructions(code))
    return bytecode


def run_tests(runner: pyperf.Runner, tests: list[Path], optimized: bool) -> None:
    for test in tests:
        name = Path(test).stem
        opt = "opt" if optimized else "nopt"
        
        with open(test, "r") as f:
            src = f.read()
        code = compile(src, "<string>", "exec")
        
        runner.timeit(f"{name}-{opt}-compile", stmt=r"compile(src, '<string>', 'exec')", globals={"src": src})
        runner.timeit(f"{name}-{opt}-exec", stmt=r"exec(code, {})", globals={"code": code})


def plot_histogram(ax: plt.Axes, bench) -> None:
    data = np.array(bench.get_values())
    bench_min, bench_max = data.min(), data.max()
    bench_mean, bench_std = bench.mean(), bench.stdev()
    
    x = np.linspace(bench_min, bench_max, 100)
    ax.set_xlim(bench_min, bench_max)
    ax.plot(x, sp.stats.norm.pdf(x, bench_mean, bench_std))
    ax.scatter(data, sp.stats.norm.pdf(data, bench_mean, bench_std), zorder=10)
    ax.hist(data, bins=30, alpha=0.5, density=True)


def analyze_test(name: str) -> None:
    suite = pyperf.BenchmarkSuite.load(str(Path(__file__).parent / "output.json"))

    fig, axes = plt.subplots(2, 1, figsize=(10, 10))

    compile_bench = suite.get_benchmark("compile")
    exec_bench = suite.get_benchmark("exec")

    axes[0].set_title("Compile Times")
    plot_histogram(axes[0], compile_bench)
    axes[1].set_title("Execution Times")
    plot_histogram(axes[1], exec_bench)

    plt.show()


if __name__ == "__main__":
    # Run tests from the command line with the following command, where you replace `python` with the given
    # Python executable.
    # 
    #   uv run python test_runner.py --output log.json --no-locale --rigorous
    
    test_dir = Path(__file__).parent / "tests"
    tests = list(test_dir.glob("test_*.py"))

    run_tests(pyperf.Runner(), tests, optimized=False)
