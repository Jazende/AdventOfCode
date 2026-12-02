from collections import Counter

with open('input01.txt') as f:
    raw_inputs = f.read().strip()

# raw_inputs = '''76\n78\n57\n57\n55\n57\n57\n45\n43\n78\n43\n76\n43\n78\n57\n45\n57\n76\n43\n43\n76'''

def part_1():
    inputs = [int(x.strip()) for x in raw_inputs.split('\n')]
    l = sorted(
        ([(k, v) for k, v in Counter(inputs).items()]), 
        key=lambda x: x[1], reverse=True
    )
    print(l[0][0] * l[1][0] * l[2][0])

def part_2():
    inputs = [int(x.strip()) for x in raw_inputs.split('\n')]
    l = sorted(
        ([(k, v) for k, v in Counter(inputs).items()]), 
        key=lambda x: x[1]
    )
    print(l[0][0] * l[1][0] * l[2][0])

if __name__ == '__main__':
    part_1()
    part_2()
