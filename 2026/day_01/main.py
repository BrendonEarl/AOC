from collections import defaultdict
from math import prod


def main(filename, pt1=True):
    d = defaultdict(int)
    with (f:=open(filename)):
        lines = [line.strip() for line in f.readlines()]
    f.close()

    for line in lines:
        d[line] += 1

    top3 = lines[:3]
    bot3 = lines[:3]

    for line in lines:
        if any([d[line] > d[t] for t in top3]) and (line not in top3):
            top3.pop()
            if d[line] > d[top3[0]]:
                top3 = [line] + top3
            elif d[line] > d[top3[1]]:
                top3 = [top3[0], line, top3[1]]
            else:
                top3 = top3 + [line]

        if any([d[line] < d[t] for t in bot3]) and (line not in bot3):
            bot3.pop()
            if d[line] < d[bot3[0]]:
                bot3 = [line] + bot3
            elif d[line] < d[bot3[1]]:
                bot3 = [bot3[0], line, bot3[1]]
            else:
                bot3 = bot3 + [line]

    return prod([int(t) for t in top3]) if pt1 else prod([int(b) for b in bot3])


fname = '../resources/input_01.txt'
print(f'pt1: {main(fname)}\n'
      f'pt2: {main(fname, False)}')