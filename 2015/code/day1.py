

def day1pt1(data):
    total = 0
    count = 0
    for ch in data:
        if ch == '(':
            total += 1
        else:
            total -= 1
        count += 1
        if total < 0:
            return count
    return total



if __name__ == "__main__":
    text = open("2015/data/day1.txt")
    data = text.read().strip()
    
    print(day1pt1(data))
