# What Your Rice Cooker Has Been Waiting to Say

One-line entry for the make.fun competition
"What Your Rice Cooker Has Been Waiting to Say".

## Entry

> You lost my measuring cup in 2019, so now you eyeball the water — that's why Tuesday's rice could patch a wall.

## How it works

`main.py` (pure standard library) writes the line above to `entry.txt`
inside the grader output directory taken from `MAKEFUN_OUTPUT_DIR`
(default `/output`), creating the directory first if needed.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The file `/tmp/out/entry.txt` then holds the entry line.
