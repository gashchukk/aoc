with open('input.txt', 'r') as file:
    lines = [line.rstrip('\n') for line in file]

trees = {
    (row, col)
    for row, line in enumerate(lines)
    for col, char in enumerate(line)
    if char == '#'
}

def task1(trees):
    size = max(len(lines), max(len(line) for line in lines))

    count = 0
    for row, col in trees:
        for side in range(1, size):
            if (
                (row, col + side) in trees
                and (row + side, col) in trees
                and (row + side, col + side) in trees
            ):
                count += 1

    return count

def task2(trees):
    count = 0
    for tree_a in trees:
        for tree_b in trees:
            if tree_a == tree_b:
                continue
            dr = tree_b[0] - tree_a[0]
            dc = tree_b[1] - tree_a[1]
            
            c = (tree_b[0] - dc, tree_b[1] + dr)
            d = (tree_a[0] - dc, tree_a[1] + dr)
            if c in trees and d in trees:
                count += 1
    return count//4
print(task1(trees))
print(task2(trees))