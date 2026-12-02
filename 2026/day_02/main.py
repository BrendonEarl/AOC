def main(filename, pt2=False):
    p, colors = 0, 'roygbv'
    l = len(colors)

    with (f:=open(filename)):
        instructions = f.read()
    f.close()

    for c in instructions:
        p+=1
        while colors[p%l] != c:
            p+=1

    return (6 * len(instructions)) - (l-1) if pt2 else p

fname = '../resources/input_02.txt'
print(f'pt1: {main(fname)}\n'
      f'pt2: {main(fname, True)}')