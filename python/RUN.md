# Gilded Rose Kata - Python

## Setup

```bash
# Install dependencies
uv sync
```

## Instructions

### Step 1: Run the initial tests (they must pass)

```bash
uv run pytest tests/test_gilded_rose.py -v
```

### Step 2: Write tests for Conjured items

"Conjured" items degrade in quality twice as fast as normal items.
See INSTRUCTIONS.md

Add tests to `tests/test_gilded_rose.py` that verify correct behavior.

### Step 3: Implement Conjured items

Update `gilded_rose.py` to make your tests pass.

### Step 4: Verify your solution

Generate the output for your implementation and compare it to the baseline:

```bash
# Generate your solution output
uv run python texttest_fixture.py 30 > my_output.txt

# Compare to baseline
diff my_output.txt tests/approved_files/solution_output.txt
```

If your implementation is correct, the diff will show changes only for "Conjured Mana Cake" items.

## Alternative: Using venv

```bash
# Create virtual environment
python -m venv .venv

# Activate it
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest tests/test_gilded_rose.py -v
```
