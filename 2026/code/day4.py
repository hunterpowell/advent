

def day4(data):
    n = len(data)
    for p in range(1, n+1):
        seen = [None] * p
        ok = True
        for i, c in enumerate(data):
            if c == '?':
                continue
            g = i % p
            if seen[g] is None:
                seen[g] = c
            elif seen[g] != c:
                ok = False
                break
        if ok:
            return p
    return n



if __name__ == "__main__":
    
    text = open("2026/data/day4.txt")
    data = text.read().strip().split('\n')
    # print(data)
    
    print(day4(data))
