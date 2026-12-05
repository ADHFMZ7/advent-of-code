import sys

class Microwave:

    def __init__(self, buttons: list[str]):

        self.funcs = []

        for button in buttons:
            if '*' in button:
                self.funcs.append(lambda x, button=button: x * int(button[1:]))
            elif '/' in button:
                self.funcs.append(lambda x, button=button: x // int(button[1:]))
            elif '->' in button:
                def arrow(pc, button=button):
                    old, new = button.split('->')
                    pc = str(pc)
                    return int(pc.replace(old, new))

                self.funcs.append(arrow)
            elif button == 'oct':
                self.funcs.append(lambda x: int(oct(x)[2:]))
            elif button == 'bksp':
                self.funcs.append(lambda x: x // 10)
            else:
                self.funcs.append(lambda x, button=button: x * 10 + int(button))


def p1(buttons):

    res = set() 

    m = Microwave(buttons)

    for f1 in m.funcs:
        for f2 in m.funcs:
            for f3 in m.funcs:
                res.add(f3(f2(f1(0))))

    return sum(res)
  
def p2(buttons):

    m = Microwave(buttons)
    v = {0}
    stack = [0]

    while stack:
        cur = stack.pop()

        for func in m.funcs:
            nxt = func(cur)
            if nxt not in v and 0 <= nxt <= 9999:
                stack.append(nxt)
                v.add(nxt)

    return sum(v)


if __name__ == '__main__':

    if len(sys.argv) != 2:
        print(f"usage: {sys.argv[0]} [filename]")
        exit()

    filename = sys.argv[1]

    with open(filename) as f:

        buttons = [s.strip('[]\n') for s in f.read().split(' ')]

        print(f'part 1: {p1(buttons)}')
        print(f'part 2: {p2(buttons)}')

