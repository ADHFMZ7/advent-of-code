import sys



def p1(grid):

    res = 0

    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == '#':
                for d in range(1, min(len(grid), len(grid[0]))):
                    if r + d not in range(len(grid)) or c + d not in range(len(grid[0])):
                        break

                    if grid[r][c+d] == '#' and grid[r+d][c] == '#' and grid[r+d][c+d] == '#':
                        res += 1

    return res


def p2(grid):
    res = 0

    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == '#': # Assume this is top left

                # Search for top right
                for nr in range(r+1, len(grid)):
                    for nc in range(c+1, len(grid[0])):
                        if nr == r or nc == c:
                            continue
                        dr = r - nr
                        dc = c - nc

                        if not (
                            0 <= r+dc < len(grid) and
                            0 <= nr+dc < len(grid) and
                            0 <= c-dr < len(grid[0]) and
                            0 <= nc-dr < len(grid[0])
                        ):
                            continue

                        if grid[r][c] == '#' and grid[nr][nc] == '#' and grid[r+dc][c-dr] == '#' and grid[nr+dc][nc-dr] == '#':
                            res += 1

                for d in range(1, min(len(grid), len(grid[0]))):
                    if r + d not in range(len(grid)) or c + d not in range(len(grid[0])):
                        break

                    if grid[r][c+d] == '#' and grid[r+d][c] == '#' and grid[r+d][c+d] == '#':
                        res += 1

    return res


if __name__ == '__main__':

    if len(sys.argv) != 2:
        print(f"usage: {sys.argv[0]} [filename]")
        exit()

    filename = sys.argv[1]

    with open(filename) as f:

        grid = [list(line.strip()) for line in f.readlines()]

        print(f'part 1: {p1(grid)}')
        print(f'part 2: {p2(grid)}')

