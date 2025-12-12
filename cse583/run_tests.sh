cd cse583
uv run --python 3.14.0 run_compile.py
../python run_compile.py --optimized

echo "Running tests..."
../python run_tests.py

echo "Comparing bytecode..."
uv run --python 3.14.0 run_comparison.py
cd ../