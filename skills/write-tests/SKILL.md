---
name: write-tests
description: Use when the user asks you to write, add or fix tests, or to check that code works with tests. Covers this project's pytest rules and file layout.
---

# Writing tests

## Rules
- Use **pytest**. Plain `assert` statements, no `unittest` classes.
- Put tests in a `tests/` folder at the project root. Name files `test_<module>.py` and functions `test_<what_it_checks>`.
- One behavior per test function. The name should read like a sentence: `test_average_of_empty_list_raises`.
- Import the code under test directly, for example `from playground.stats import average`. Create an empty `tests/__init__.py` if imports fail.
- No network calls, no real API keys, no writing outside a temporary folder (use pytest's `tmp_path` fixture).

## Which cases to cover
For every function you test, cover at least:
1. **A normal case** with typical input.
2. **An edge case**: empty input, a single item, zero, negative numbers, duplicates.
3. **An error case**: invalid input should raise a clear exception. Use `pytest.raises`.

If you are fixing a bug, first write a test that fails because of the bug, then fix the code, then show the test passing.

## Steps
1. Read the code you are testing with `read_file`.
2. Start from the template in `skills/write-tests/test_template.py` (read it with `read_file`).
3. Write the test file with `write_file`.
4. Run `python -m pytest -q` with `run_bash` and report the result. If tests fail, say whether the test or the code is wrong before changing anything.
