import dis
import shutil
from pathlib import Path

if __name__ == "__main__":
    root_dir = Path(__file__).parent
    test_dir = root_dir / "tests"
    out_dir = root_dir / "bytecode"

    shutil.rmtree(out_dir, ignore_errors=True)
    out_dir.mkdir(exist_ok=True)

    for test in test_dir.glob("test_*.py"):
        with open(test, "r") as f:
            src = f.read()

        code = compile(src, "<string>", "exec")
        bytecode = "".join(f"{i}" for i in dis.get_instructions(code))

        with open(out_dir / f"{test.stem}_bytecode.txt", "w") as f:
            f.write(bytecode)
