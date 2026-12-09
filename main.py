"""Fastest exact shortest-path solver for batches of grid mazes.

Reads one batch from /input/<id>.in (the only file in /input) and writes
one answer line per maze to /output/<id>.out.  The directories come from
MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR when the harness sets them (they
are /input and /output inside the grader's container, per-case host
directories under the local process driver).  When no input directory
holds a file (local sample check), reads stdin and writes stdout instead.

Method: bidirectional breadth-first search, level by level, over a flat
grid padded with walls, so no bounds checks are needed.  The frontier
with fewer cells is expanded first.  Distances live in flat int lists;
the grid is a bytearray, so neighbour tests are single byte compares.
No dicts, no sets, no (row, col) pairs anywhere on the hot path.
"""

import os
import sys

WALL = 35  # ord('#')


def solve_maze(lines, pos, rows, cols):
    """Solve one maze. lines[pos:pos+rows] are its rows (bytes).

    Returns (answer, next_pos)."""
    width = cols + 2
    size = (rows + 2) * width
    grid = bytearray(b'#' * size)
    base = width + 1
    for i in range(rows):
        row = lines[pos + i]
        grid[base + i * width:base + i * width + cols] = row
    start = grid.find(83)   # 'S'
    goal = grid.find(69)    # 'E'

    dist_s = [-1] * size
    dist_e = [-1] * size
    dist_s[start] = 0
    dist_e[goal] = 0
    front_s = [start]
    front_e = [goal]
    g = grid
    w = width
    while front_s and front_e:
        if len(front_s) <= len(front_e):
            nxt = []
            append = nxt.append
            ds = dist_s
            de = dist_e
            for u in front_s:
                d = ds[u] + 1
                v = u - 1
                if g[v] != WALL and ds[v] < 0:
                    if de[v] >= 0:
                        return d + de[v], pos + rows
                    ds[v] = d
                    append(v)
                v = u + 1
                if g[v] != WALL and ds[v] < 0:
                    if de[v] >= 0:
                        return d + de[v], pos + rows
                    ds[v] = d
                    append(v)
                v = u - w
                if g[v] != WALL and ds[v] < 0:
                    if de[v] >= 0:
                        return d + de[v], pos + rows
                    ds[v] = d
                    append(v)
                v = u + w
                if g[v] != WALL and ds[v] < 0:
                    if de[v] >= 0:
                        return d + de[v], pos + rows
                    ds[v] = d
                    append(v)
            front_s = nxt
        else:
            nxt = []
            append = nxt.append
            ds = dist_s
            de = dist_e
            for u in front_e:
                d = de[u] + 1
                v = u - 1
                if g[v] != WALL and de[v] < 0:
                    if ds[v] >= 0:
                        return d + ds[v], pos + rows
                    de[v] = d
                    append(v)
                v = u + 1
                if g[v] != WALL and de[v] < 0:
                    if ds[v] >= 0:
                        return d + ds[v], pos + rows
                    de[v] = d
                    append(v)
                v = u - w
                if g[v] != WALL and de[v] < 0:
                    if ds[v] >= 0:
                        return d + ds[v], pos + rows
                    de[v] = d
                    append(v)
                v = u + w
                if g[v] != WALL and de[v] < 0:
                    if ds[v] >= 0:
                        return d + ds[v], pos + rows
                    de[v] = d
                    append(v)
            front_e = nxt
    return -1, pos + rows


def main():
    # The harness passes the case directories as environment variables:
    # MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR.  Inside the grader's
    # container they are /input and /output; under the local process
    # driver they are per-case host directories.  Fall back to the
    # literal paths, then to stdin/stdout (local sample check).
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    in_path = None
    out_path = None
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    if names:
        in_path = os.path.join(in_dir, sorted(names)[0])
        case_id = os.path.splitext(os.path.basename(in_path))[0]
        out_path = os.path.join(out_dir, case_id + '.out')

    if in_path is not None:
        with open(in_path, 'rb') as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()

    lines = data.split(b'\n')
    total = int(lines[0])
    pos = 1
    answers = []
    for _ in range(total):
        r_c = lines[pos].split()
        rows = int(r_c[0])
        cols = int(r_c[1])
        pos += 1
        ans, pos = solve_maze(lines, pos, rows, cols)
        answers.append(str(ans))

    out = ('\n'.join(answers) + '\n').encode()
    if out_path is not None:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, 'wb') as f:
            f.write(out)
    else:
        sys.stdout.buffer.write(out)


if __name__ == '__main__':
    main()
