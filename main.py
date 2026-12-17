"""Fastest maze shortest path: bidirectional BFS on the raw bytes.

Reads the only file in /input, writes one answer per maze to /output/<id>.out.
The grid is kept as one flat bytes object with its newlines in place, so a
step left or right off a row lands on a newline and is refused like a wall.
"""

import os
from array import array


def solve_maze(grid):
    start = grid.find(b"S")
    goal = grid.find(b"E")
    stride = grid.find(b"\n") + 1
    if stride == 0:
        stride = len(grid) + 1
    n = len(grid)
    dist_a = array("i", [-1]) * n
    dist_b = array("i", [-1]) * n
    dist_a[start] = 0
    dist_b[goal] = 0
    front_a = [start]
    front_b = [goal]
    depth_a = 0
    depth_b = 0
    wall = 35  # '#'
    newline = 10
    grid_local = grid
    while front_a and front_b:
        # Expand the smaller frontier one level.
        if len(front_a) <= len(front_b):
            depth_a += 1
            nxt = []
            append = nxt.append
            for cell in front_a:
                for nb in (cell - 1, cell + 1, cell - stride, cell + stride):
                    if 0 <= nb < n and dist_a[nb] < 0:
                        ch = grid[nb]
                        if ch != wall and ch != newline:
                            if dist_b[nb] >= 0:
                                return depth_a + dist_b[nb]
                            dist_a[nb] = depth_a
                            append(nb)
            front_a = nxt
        else:
            depth_b += 1
            nxt = []
            append = nxt.append
            for cell in front_b:
                for nb in (cell - 1, cell + 1, cell - stride, cell + stride):
                    if 0 <= nb < n and dist_b[nb] < 0:
                        ch = grid[nb]
                        if ch != wall and ch != newline:
                            if dist_a[nb] >= 0:
                                return depth_b + dist_a[nb]
                            dist_b[nb] = depth_b
                            append(nb)
            front_b = nxt
    return -1


def main():
    names = os.listdir("/input")
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read().strip(b"\n")
    answers = [str(solve_maze(maze)) for maze in data.split(b"\n\n")]
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join("/output", out_name), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
