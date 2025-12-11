from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pyperf
import scipy as sp

plt.style.use("ggplot")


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


def violin_plots(ax: plt.Axes, new_suite: pyperf.BenchmarkSuite, old_suite: pyperf.BenchmarkSuite, test: str) -> None:
    new_bench = new_suite.get_benchmark(test)
    old_bench = old_suite.get_benchmark(test)
    
    new_data = np.array(new_bench.get_values())
    old_data = np.array(old_bench.get_values())
    
    ax.violinplot([old_data, new_data], positions=[1, 2], showmeans=True)
    ax.set_xticks([1, 2], labels=["Old", "New"])
    ax.set_ylabel("Time (s)")
    ax.set_title(f"Benchmark: {test}")


if __name__ == "__main__":
    root = Path(__file__).parent
    new_suite = pyperf.BenchmarkSuite.load(str(root / "log2.json"))
    old_suite = pyperf.BenchmarkSuite.load(str(root / "log.json"))

    fig, ax = plt.subplots(figsize=(8, 6))
    violin_plots(ax, new_suite, old_suite, "test_large-int-nopt-compile")
    plt.show()
