from pathlib import Path


if __name__ == "__main__":
    root = Path(__file__).parent
    bytecode_dir = root / "bytecode"
    optimized_bytecode_dir = root / "optimized_bytecode"

    files = sorted(bytecode_dir.glob("*.bytecode"))
    for f in files:
        optimized_f = optimized_bytecode_dir / f.name

        with open(f, "r") as original_file:
            original_bytecode = original_file.read()

        with open(optimized_f, "r") as optimized_file:
            optimized_bytecode = optimized_file.read()

        nopt = "nopt" in f.name
        correct = original_bytecode == optimized_bytecode if nopt else original_bytecode != optimized_bytecode
        flag = " " if correct else "!"

        if original_bytecode == optimized_bytecode:
            print(f"{flag} {f.name:.<40} identical bytecode")
        else:
            print(f"{flag} {f.name:.<40} different bytecode")
