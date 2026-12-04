
with open("input.txt", "r") as f:
    grid = f.read().splitlines()


tree_list = []

for y, row in enumerate(grid):
    for x, character in enumerate(grid[y]):
        if character == "#":
            tree_list.append((x, y))


trees = set(tree_list)


width = len(grid[0])
height = len(grid)
square_count = 0

for x, y in trees:
    max_d = min((width - 1) - x, (height - 1) - y)

    for d in range(1, max_d +1):
        if (x + d, y) in trees and (x, y + d) in trees and (x + d, y + d) in trees:
            square_count += 1

print(square_count)

