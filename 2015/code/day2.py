



def day2(data):
    '''The elves are running low on wrapping paper, and so they need to submit 
    an order for more. They have a list of the dimensions (length l, width w, 
    and height h) of each present, and only want to order exactly as much as they need. 
    How many total square feet of wrapping paper should they order?'''

    total = 0

    for line in data:
        nums = line.split('x')
        nums[2] = nums[2].rstrip("\n")
        for i, n in enumerate(nums):
            nums[i] = int(n)
        # print(nums)

        lw = 2*nums[0]*nums[1]
        wh = 2*nums[1]*nums[2]
        hl = 2*nums[2]*nums[0]
        # halved bc we only want ONE area of smallest side, not both 
        extra = min(lw, wh, hl)//2
        # print(lw + wh + hl + extra)

        total += (lw + wh + hl + extra)
    return(total)

def day2pt2(data):
    '''The elves are also running low on ribbon. Ribbon is all the same width, 
    so they only have to worry about the length they need to order, which they
    would again like to be exact.'''
    
    
    ribbon = 0

    for line in data:
        nums = line.split('x')
        nums[2] = nums[2].rstrip("\n")
        for i, n in enumerate(nums):
            nums[i] = int(n)

        lw = 2*(nums[0]+nums[1])
        wh = 2*(nums[1]+nums[2])
        hl = 2*(nums[2]+nums[0])

        ribbon += min(lw, wh, hl) + (nums[0] * nums[1] * nums[2])
    return ribbon


if __name__ == "__main__":
    text = open('2015/data/day2.txt')
    lines = text.readlines()

    print(day2(lines))
    print(day2pt2(lines))
