with open('input01.txt') as f:
    raw_inputs = f.read().strip()

# raw_inputs = '''L68\nL30\nR48\nL5\nR60\nL55\nL1\nL99\nR14\nL82'''

def part_1():
    inputs = [x.strip() for x in raw_inputs.split('\n')]
    count_if_0 = 0
    count = 50
    for inp in inputs:
        letter = inp[0]
        value = int(inp[1:])
        if letter == 'L':
            count -= value
        if letter == 'R':
            count += value
        count = count % 100
        if count == 0:
            count_if_0 += 1
    print('Part 1:', count_if_0)

def part_2():
    inputs = [x.strip() for x in raw_inputs.split('\n')]
    count_if_0 = 0
    count = 50
    print('\t', count)
    for op in inputs:
        letter = op[0]
        value = int(op[1:])
        print(op, '\t', count, end='\t')
        if value > 100:
            count_if_0 += value // 100
            value = value % 100
        
        count = count % 100

        for i in range(value):
            if letter == 'R':
                count += 1
            else:
                count -= 1
            if count % 100 == 0:
                count_if_0 += 1
        count = count % 100
        print(count_if_0)
    print(count_if_0)

if __name__ == '__main__':
    part_1()
    part_2()
