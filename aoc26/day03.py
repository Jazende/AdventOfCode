with open('input03.txt') as f:
    raw_inputs = f.read().strip()

# raw_inputs = '''#######\n#######\n#######\n#######\n#######\n#######\n#######'''

trees = []
max_width = 0
for row_idx, row in enumerate(raw_inputs.split('\n')):
    for col_idx, col in enumerate(row):
        if col_idx > max_width:
            max_width = col_idx
        if col == '#':
            trees.append((col_idx, row_idx))
trees.sort(key=lambda x: x[0]+x[1])


def part_1():
    count = 0

    ## For Each Tree x,y; if check with trees on same line (x,y+z)
    ## In that case two more trees must exist: (x+z, y) and (x+z, y+z)
    for tree in trees:
        # Col = 0, Row = 1
        same_row_trees = [
            other_tree 
            for other_tree in trees 
            if tree[1] == other_tree[1] 
            and other_tree[0] > tree[0]
        ]

        col_one = tree[0]
        row_one = tree[1]

        for other_tree in same_row_trees:
            diff = other_tree[0] - col_one

            if not (col_one, row_one + diff) in trees:
                continue
            if not (col_one + diff, row_one + diff) in trees:
                continue
            
            # print(f"Found square:\n{tree}\t{other_tree}\n{(col_one, row_one + diff)}\t{(col_one + diff, row_one + diff)}")
            count += 1
    print(count)

def part_2():
    count = 0

    # Stap tussen elke 2 hoeken van een vierkant is altijd (van hoek 1 -> 2 -> 3 -> 4 -> 1): vorige stap x, y -> -y, x
    # vb 1,1 -> 2,1 (1, 0 -> -0 1) -> 2, 2 ( -0 1 -> -1 0) -> 1,2 ( -1 0 -> -0 -1) -> 1, 1
    # Elke volgende stap kan altijd één of twéé bomen rechts boven of rechts even hoog gevonden worden [ om beetje in te perken ]
    # Full rotation:
    # a, b -> a+x, b+y -> a+x-y, b+x+y -> a-y, b+x -> a, b
    for tree in trees:
        # Col = 0, Row = 1
        other_trees_on_right = [
            other_tree 
            for other_tree in trees
            if other_tree[0] > tree[0] and
            other_tree[1] >= tree[1] and
            abs(other_tree[1] - tree[1]) <= max_width # niet hoger of lager dan breedte gaan
        ]

        for other_tree in other_trees_on_right:
            x = other_tree[0] - tree[0]
            y = other_tree[1] - tree[1]

            a = tree[0]
            b = tree[1]

            # tree_one   = (a, b)
            # tree_two   = (a + x, b + y)
            tree_three = (a + x - y, b + x + y)
            tree_four  = (a - y, b + x)

            # if all(check_tree in trees for check_tree in [tree_one, tree_two, tree_three, tree_four]):
                # count += 1
            if tree_three in trees and tree_four in trees:
                count += 1
    print(count)

if __name__ == '__main__':
    part_1()
    part_2()
