import sys


offsets = {
    'r': 6,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}


def p1(program):

    pc = 0

    for color in program:

        current_color = pc % len(offsets)

        if current_color >= offsets[color]:
            pc += len(offsets) - current_color

        pc += offsets[color] - (pc % len(offsets))

    return pc

def p2(program):

    return p1(sorted(program, key=lambda x: -offsets[x]))

if __name__ == '__main__':

    if len(sys.argv) != 2:
        print(f"usage: {sys.argv[0]} [filename]")
        exit()

    filename = sys.argv[1]

    with open(filename) as f:
        program = f.readline().strip()

        print(f'part 1: {p1(program)}')
        print(f'part 2: {p2(program)}')

