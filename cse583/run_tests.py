from pathlib import Path

if __name__ == "__main__":
    root_dir = Path(__file__).parent
    test_dir = root_dir / "tests"

    for test in test_dir.glob("test-*.py"):
        print(f"Running test {test.name}...")
        
        with open(test, "r") as f:
            src = f.read()

        code = compile(src, "<string>", "exec")
        try:
            exec(code, {})
        except Exception as e:
            print(f"Error executing {test}: {e}")
