# Grounded or not: a beginner-friendly starter

This small program splits an answer into sentence-like claims and compares the
words in each claim with words in the reference text. It uses only Python's
standard library.

## Labels

- **Supported**: every word in the claim also appears in the reference.
- **Unsupported**: none of the claim's words appear in the reference.
- **Partially supported**: some, but not all, of the claim's words appear there.

This is a deliberately simple word-matching baseline. It does not understand
meaning, so it can miss paraphrases and may label a sentence as supported even
when the words are present in a different context. It also does not understand
negation. Treat its labels as a demonstration, not as a reliable fact-check.

## Run the examples

Open a terminal in this folder and run:

```text
python examples.py
```

The examples use a shared reference and demonstrate one result for each label.

## Run the automated tests

```text
python -m unittest -v
```

The tests cover all three labels, an empty answer, and splitting an answer into
multiple sentence-like claims. No packages need to be installed.

## Files

- `grounded.py` contains the claim splitting and word-matching logic.
- `examples.py` contains three short demonstrations and prints their results.
- `test_grounded.py` contains automated checks using Python's built-in `unittest`.
- `README.md` explains how the program works and how to run it.

## Run the checker interactively

Open a terminal in this folder and run:

```text
python grounded.py
```

Enter the reference text when prompted, then enter the answer. The checker
prints each claim with its label.
