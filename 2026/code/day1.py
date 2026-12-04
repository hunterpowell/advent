def day1pt1():
    text = open("2026/data/day1.txt")
    lines = text.readlines()
    freq = {}
    for num in lines:
        num.strip()
        num = int(num)
        if num not in freq:
            freq[num] = 0
        freq[num] += 1
    arr = []
    for num, x in freq.items():
        arr.append([x, num])
    arr.sort()

    result = []
    product = 1
    while len(result) < 3:
        # part 1
        # result.append(arr.pop()[1])        
        # part 2
        result.append(arr.pop(0)[1])
    for num in result:
        product *= num
    return product
    


if __name__ == "__main__":
    print(day1pt1())
