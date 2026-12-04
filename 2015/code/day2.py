



def day2(data):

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
