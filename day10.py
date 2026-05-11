
i = 1
j = [
    "h"
    "i"
    "j"
]
while i<10:
    print(j)
i=i+1

import random
rand_num = random.randint(1,50)
count = 0
lim = 5
while count>lim:
    count += 1
    num = input("enter ur guess")
    if num == rand_num:
        print("bingo")
        break
    else:
        if num > rand_num:
            print("lower")
        else :
            print("higher")    

            


