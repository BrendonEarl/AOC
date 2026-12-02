def main(filename, pt2=False):
    p, colors = 0, 'roygbv'
    l = len(colors)
    d = {
        'r':0,
        'o':0,
        'y':0,
        'g':0,
        'b':0,
        'v':0
    }

    with (f:=open(filename)):
        instructions = f.read()
    f.close()

    for c in instructions:
        d[c] += 1
        p+=1
        while colors[p%l] != c:
            p+=1

    return (sum([((6*d[ch]) -1) for ch in d]) + 1) if pt2 else p

fname = '../resources/input_02.txt'
print(f'pt1: {main(fname)}\n'
      f'pt2: {main(fname, True)}')