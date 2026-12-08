import re

with open('input05.txt') as f:
    raw_inputs = f.read().strip()

# raw_inputs = '''[9] [*9] [/2] [1->9] [oct] [bksp]'''

re_digit = re.compile('\\[(\\d)\\]')
re_mult = re.compile('\\[\\*(\\d)\\]')
re_div = re.compile('\\[\\/(\\d)\\]')
re_repl = re.compile('\\[(\\d)-\\>(\\d)\\]')
re_oct = re.compile('\\[oct\\]')
re_bksp = re.compile('\\[bksp\\]')

values_found = {'0': False}

def func_res(f, scrn):
    if res := re_digit.match(f):
        scrn += str(res.group(1))
    elif res := re_mult.match(f):
        scrn = str(int(scrn) * int(res.group(1)))
    elif res := re_div.match(f):
        scrn = str(int(scrn) // int(res.group(1)))
    elif res := re_repl.match(f):
        scrn = str(scrn).replace(res.group(1), res.group(2))
    elif res := re_oct.match(f):
        scrn = str(oct(int(scrn)))[2:]
    elif res := re_bksp.match(f):
        if len(scrn) > 1:
            scrn = scrn[:-1]
        else:
            scrn = '0'
    else:
        print('not matched', f)
    return str(scrn)

def iter_all_btns(buttons, value, btns_pressed=0):
    if btns_pressed == 3:
        yield value
    else:    
        for button in buttons:
            new_value = func_res(button, value)
            yield from (x for x in iter_all_btns(buttons, new_value, btns_pressed + 1))

def part_1():
    inputs = [x.strip() for x in raw_inputs.split(' ')]
    outputs = set(int(x) for x in iter_all_btns(inputs, '0'))
    print(sum(x for x in outputs))

def limited_func_res(f, scrn):
    if res := re_digit.match(f):
        out = scrn + str(res.group(1))
        if len(out) <= 4:
            scrn += str(res.group(1))
    elif res := re_mult.match(f):
        out = str(int(scrn) * int(res.group(1)))
        if len(out) <= 4:
            scrn = str(int(scrn) * int(res.group(1)))
    elif res := re_div.match(f):
        out = str(int(scrn) // int(res.group(1)))
        if len(out) <= 4:
            scrn = str(int(scrn) // int(res.group(1)))
    elif res := re_repl.match(f):
        out = str(scrn).replace(res.group(1), res.group(2))
        if len(out) <= 4:
            scrn = str(scrn).replace(res.group(1), res.group(2))
    elif res := re_oct.match(f):
        out = str(oct(int(scrn)))[2:]
        if len(out) <= 4:
            scrn = str(oct(int(scrn)))[2:]
    elif res := re_bksp.match(f):
        if len(scrn) > 1:
            scrn = scrn[:-1]
        else:
            scrn = '0'
    else:
        print('not matched', f)
    return str(scrn)

def part_2():
    inputs = [x.strip() for x in raw_inputs.split(' ')]
    values_found = {0: False}

    while True:
        any_found = False
        for k, v in list(values_found.items()):
            if not v:
                any_found = True
                for inp in inputs:
                    result = limited_func_res(inp, str(k))
                    if not int(result) in values_found.keys():
                        values_found[int(result)] = False
                values_found[k] = True
        if not any_found:
            break

    print(sum(int(x) for x in values_found.keys()))

if __name__ == '__main__':
    part_1()
    part_2()
