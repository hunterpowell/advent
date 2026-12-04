# --- Day 3: Perfectly Spherical Houses in a Vacuum ---


def day3(data):
    '''Santa is delivering presents to an infinite two-dimensional grid 
    of houses. However, the elf back at the north pole has had a little too much 
    eggnog, and so his directions are a little off, and Santa ends up visiting 
    some houses more than once. How many houses receive at least one present?'''

    visited = set()
    x = 0
    y = 0
    visited.add((x, y))
    # print(visited)

    for ch in data:
        print(ch)
        match ch:
            case '^':
                y += 1
            case '>':
                x += 1
            case 'v':
                y -= 1
            case '<':
                x -= 1
        visited.add((x, y))
    
    return(len(visited))


def day3pt2(data):
    '''Adapting to have 2 santas that alternate follow instructions'''
    visited = set()
    x, y, x2, y2 = 0, 0, 0, 0
    visited.add((x, y))
    visited.add((x2, y2))
    # print(visited)
    
    for i, ch in enumerate(data):
        # print(ch)
        match ch:
            case '^':
                if i % 2:
                    y += 1
                else:
                    y2 += 1
            case '>':
                if i % 2:
                    x += 1
                else:
                    x2 += 1
            case 'v':
                if i % 2:
                    y -= 1
                else:
                    y2 -= 1
            case '<':
                if i % 2:
                    x -= 1
                else:
                    x2 -= 1
        if i % 2:
            visited.add((x, y))
        else:
            visited.add((x2, y2))

    # print(visited)
    return(len(visited))



if __name__ == "__main__":

    text = open('2015/data/day3.txt')
    data = text.read()
    # print(data)
    print(day3pt2(data))
