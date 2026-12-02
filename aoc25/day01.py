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
    for inp in inputs:
        print(inp)
        letter = inp[0]
        value = int(inp[1:])
        if letter == 'L':
            count -= value
        if letter == 'R':
            count += value

        # print(letter, value, sep="\t")
        while count >= 100:
            print(count, ' > 100, ', count - 100)
            count -= 100
            count_if_0 += 1
        while count < 0:
            print(count, ' <   0, ', count + 100)
            count += 100
            count_if_0 += 1
        # if count == 0:
        #     count_if_0 += 1

    print('Part 2:', count_if_0)

if __name__ == '__main__':
    part_1()
    part_2()
