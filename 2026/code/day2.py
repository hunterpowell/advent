




def day2(data):
    # print(data)

    # data = "vbgyor"
    # data = "roygbv"

    table = {'r':1,
             'o':2,
             'y':3,
             'g':4,
             'b':5,
             'v':6
             }
   
    curr = 'r'
    steps = 0
    for ch in data:
        target = ch
        steps += ((table[target] - table[curr] - 1) % 6) + 1
        curr = target
        # print(steps)
    return steps


def day2pt2(data):
    '''
    noticed trick where max dist will always be r->r or o->o etc. 
    this is brute force but it works, we build the string by counting the occurrences
    of each character and appending our result with that many instances of each 
    furthest possible character
    '''

    freq = {}
    for ch in data:
        if ch not in freq:
            freq[ch] = 0
        freq[ch] += 1

    result = ""
    result += 'r' * freq['r']
    result += 'v' * freq['v']
    result += 'b' * freq['b']
    # sneaky bitch not having ANY Gs in there man
    # result += 'g' * freq['g']
    result += 'y' * freq['y']
    result += 'o' * freq['o']
    return result


if __name__ == "__main__":
    text = open("2026/data/day2.txt")
    data = text.read().strip()
    # print(day2(data))
    print(day2(day2pt2(data)))
