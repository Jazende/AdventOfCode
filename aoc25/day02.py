with open('input02.txt') as f:
    raw_inputs = f.read().strip()

# raw_inputs = '''11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124'''

factors_dict = {}

def part_1():
    raw_ranges = [x.strip() for x in raw_inputs.split(',')]
    ranges = [(int(x.split('-')[0]), int(x.split('-')[1])) for x in raw_ranges]
    sum_repeaters = 0
    for r in ranges:
        for i in range(r[0], r[1]+1):
            nr = str(i)
            len_nr = len(nr)

            if nr[:len_nr//2] == nr[len_nr//2:]:
                sum_repeaters += i
                # print('Invalid: ', i, f'   \tRange {r[0]}-{r[1]}')
    print('Sum of all repeats:', sum_repeaters)

def check_repeat(nr):
    nr = str(nr)
    len_nr = len(nr)

    if not len_nr in factors_dict:
        factors = []
        for j in range(1, len_nr):
            if len_nr % j == 0:
                factors.append(j)
        factors_dict[len_nr] = factors

    for factor in factors_dict[len_nr]:
        set_nrs = set()
        for i in range(len_nr//factor):
            set_nrs.add(int(''.join(nr[i*factor:i*factor+factor])))
        # print(nr, factor, set_nrs)
        if len(set_nrs) == 1:
            return True
    return False

def part_2():
    raw_ranges = [x.strip() for x in raw_inputs.split(',')]
    ranges = [(int(x.split('-')[0]), int(x.split('-')[1])) for x in raw_ranges]
    sum_repeaters = 0
    for r in ranges:
        for i in range(r[0], r[1]+1):
            if check_repeat(i):
                sum_repeaters += i
                # print('Invalid: ', i, f'   \tRange {r[0]}-{r[1]}')
    print('Sum of all repeats:', sum_repeaters)

if __name__ == '__main__':
    part_1()
    part_2()
