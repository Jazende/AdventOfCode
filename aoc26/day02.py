with open('input02.txt') as f:
    raw_inputs = f.read().strip()

# raw_inputs = '''roygbv'''
# raw_inputs = '''vbgyor'''
# raw_inputs = '''vvvvvv'''
# raw_inputs = '''vrvbvg'''
# raw_inputs = '''groovyyoyo'''
# raw_inputs = '''roygbvroygbvroygbv'''

rotation = 'roygbvroygbv'

def part_1():
    # print(rotation)
    inputs = [x for x in raw_inputs]
    steps_taken = 0
    position = 0

    for next_waypoint in inputs:
        # print('at', inputs[position], '(', position, ')', 'looking for', next_waypoint)
        steps = rotation.find(next_waypoint, position + 1) - position
        # print(steps)
        steps_taken += steps
        position = rotation.find(next_waypoint)
        # print('moved to', position, ' -> ', inputs[position])
    print(steps_taken)

def part_2():
    global raw_inputs
    iter_inputs = [x for x in raw_inputs]
    iter_inputs.sort(key= lambda x: -1*rotation.find(x, 1))
    # print(iter_inputs)
    raw_inputs = ''.join(iter_inputs)
    # print(raw_inputs)
    part_1()
    ...

if __name__ == '__main__':
    part_1()
    part_2()
