

def day1pt1(data):
    '''An opening parenthesis, (, means he should go up one floor, and a 
    closing parenthesis, ), means he should go down one floor. To what floor 
    do the instructions take Santa?'''
    
    
    total = 0
    count = 0
    for ch in data:
        if ch == '(':
            total += 1
        else:
            total -= 1
        count += 1
        # What is the position of the character that causes Santa to first enter the basement?
        if total < 0:
            return count
    return total



if __name__ == "__main__":
    text = open("2015/data/day1.txt")
    data = text.read().strip()
    
    print(day1pt1(data))
