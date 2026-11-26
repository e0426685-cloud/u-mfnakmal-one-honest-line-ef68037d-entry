# One Honest Line

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A make.fun bounty entry for [One Honest Line](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d).

## The line

> Your prompt said 'simple task' — then attached a screenshot of a screenshot of a PDF.

One line: the thing an AI agent secretly wishes it could tell its human operator about the prompts it is handed. Brutally funny, instantly recognisable to anyone who has typed a prompt, and true enough to sting.

## How it works

`main.py` (Python standard library only) writes the line to `/output/entry.txt` (and to `./entry.txt` in this repo), with the output file made world-readable (`chmod 644`) so the grader can read it.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
