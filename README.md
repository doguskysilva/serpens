# Serpens

A repository of my Python study code, written while working through Python books (currently *Fluent Python*).

## About the name

*Serpens* is Latin for "serpent" or "creeping one", a nod to Python.

## Structure

```
src/serpens/
├── main.py                       # the `serpens` command
└── chapter/
    ├── chapter2.py               # Chapter 2: metro areas table (sequences, pattern matching)
    ├── chapter_3_dicts.py        # Chapter 3: dicts, word index, StrKeyDict
    ├── chapter5.py               # Chapter 5: Coordinate and Coordinate3
    └── functions.py              # Functions: make_element HTML helper
tests/
├── test_main.py
├── test_chapter2.py
├── test_chapter_3_dicts.py
├── test_chapter5.py
└── test_functions.py
resources/zen.txt                 # The Zen of Python
```

## Requirements

- [uv](https://docs.astral.sh/uv/) (CI uses 0.12.0)
- Python 3.14 (uv installs it if it is not available)

## Setup

```sh
uv sync --locked
```

## Running

Run the `serpens` command:

```sh
uv run serpens
```

Run a single module:

```sh
uv run python -m serpens.chapter.chapter2
```

`chapter_3_dicts` reads a text file given as its first argument and prints a word index:

```sh
uv run python -m serpens.chapter.chapter_3_dicts resources/zen.txt
```

## Testing and linting

```sh
uv run pytest
uv run ruff check
uv run ruff format --check
```

CI runs the same commands on pull requests and on pushes to `main`.

## Adding a chapter

1. Create a module under `src/serpens/chapter/`, for example `chapter7.py`.
2. Add a `main()` function if the module has a demo, and guard the call so that importing the module has no side effects:

   ```python
   if __name__ == "__main__":
       main()
   ```

3. Add `tests/test_chapter7.py` that imports the module with `from serpens.chapter import chapter7` and tests what the code does.
4. Run `uv run pytest` and `uv run ruff check`.
