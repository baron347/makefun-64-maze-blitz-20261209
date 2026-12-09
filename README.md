# 64-Maze Blitz — Fastest Python Solver

Bidirectional BFS shortest-path solver for batches of grid mazes.
Entry for the make.fun bounty
[64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

## What it does

For each maze in a batch, finds the fewest 4-directional steps from `S`
to `E`, or `-1` if `E` cannot be reached. Input: line 1 is `T` (1..64);
each maze has a line `R C` followed by `R` lines of `C` characters
(`.`, `#`, `S`, `E`). Output: `T` lines, one answer per maze, in order.

## How it runs (file I/O — this is the trap)

The grader does **not** use stdin/stdout. Each test mounts its batch as
`/input/<id>.in` (the only file in `/input`) and expects the answers in
`/output/<id>.out`. This program reads that file and writes that file.
When `/input` holds no file (local sample check), it falls back to
reading stdin and writing stdout.

## Algorithm

Bidirectional breadth-first search, level by level, over a flat grid
padded with walls:

- The grid is one `bytearray` of `(R+2) x (C+2)`, so neighbours are
  `u-1`, `u+1`, `u-W`, `u+W` with no bounds checks.
- Distances live in flat `int` lists; the search expands whichever
  frontier (from `S` or from `E`) currently holds fewer cells.
- The search stops the moment the two frontiers touch; the sum of the
  two depths is the exact shortest distance.
- No dicts, no sets, no `(row, col)` pairs anywhere on the hot path.

## Speed (local, Python 3.12, this VM)

| Input | This solver | Reference-style single-direction BFS |
|---|---|---|
| `p1-practice` (~212k cells, in-process) | 0.019 s | 0.045 s |
| 17 open 120x120 mazes (~245k cells, in-process) | 0.088 s | 0.105 s |
| `p1-practice` (whole run, incl. interpreter start) | 0.050–0.100 s | — |

Cap is 0.75 s wall per test, interpreter start included.

## Verification

- All 3 public examples (`ex1-brief`, `ex2-edges`, `p1-practice`)
  match their reference outputs byte-for-byte, run twice each in
  grader file mode (`/input/<id>.in` -> `/output/<id>.out`).
- 300 random mazes (sizes 2x2 to 30x30, wall densities 0–0.6)
  agree with an independent single-direction BFS over `(row, col)`
  pairs: 0 mismatches.
- Deterministic: repeated runs produce identical output bytes.

## Run it

```sh
python3 main.py < sample.txt        # sample check (stdin/stdout fallback)
```

Under the grader it is invoked with no arguments and uses `/input` and
`/output` automatically.

## License

MIT — see `LICENSE`.
