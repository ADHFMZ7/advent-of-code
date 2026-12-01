import sys
from collections import Counter
from functools import reduce
from operator import mul


if __name__ == '__main__':
   
    if len(sys.argv) != 2:
        print(f"usage: {sys.argv[0]} [filename]")
        exit()

    with open(sys.argv[1], 'r') as f:
        counts = Counter(f.read().split('\n'))
        most_common = counts.most_common(3)
        least_common = counts.most_common()[-4:-1]


        print("part 1:", reduce(mul, map(lambda x: int(x[0]), most_common)))
        print("part 2:", reduce(mul, map(lambda x: int(x[0]), least_common)))

