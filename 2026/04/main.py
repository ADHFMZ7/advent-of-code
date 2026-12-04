import sys
from bisect import bisect_left
from functools import reduce

def solve(prog_len, code) -> bool:

    buf = code[:prog_len]

    for ix in range(prog_len, len(code)):
        if buf[ix % prog_len] == '?':
            buf[ix % prog_len] = code[ix]

        if buf[ix % prog_len] != code[ix] and buf[ix % prog_len] != '?' and code[ix] != '?':
            return False

    return True


def p1(barcodes):

    res = 0

    for code in barcodes:

        for ix in range(1, len(code) + 1):
            if solve(ix, code):
                res += ix
                break

    return res

def p2(grid):

    barcode = reduce(lambda a,b: a+b, barcodes)
    for ix in range(1, len(barcode)+1):
        if solve(ix, barcode):
            return ix

if __name__ == '__main__':

    if len(sys.argv) != 2:
        print(f"usage: {sys.argv[0]} [filename]")
        exit()

    filename = sys.argv[1]

    with open(filename) as f:

        barcodes = [list(line.strip()) for line in f.readlines()]

        print(f'part 1: {p1(barcodes)}')
        print(f'part 2: {p2(barcodes)}')

