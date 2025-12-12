import dis
import shutil
from pathlib import Path
import argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--optimized", action="store_true")
    args = parser.parse_args()

    name = "optimized_bytecode" if args.optimized else "bytecode"
    
    root_dir = Path(__file__).parent
    test_dir = root_dir / "tests"
    out_dir = root_dir / name

    shutil.rmtree(out_dir, ignore_errors=True)
    out_dir.mkdir(exist_ok=True)

    for test in test_dir.glob("*.py"):
        with open(test, "r") as f:
            src = f.read()

        src = [line for line in src.splitlines() if not line.strip().startswith("assert")]
        src = "\n".join(src)

        code = compile(src, "<string>", "exec")
        instructions = dis.get_instructions(code)
        bytecode = "".join(f"{i}" for i in dis.get_instructions(code))

        with open(out_dir / f"{test.stem}.bytecode", "w") as f:
            f.write(bytecode)
