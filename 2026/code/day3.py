


def day3(data):

    rows = len(data)
    cols = len(data[0])
    squares = 0
    
    for r in range(rows-1):
        for c in range(cols-1):
            if data[r][c] == '#':                       # top left 
                # print(data[r][c])
                r_ptr = r + 1
                c_ptr = c + 1
                while r_ptr < rows and c_ptr < cols:
                    if (data[r_ptr][c] == '#' and       # bottom left 
                        data[r_ptr][c_ptr] == '#' and   # bottom right
                        data[r][c_ptr] == '#'):         # top right
                         squares += 1
                    r_ptr += 1 
                    c_ptr += 1

    return squares 

def day3pt2(data):

    rows = len(data)
    cols = len(data[0])
    squares = 0

    # grab topmost corner (top left if untilted square)
    for r in range(rows-1):
        for c in range(cols-1):
            if data[r][c] != '#':
                continue
            # pick next clockwise corner (r2, c2)
            for r2 in range(r, rows):
                for c2 in range(c+1, cols):
                    if data[r2][c2] != '#':
                        continue

                    dr = r2 - r 
                    dc = c2 - c

                    r3, c3 = r2 + dc, c2 - dr   # bottom corner
                    r4, c4 = r + dc, c - dr     # left corner

                    if (0 <= r3 < rows and 0 <= c3 < cols and 
                        0 <= r4 < rows and 0 <= c4 < cols):
                        if data[r3][c3] == '#' and data[r4][c4] == '#':
                            squares += 1

    return squares 




if __name__ == "__main__":
    text = open("2026/data/day3.txt")
    lines = text.read().strip().split('\n')

    # print(lines)
    print(day3pt2(lines))
