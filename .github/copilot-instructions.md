# AI Coding guidelines — minimal Python practice project

Purpose: help an AI contributor get productive quickly in this small repository.

Quick facts
- Python: 3.9 (see `Pipfile`)
- Environment: Pipenv is the intended flow; `requirements.txt` is also present for pip-based installs
- Key files: `Pipfile`, `requirements.txt`, `jupyter_first_example.ipynb` (notebook)

Quick start (pick one)
```zsh
# With Pipenv (preferred when available)
pipenv install
pipenv shell

# Or with pip using the requirements file
python -m pip install -r requirements.txt

# Open the notebook
jupyter notebook jupyter_first_example.ipynb
``` 

Repository shape and conventions (what I found)
- This repo is intentionally small and exploratory. Source code is in `src/` directory (separate from `venv/`). Each `.py` file is a self-contained algorithm solution (LeetCode-style).
- Patterns to follow when adding solutions: wrap algorithm logic in a `Solution` class, prefer small helper functions, and include short docstrings using `@param` / `@return` style comments. Keep file names descriptive (e.g., `longest_palindromic_substring.py`).

Developer workflows and examples
- Install & enter environment: `pipenv install` + `pipenv shell` (or pip install from `requirements.txt`).
- Run a script: `python3 src/<name>.py` (e.g., `python3 src/count_pairs_sum.py`).
- Notebook workflow: use `%pip install package` inside cells to modify the kernel environment; kernel is provided by `ipykernel`.

Dependencies & integration points
- HTTP: `requests` is the primary external dependency (used historically in example `main.py`).
- Notebook: `ipykernel` is declared for dev; `pandas` may be installed ad-hoc in the notebook.

What to look for when editing or adding code
- Keep additions small and self-contained. Example file names: `longest_palindromic_substring.py`, `fibonacci_recursion.py`, `count_pairs_sum.py` — follow those naming patterns.
- If you add executable scripts, include a short example usage at the bottom (guarded by `if __name__ == '__main__':`) since there are no test harnesses in the repo.

Missing/assumed items
- Tests: none were found. Don't assume a testing framework; if you add tests, include instructions to run them.
- `.github/copilot-instructions.md`: refer here for quick start and patterns.

If something's unclear, point me to the file you want the agent to edit and I'll adapt these notes into task-specific guidance.
# AI Coding Guidelines for Python Algorithm Practice Project

## Project Overview
This is a Python learning project focused on algorithmic problem-solving. Code is organized in `venv/src/` with individual solution files for common coding problems (LeetCode-style).

## Architecture & Structure
- **Entry Point**: `venv/src/main.py` - Simple HTTP request demo using requests library
- **Algorithm Solutions**: Individual `.py` files in `venv/src/` (e.g., `longest_palindromic_substring.py`, `fibonacci_recursion.py`)
- **Jupyter Exploration**: `jupyter_first_example.ipynb` for interactive experimentation with pandas/dataframes
- **No Complex Architecture**: Flat structure with standalone scripts

## Development Workflow
- **Environment Setup**: Use Pipenv - run `pipenv install` to install dependencies from `Pipfile`
- **Activate Environment**: `pipenv shell` to enter virtual environment
- **Run Scripts**: `python venv/src/filename.py` (e.g., `python venv/src/main.py`)
- **Jupyter**: Kernel uses ipykernel; run notebook cells directly for pandas operations

## Coding Conventions
- **Solution Class Pattern**: Wrap algorithms in a `Solution` class with methods like `longestPalindromeCenter()`
- **Documentation**: Use docstrings with `@param` and `@return` annotations (e.g., in `fibonacci_recursion.py`)
- **Input/Output Comments**: Include problem constraints and I/O format at file top
- **Error Handling**: Basic try/except for network operations (see `main.py`)

## Dependencies & Libraries
- **Core**: `requests` for HTTP requests (used in `main.py`)
- **Dev**: `ipykernel` for Jupyter notebook support
- **Notebook**: `pandas` for data manipulation (install via `%pip install pandas` in cells)

## Key Patterns
- **Algorithm Implementation**: Expand-around-center for palindromes, recursive Fibonacci
- **Data Structures**: Basic Python lists/arrays for problems like `reverse_array.py`
- **HTTP Integration**: Simple GET requests with timeout and error handling
- **No Testing Framework**: Manual verification via print statements and example usage

## File Examples
- `venv/src/longest_palindromic_substring.py`: Demonstrates class-based solution with helper functions
- `venv/src/fibonacci_recursion.py`: Shows recursive approach with input handling
- `main.py`: Illustrates external API integration pattern</content>
<parameter name="filePath">/Users/kunalkachru/python/testproject/.github/copilot-instructions.md