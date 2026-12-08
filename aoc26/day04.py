import sys
import time

with open('input04.txt') as f:
    raw_inputs = f.read().strip()

# raw_inputs = '''rgbrgbrgbr\n?rv\no??v???y\n??bg?v??\n??b?????\n???\n'''
# raw_inputs = '''\nrro??\n?g\n?g???\n??r?????\n??g?\n??\nyy?v?o\n???v\nb?g??\n?y??v?or\n????r?o\n??\n?????\n?r??v?r'''
# raw_inputs = '''y??\ny?b?b\nb??y\nb?b?v???\n??v?v?\n?ovo?\nyvb?\n???????\n?rg???\n??b\nv?r?o\n??g??\nr??\n??oy\n??b?yb?\n????\n??\n??\n?o??r??\n?yb??ov?\no??\ny??y?\n???g??\no?oo?\no?r???rr\nr???\ngo?r??go\n?r??\n??????\n???r?\n???o\n?y???\n???v?b\n??g\n?yb????v\n??\nr?g\nbr?\nv?bb\nr?\no????'''

def compare_created_to_value(created, value):
    for i in range(len(value)):
        if value[i] == '?':
            continue
        if not created[i] == value[i]:
            return False
    return True 

def expand_test_strings(base):
    base_set = [base, ]

    while True:
        any_found = False
        for string in base_set:
            idx = string.find('?')
            if idx >= 0:
                any_found = True
                s = string + ""   
                base_set.remove(string)

                new_r = s.replace('?', 'r', 1)
                new_g = s.replace('?', 'g', 1)
                new_b = s.replace('?', 'b', 1)
                new_o = s.replace('?', 'o', 1)
                new_v = s.replace('?', 'v', 1)
                new_y = s.replace('?', 'y', 1)
                base_set.append(new_r)
                base_set.append(new_g)
                base_set.append(new_b)
                base_set.append(new_o)
                base_set.append(new_v)
                base_set.append(new_y)
        if not any_found:
            break       
    return base_set

def part_1():
    inputs = [x.strip() for x in raw_inputs.split('\n')]
    instructions_sum = 0
    for base in inputs:
        # print(base)
        for len_taken in range(1, len(base)+1):
            found = False
            strings_to_test = expand_test_strings(base[:len_taken])

            for string_to_test in strings_to_test:
                to_test = string_to_test * (1 + len(base) // len_taken)
                eq = compare_created_to_value(to_test[0:len(base)], base)
                if eq:
                    found = True
                    break
            if found:
                instructions_sum += len_taken
                break
    print(instructions_sum)

def base_check_repeat_mistakes(base, partial):
    for idx in range(len(base)):
        if not partial[idx % len(partial)] == base[idx] and not (partial[idx % len(partial)] == '?' or base[idx] == '?'):
            return False
    return True

def expand_test_strings_with_repeat_check(base, partial):
    base_set = [partial, ]

    while True:
        any_found = False

        for string in base_set:
            idx = string.find('?')
            if idx >= 0:
                any_found = True
                base_set.remove(string)

                new_r = string + ""
                new_r = new_r.replace('?', 'r', 1)
                if base_check_repeat_mistakes(base, new_r):
                    base_set.append(new_r)

                new_g = string + ""
                new_g = new_g.replace('?', 'g', 1)
                if base_check_repeat_mistakes(base, new_g):
                    base_set.append(new_g)

                new_b = string + ""
                new_b = new_b.replace('?', 'b', 1)
                if base_check_repeat_mistakes(base, new_b):
                    base_set.append(new_b)

                new_o = string + ""
                new_o = new_o.replace('?', 'o', 1)
                if base_check_repeat_mistakes(base, new_o):
                    base_set.append(new_o)

                new_v = string + ""
                new_v = new_v.replace('?', 'v', 1)
                if base_check_repeat_mistakes(base, new_v):
                    base_set.append(new_v)

                new_y = string + ""
                new_y = new_y.replace('?', 'y', 1)
                if base_check_repeat_mistakes(base, new_y):
                    base_set.append(new_y)
                break

        print('Expanding Strings at ', len(base_set))
        if not any_found:
            break

    print('Done expanding at ', len(base_set))
    return base_set

def expand_test_strings_with_repeat_check(base, partial):
    idx = partial.find('?')
    if idx == -1:
        yield partial
    else:
        for letter in 'rgbovy':
            new_string = partial + ""
            new_string = new_string.replace('?', letter, 1)
            if base_check_repeat_mistakes(base, new_string):
                yield from expand_test_strings_with_repeat_check(base, new_string)

def part_2():
    sys.setrecursionlimit(1800)

    base = raw_inputs.replace('\n', '')
    instructions_sum = 0

    for len_taken in range(1, len(base)+1):
        found = False

        if not base_check_repeat_mistakes(base, base[:len_taken]):
            continue
        print(len_taken, 'compatible')
        break

        # for string_to_test in expand_test_strings_with_repeat_check(base, base[:len_taken]):
        #     to_test = string_to_test * (1 + len(base) // len_taken)
        #     eq = compare_created_to_value(to_test[0:len(base)], base)
        #     if eq:
        #         found = True
        #         break
        #     time.sleep(0.2)
        # if found:
        #     instructions_sum += len_taken
        #     break
    # print(instructions_sum)

if __name__ == '__main__':
    part_1()
    part_2()
