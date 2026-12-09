import hashlib

def day4():
    count = 0

    while True:
        # yzbqklnj
        tmp = 'yzbqklnj' + str(count)
        my_hash = hashlib.md5(tmp.encode())
        res = my_hash.hexdigest()
        if count % 1_000_000 == 0: print(count)
        if res[:6] == "000000":
            return count 
        count += 1

print(day4())
