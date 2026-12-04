
with open("input.txt", "r") as f:
    grid = f.read().splitlines()


tree_list = []

for y, row in enumerate(grid):
    for x, character in enumerate(grid[y]):
        if character == "#":
            tree_list.append((x, y))


trees = set(tree_list)


square_count = 0

for ax, ay in trees:
    for bx, by in trees:

        if (ax, ay) == (bx, by):
            continue

        dx = bx - ax
        dy = by - ay

        c = (bx - dy, by + dx)
        d = (ax - dy, ay + dx)

        if c in trees and d in trees:
            square_count += 1

print(square_count // 4)