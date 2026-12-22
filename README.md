# Version Sort

Run locally with Python 3.10+ using only the standard library.

## Input
Numeric release numbers without suffixes.

```text
2.10 2.9 1.3
```

## Try it
```sh
python app.py --demo
python app.py < sample.txt
```

## Example output
```text
1.3
2.9
2.10
```

## Purpose

Sort numeric software release versions by their components.

## Verified sample output

```text
1.3
2.9
2.10
```

Run the regression checks with `python -m unittest test_app.py`.
