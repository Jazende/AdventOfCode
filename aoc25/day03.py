with open('input03.txt') as f:
    raw_inputs = f.read().strip()

# raw_inputs = '''987654321111111\n811111111111119\n234234234234278\n818181911112111'''

def find_max(nr):
    nrs = '9876543210'
    to_find_pos = 0
    str_nr = str(nr)
    while True:
        idx = str_nr.find(nrs[to_find_pos], 0, len(str_nr)-1)
        if idx >= 0:
            next_number = max([x for x in str_nr][idx+1:])
            return_number = str_nr[idx] + next_number
            return int(return_number)
        else:
            to_find_pos += 1

def part_1():
    inputs = [x.strip() for x in raw_inputs.split('\n')]
    jolt_sum = sum(find_max(x) for x in inputs)
    print(jolt_sum)

def find_max_twelve(nr):
    nrs = '9876543210'
    str_nr = str(nr)
    start_idx = 0
    return_number = []
    left_to_find = [11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]

    for left in left_to_find:
        to_find_pos = 0
        while True:
            idx = str_nr.find(nrs[to_find_pos], start_idx, len(str_nr)-left)
            if idx >= 0:
                start_idx = idx + 1
                return_number.append(str_nr[idx])
                break
            else:
                to_find_pos += 1
    return_number = int(''.join(return_number))
    return return_number

def part_2():
    inputs = [x.strip() for x in raw_inputs.split('\n')]
    print(sum(find_max_twelve(x) for x in inputs))

if __name__ == '__main__':
    part_1()
    part_2()
