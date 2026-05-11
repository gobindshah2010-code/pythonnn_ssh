
import random
data = ["r","p","s"]

while True :
    computer = random.choice(data)
    print(computer)
    user = input("enter a value r,p,s").lower()
    if user not in data:
        print("invalid input choose r,p,s")
        continue
    if computer == user:
        print("tie")
    elif(
          (computer == "r" and user == "p")
    or   (computer == "s" and user == "r")
    or   (computer == "p" and user == "s")
    ):    
        print("you win")
    else:
         print("you lost")  
                  
